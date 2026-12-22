#!/usr/bin/env python3
"""What a dispatch cost, read from the subagent's own transcript.

A ledger counts dispatches, and one dispatch can be ten times another. Claude
Code keeps a transcript per subagent, and every model request in it records its
token usage and a timestamp, so tokens and wall-clock time can be added up
instead of typed. This module does the adding; `report_head_gate.py` calls it
when a lane stops, and the command line backfills runs that already happened.

  usage.py <transcripts> <runs> [<runs> ...]

`<transcripts>` is a Claude Code project folder (`~/.claude/projects/<slug>`)
or any folder holding `agent-*.jsonl` below it. `<runs>` is a folder of run
dirs. Each slot found is written to `<runs>/<run-id>/<nn>-usage.json`; a slot
whose run dir is not there is counted and skipped. The session transcripts
beside them (`*.jsonl` not named `agent-*`) give each run's orchestrator record.

A transcript is cut at every work order in it, because a lane that was resumed
for a second order keeps one transcript across both slots. Each cut is one
slot's usage. An order is the `WORK ORDER <run>/<nn>` line in the text the lane
was sent, or that text naming the one file `runs/<run>/<nn>-order.md`; a later
message about the slot the lane is already on does not cut it again.

Three things about the source, each of which is a way to be wrong:

- One model response is logged once per content block, so a plain sum counts
  it two or three times. Usage is counted once per message id.
- The four token kinds are kept apart. Cache reads outnumber output a hundred
  to one and are priced far below it, so a single total says nothing.
- The transcript layout is not a documented interface, and the file can trail
  the conversation by a message. So nothing here raises: an unreadable file or
  line yields no slot, and the caller carries on. A missing usage file means
  "not measured", never "free".

The orchestrator's requests are in the main session's transcript, which one
session shares across runs and with talk that belongs to no run. `orchestrator`
splits it by the run each stretch worked on, and the command line writes the
result to `<runs>/<run-id>/usage-orchestrator.json`. No hook writes that file:
a run's last requests come after its last lane has stopped.
"""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime
from pathlib import Path

TOKEN_KEYS = ("input_tokens", "cache_creation_input_tokens",
              "cache_read_input_tokens", "output_tokens")
ORDER = re.compile(r"^\s*WORK ORDER\s+(\S+)/(\d+)\b", re.M)
RUN_PATH = re.compile(r"runs[/\\]+(\d{4}-\d\d-\d\d-[\w.-]+)")
ORDER_FILE = re.compile(
    r"runs[/\\]+(\d{4}-\d\d-\d\d-[\w.-]+)[/\\]+(\d+)-order\.md")
ORCHESTRATOR_FILE = "usage-orchestrator.json"
DISPATCH_TOOLS = ("Agent", "Task", "SendMessage")


def _order_named(text: str) -> tuple[str, str] | None:
    """(run id, slot) of the one work order this text hands over, or None.

    An order arrives in one of two forms. Inline: the text holds the
    `WORK ORDER <run>/<nn>` line. As a file: the text names
    `runs/<run>/<nn>-order.md` and the lane reads it - what the orchestrator
    did, unasked, from 2026-12-14, after which nine `los-tres` runs (106
    dispatches) had no usage file because only the first form was known here.
    A text that names two different order files hands over neither: it is
    talking about orders, and guessing which one would file the usage wrong.
    """
    m = ORDER.search(text)
    if m:
        return m.group(1), m.group(2)
    named = set(ORDER_FILE.findall(text))
    return named.pop() if len(named) == 1 else None


def _order_in(entry: dict) -> tuple[str, str] | None:
    """(run id, slot) if this entry is a work order handed to the lane.

    Only the text a lane was *sent* counts. A tool result that quotes a work
    order - a lane reading an earlier artifact - is not a new dispatch.
    """
    if entry.get("type") != "user":
        return None
    msg = entry.get("message")
    content = msg.get("content") if isinstance(msg, dict) else None
    if isinstance(content, list):
        content = "\n".join(b.get("text", "") for b in content
                            if isinstance(b, dict) and b.get("type") == "text")
    if not isinstance(content, str):
        return None
    return _order_named(content)


def _seconds(start: str | None, end: str | None) -> int | None:
    try:
        a = datetime.fromisoformat(start.replace("Z", "+00:00"))
        b = datetime.fromisoformat(end.replace("Z", "+00:00"))
    except (AttributeError, ValueError):
        return None
    return max(0, round((b - a).total_seconds()))


def slots(transcript: Path) -> list[dict]:
    """One record per work order found in this transcript, in order."""
    try:
        lines = transcript.read_text(encoding="utf-8",
                                     errors="replace").splitlines()
    except OSError:
        return []
    out: list[dict] = []
    cur: dict | None = None
    seen: set[str] = set()
    for line in lines:
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        if not isinstance(entry, dict):
            continue
        ts = entry.get("timestamp")
        order = _order_in(entry)
        if order and cur and order == (cur["run"], cur["slot"]):
            order = None        # a later message about the slot it is already on
        if order:
            cur = {"run": order[0], "slot": order[1], "model": None,
                   "requests": 0, **{k: 0 for k in TOKEN_KEYS},
                   "started": ts, "ended": ts}
            out.append(cur)
            continue
        if cur is None:
            continue
        if ts:
            cur["ended"] = ts
        msg = entry.get("message")
        if entry.get("type") != "assistant" or not isinstance(msg, dict):
            continue
        usage, mid = msg.get("usage"), msg.get("id")
        if not isinstance(usage, dict) or mid in seen:
            continue
        if mid:
            seen.add(mid)
        cur["requests"] += 1
        cur["model"] = msg.get("model") or cur["model"]
        for k in TOKEN_KEYS:
            v = usage.get(k)
            if isinstance(v, int):
                cur[k] += v
    for rec in out:
        rec["duration_s"] = _seconds(rec["started"], rec["ended"])
        rec["source"] = transcript.name
    return [r for r in out if r["requests"]]


def _typed(entry: dict) -> bool:
    """True for a prompt a person typed. A tool result or a harness note is not."""
    if entry.get("type") != "user" or entry.get("isMeta"):
        return False
    msg = entry.get("message")
    content = msg.get("content") if isinstance(msg, dict) else None
    if isinstance(content, str):
        return True
    return isinstance(content, list) and bool(content) and not any(
        isinstance(b, dict) and b.get("type") == "tool_result" for b in content)


def _run_worked_on(block: object) -> str | None:
    """The run a tool call belongs to, or None.

    Three calls count: an order sent to a lane, `ledger.py` run on the run's
    folder, and a file written into that folder. Reading an older run's
    artifacts does not, so a run that cites an earlier one is not charged to it.
    """
    if not isinstance(block, dict) or block.get("type") != "tool_use":
        return None
    inp = block.get("input")
    if not isinstance(inp, dict):
        return None
    if block.get("name") in ("Write", "Edit"):
        m = RUN_PATH.search(str(inp.get("file_path") or ""))
        return m.group(1) if m else None
    text = "\n".join(v for v in inp.values() if isinstance(v, str))
    m = ORDER.search(text)
    if m:
        return m.group(1)
    if block.get("name") in DISPATCH_TOOLS:
        sent = _order_named(text)
        if sent:
            return sent[0]
    m = RUN_PATH.search(text) if "ledger.py" in text else None
    return m.group(1) if m else None


def orchestrator(transcript: Path, seen: set | None = None) -> list[dict]:
    """One record per run this main-session transcript worked on.

    Each request goes to the run the session last worked on. A typed prompt
    ends that: the requests after it wait for the next call that names a run,
    and are dropped if the turn names none. `seen` carries message ids across
    transcripts, because a resumed session can repeat an earlier one's entries.
    """
    try:
        lines = transcript.read_text(encoding="utf-8",
                                     errors="replace").splitlines()
    except OSError:
        return []
    seen = set() if seen is None else seen
    recs: dict[str, dict] = {}
    cur: str | None = None
    waiting: list[tuple] = []

    def add(run: str, ts: str | None, msg: dict) -> None:
        rec = recs.setdefault(run, {
            "run": run, "model": None, "requests": 0,
            **{k: 0 for k in TOKEN_KEYS}, "peak_context": 0,
            "started": ts, "ended": ts})
        got = {k: v for k, v in msg["usage"].items() if isinstance(v, int)}
        rec["requests"] += 1
        rec["model"] = msg.get("model") or rec["model"]
        for k in TOKEN_KEYS:
            rec[k] += got.get(k, 0)
        rec["peak_context"] = max(rec["peak_context"],
                                  sum(got.get(k, 0) for k in TOKEN_KEYS[:3]))
        rec["started"] = rec["started"] or ts
        rec["ended"] = ts or rec["ended"]

    for line in lines:
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        if not isinstance(entry, dict) or entry.get("isSidechain"):
            continue
        if _typed(entry):
            cur, waiting = None, []
            continue
        msg = entry.get("message")
        if entry.get("type") != "assistant" or not isinstance(msg, dict):
            continue
        content = msg.get("content")
        named = next(filter(None, map(_run_worked_on, content
                                      if isinstance(content, list) else [])),
                     None)
        if named:
            cur = named
            for held in waiting:
                add(cur, *held)
            waiting = []
        mid = msg.get("id")
        if not isinstance(msg.get("usage"), dict) or mid in seen:
            continue
        if mid:
            seen.add(mid)
        if cur:
            add(cur, entry.get("timestamp"), msg)
        else:
            waiting.append((entry.get("timestamp"), msg))
    for rec in recs.values():
        rec["span_s"] = _seconds(rec["started"], rec["ended"])
        rec["sources"] = [transcript.name]
    return list(recs.values())


def merge(a: dict | None, b: dict) -> dict:
    """Two records of one run, from two transcripts, as one."""
    if a is None:
        return b
    for k in ("requests", *TOKEN_KEYS):
        a[k] += b[k]
    a["peak_context"] = max(a["peak_context"], b["peak_context"])
    a["model"] = a["model"] or b["model"]
    a["started"] = min(filter(None, (a["started"], b["started"])), default=None)
    a["ended"] = max(filter(None, (a["ended"], b["ended"])), default=None)
    a["span_s"] = _seconds(a["started"], a["ended"])
    a["sources"] += b["sources"]
    return a


def write_orchestrator(run_dir: Path, rec: dict) -> Path | None:
    """Write `usage-orchestrator.json` into an existing run dir."""
    if not run_dir.is_dir():
        return None
    path = run_dir / ORCHESTRATOR_FILE
    try:
        path.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
    except OSError:
        return None
    return path


def write_slot(run_dir: Path, rec: dict) -> Path | None:
    """Write `<nn>-usage.json` into an existing run dir. None if it is not there."""
    if not run_dir.is_dir():
        return None
    path = run_dir / f"{rec['slot']}-usage.json"
    try:
        path.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
    except OSError:
        return None
    return path


def record(transcript: Path, run_dir: Path) -> int:
    """Write every slot of this transcript that belongs to `run_dir`.

    The hook's entry point: it knows the run dir from the head it just
    checked, and a resumed lane's transcript may hold an earlier slot of the
    same run, which is rewritten with the same numbers.
    """
    n = 0
    for rec in slots(transcript):
        if rec["run"] == run_dir.name and write_slot(run_dir, rec):
            n += 1
    return n


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 2
    source, roots = Path(argv[0]), [Path(a) for a in argv[1:]]
    transcripts = sorted(source.rglob("agent-*.jsonl"))
    found = written = 0
    missing: dict[str, int] = {}
    for t in transcripts:
        for rec in slots(t):
            found += 1
            for root in roots:
                if write_slot(root / rec["run"], rec):
                    written += 1
                    break
            else:
                missing[rec["run"]] = missing.get(rec["run"], 0) + 1
    print(f"{len(transcripts)} transcripts, {found} slots found, "
          f"{written} written")
    for run, n in sorted(missing.items()):
        print(f"  no run dir for {run} ({n} slot(s))")
    sessions = [p for p in sorted(source.rglob("*.jsonl"))
                if not p.name.startswith("agent-")]
    seen: set = set()
    runs: dict[str, dict] = {}
    for t in sessions:
        for rec in orchestrator(t, seen):
            runs[rec["run"]] = merge(runs.get(rec["run"]), rec)
    n = sum(1 for rec in runs.values()
            if any(write_orchestrator(root / rec["run"], rec) for root in roots))
    print(f"{len(sessions)} session transcripts, {len(runs)} runs found, "
          f"{n} orchestrator records written")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(sys.argv[1:]))
