#!/usr/bin/env python3
"""Tests for usage.py. Run: python scripts/test_usage.py"""

from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import usage  # noqa: E402

results: list[tuple[str, bool, str]] = []


def check(name: str, cond: bool, detail: object = "") -> None:
    results.append((name, bool(cond), str(detail)))
    print(("  ok   " if cond else "  FAIL ") + name
          + ("" if cond else f"\n       {detail}"))


def order(run: str, slot: str, ts: str, as_blocks: bool = False) -> dict:
    text = f"WORK ORDER {run}/{slot}\nlane:        backend\n"
    content = [{"type": "text", "text": text}] if as_blocks else text
    return {"type": "user", "timestamp": ts, "message": {"content": content}}


def reply(mid: str, ts: str, out: int, read: int = 0, write: int = 0) -> dict:
    return {"type": "assistant", "timestamp": ts,
            "message": {"id": mid, "model": "claude-sonnet-5-5",
                        "usage": {"input_tokens": 3, "output_tokens": out,
                                  "cache_read_input_tokens": read,
                                  "cache_creation_input_tokens": write}}}


def tool_result(text: str, ts: str) -> dict:
    return {"type": "user", "timestamp": ts, "message": {"content": [
        {"type": "tool_result", "content": text}]}}


def transcript(entries: list, name: str = "agent-abc.jsonl") -> Path:
    p = Path(tempfile.mkdtemp()) / name
    p.write_text("\n".join(e if isinstance(e, str) else json.dumps(e)
                           for e in entries), encoding="utf-8")
    return p


print("A - one order, one slot")
t = transcript([
    order("2026-01-01-demo", "04", "2026-01-01T10:00:00.000Z"),
    reply("m1", "2026-01-01T10:00:10.000Z", 100, read=5000, write=700),
    reply("m1", "2026-01-01T10:00:10.500Z", 100, read=5000, write=700),
    tool_result("WORK ORDER 2026-01-01-other/09\n", "2026-01-01T10:00:20.000Z"),
    "this line is not json",
    reply("m2", "2026-01-01T10:02:30.000Z", 40, read=6000),
])
s = usage.slots(t)
check("one slot is found", len(s) == 1, s)
check("it carries the run id and slot from the order",
      (s[0]["run"], s[0]["slot"]) == ("2026-01-01-demo", "04"), s[0])
check("a response logged twice is counted once",
      s[0]["requests"] == 2 and s[0]["output_tokens"] == 140, s[0])
check("the token kinds stay apart",
      (s[0]["cache_read_input_tokens"], s[0]["cache_creation_input_tokens"],
       s[0]["input_tokens"]) == (11000, 700, 6), s[0])
check("duration runs from the order to the last entry",
      s[0]["duration_s"] == 150, s[0]["duration_s"])
check("a work order quoted in a tool result does not cut a new slot",
      all(r["run"] != "2026-01-01-other" for r in s))
check("a line that is not JSON is skipped, not fatal", s[0]["model"])

print("B - a lane resumed for a second order")
t = transcript([
    order("2026-01-01-demo", "04", "2026-01-01T10:00:00.000Z"),
    reply("m1", "2026-01-01T10:01:00.000Z", 100),
    order("2026-01-01-demo", "07", "2026-01-01T11:00:00.000Z", as_blocks=True),
    reply("m2", "2026-01-01T11:00:30.000Z", 25),
])
s = usage.slots(t)
check("the transcript is cut into two slots",
      [r["slot"] for r in s] == ["04", "07"], s)
check("each keeps only its own usage",
      [r["output_tokens"] for r in s] == [100, 25], s)
check("the first slot ends before the second order",
      s[0]["duration_s"] == 60, s[0]["duration_s"])

print("C - writing")
root = Path(tempfile.mkdtemp())
run = root / "2026-01-01-demo"
run.mkdir()
n = usage.record(t, run)
check("record writes one file per slot of that run", n == 2, n)
got = json.loads((run / "07-usage.json").read_text(encoding="utf-8"))
check("the file holds the slot's numbers",
      got["output_tokens"] == 25 and got["source"] == t.name, got)
check("a transcript for another run writes nothing here",
      usage.record(t, root / "2026-01-01-other") == 0)
check("a slot whose run dir is missing is skipped",
      usage.write_slot(root / "no-such-run", s[0]) is None)

print("D - what it does when the source is not what it expects")
check("a missing transcript yields no slots",
      usage.slots(root / "nope.jsonl") == [])
check("a transcript with no work order yields no slots",
      usage.slots(transcript([reply("m1", "2026-01-01T10:00:00Z", 5)])) == [])
check("an order with no reply after it is not a measured slot",
      usage.slots(transcript([order("r", "01", "2026-01-01T10:00:00Z")])) == [])
t = transcript([order("r", "01", None), reply("m1", None, 5)])
check("entries with no timestamp still count, with no duration",
      usage.slots(t)[0]["duration_s"] is None)

# A resumed lane gets its order by SendMessage, wrapped and annotated - seen
# in run 2026-11-20-s3-7-catalogue-file, where slots 13, 14 and 15 were folded
# into the slots their lanes had filled before.
resumed = {"type": "user", "timestamp": "2026-01-01T11:00:00Z", "message": {
    "content": "The coordinator sent a message while you were working:" + chr(10)
               + "WORK ORDER r/13 — re-run of the review gate" + chr(10)}}
t = transcript([order("r", "11", "2026-01-01T10:00:00Z"),
                reply("m1", "2026-01-01T10:01:00Z", 5), resumed,
                reply("m2", "2026-01-01T11:02:00Z", 7)])
check("an order resumed by message, with words after the slot, opens its own slot",
      [(s["slot"], s["output_tokens"]) for s in usage.slots(t)]
      == [("11", 5), ("13", 7)], usage.slots(t))

print("F - an order handed over as a file")
# From 2026-12-14 the los-tres orchestrator wrote each order to
# `<nn>-order.md` and sent the lane its path; nine runs went unmeasured.
PTR = ("Your work order is the file C:\\repo\\agentic\\runs\\2026-01-01-demo"
       "\\{}-order.md. Read it in full and carry it out.")


def pointer(slot: str, ts: str, text: str = PTR) -> dict:
    return {"type": "user", "timestamp": ts,
            "message": {"content": text.format(slot)}}


t = transcript([pointer("07", "2026-01-01T10:00:00Z"),
                reply("m1", "2026-01-01T10:01:00Z", 9)])
s = usage.slots(t)
check("a prompt that names the order file opens that slot",
      [(r["run"], r["slot"], r["output_tokens"]) for r in s]
      == [("2026-01-01-demo", "07", 9)], s)
t = transcript([pointer("07", "2026-01-01T10:00:00Z", "runs/2026-01-01-demo/"
                        "{}-order.md is yours; runs/2026-01-01-demo/03-order.md"
                        " is the one before it."),
                reply("m1", "2026-01-01T10:01:00Z", 9)])
check("a text naming two order files hands over neither",
      usage.slots(t) == [], usage.slots(t))
t = transcript([pointer("07", "2026-01-01T10:00:00Z"),
                reply("m1", "2026-01-01T10:01:00Z", 9),
                tool_result("runs/2026-01-01-demo/03-order.md", "2026-01-01T10:01:30Z"),
                pointer("07", "2026-01-01T10:02:00Z",
                        "One more thing on runs/2026-01-01-demo/{}-order.md"),
                reply("m2", "2026-01-01T10:03:00Z", 4),
                order("2026-01-01-demo", "09", "2026-01-01T11:00:00Z"),
                reply("m3", "2026-01-01T11:01:00Z", 2)])
s = usage.slots(t)
check("a second message about the same slot does not cut it, and the two "
      "forms mix in one transcript",
      [(r["slot"], r["output_tokens"], r["duration_s"]) for r in s]
      == [("07", 13, 180), ("09", 2, 60)], s)

print("O - the orchestrator's requests, split by run")


def typed(text: str, ts: str) -> dict:
    return {"type": "user", "timestamp": ts, "message": {"content": text}}


def call(mid: str, ts: str, read: int, name: str, **inp) -> dict:
    e = reply(mid, ts, 10, read=read)
    e["message"]["content"] = [{"type": "tool_use", "name": name, "input": inp}]
    return e


A, B = "2026-01-01-first", "2026-01-02-second"
session = [
    typed("build the thing", "2026-01-01T09:00:00Z"),
    reply("i1", "2026-01-01T09:00:05Z", 10, read=1000),
    call("i2", "2026-01-01T09:00:10Z", 2000, "Write",
         file_path=f"C:\\repo\\agentic\\runs\\{A}\\run.md", content="# RUN"),
    call("i3", "2026-01-01T09:01:00Z", 3000, "Agent",
         prompt=f"WORK ORDER {A}/01\nlane: recon\n"),
    tool_result("head", "2026-01-01T09:05:00Z"),
    call("i4", "2026-01-01T09:05:10Z", 9000, "Bash",
         command=f"python scripts/ledger.py agentic/runs/{A} --row x"),
    call("i4", "2026-01-01T09:05:11Z", 9000, "Bash", command="echo again"),
    {"type": "user", "isMeta": True, "timestamp": "2026-01-01T09:06:00Z",
     "message": {"content": "a hand-back note from the harness"}},
    reply("i5", "2026-01-01T09:06:10Z", 10, read=4000),
    typed("what is the weather", "2026-01-01T09:10:00Z"),
    reply("c1", "2026-01-01T09:10:05Z", 10, read=50000),
    typed("now the second thing", "2026-01-02T09:00:00Z"),
    reply("j1", "2026-01-02T09:00:05Z", 10, read=100),
    call("j2", "2026-01-02T09:00:10Z", 200, "Read",
         file_path=f"agentic/runs/{A}/01-recon.md"),
    call("j3", "2026-01-02T09:00:20Z", 300, "Bash",
         command=f"python scripts/ledger.py agentic/runs/{B} --next x"),
]
recs = {r["run"]: r for r in usage.orchestrator(transcript(session, "s1.jsonl"))}
check("each run the session worked on gets a record", sorted(recs) == [A, B],
      sorted(recs))
a, b = recs.get(A, {}), recs.get(B, {})
check("the requests before the ledger is opened belong to that run, and one "
      "message id counts once", a.get("requests") == 5, a)
check("a harness note does not end the run's stretch",
      a.get("cache_read_input_tokens") == 19000, a)
check("the largest context one request carried is kept",
      a.get("peak_context") == 9003, a.get("peak_context"))
check("a typed turn that names no run is dropped",
      a.get("ended") == "2026-01-01T09:06:10Z", a.get("ended"))
check("reading an earlier run's artifact charges the run doing the reading",
      (b.get("requests"), b.get("cache_read_input_tokens")) == (3, 600), b)
again = usage.orchestrator(transcript(session, "s2.jsonl"),
                           {"i1", "i2", "i3", "i4", "i5"})
check("a resumed session's repeated entries are not counted again",
      [r["run"] for r in again] == [B], again)
m = usage.merge(dict(a), dict(b))
check("two records of one run add up, and the span covers both",
      (m["requests"], m["peak_context"], m["span_s"]) == (8, 9003, 86415), m)
root = Path(tempfile.mkdtemp())
(root / A).mkdir()
check("the record is written into an existing run dir only",
      usage.write_orchestrator(root / A, recs[A]) is not None
      and usage.write_orchestrator(root / B, recs[B]) is None)
check("and its name is not a slot's usage file",
      not list((root / A).glob("[0-9]*-usage.json")))
check("an unreadable session transcript yields no record",
      usage.orchestrator(root / "nope.jsonl") == [])
sent = [typed("go", "2026-01-03T09:00:00Z"),
        call("k1", "2026-01-03T09:00:05Z", 70, "Bash",
             command=f"cat agentic/runs/{A}/02-order.md"),
        call("k2", "2026-01-03T09:00:10Z", 500, "Agent",
             prompt=f"Your work order is the file agentic/runs/{B}/04-order.md.")]
recs = {r["run"]: r for r in usage.orchestrator(transcript(sent, "s3.jsonl"))}
check("an order sent as a file names its run; reading one in the shell does not",
      sorted(recs) == [B] and recs[B]["cache_read_input_tokens"] == 570, recs)

n_fail = sum(1 for _, c, _ in results if not c)
print(f"\n{len(results) - n_fail}/{len(results)} passed")
sys.exit(1 if n_fail else 0)
