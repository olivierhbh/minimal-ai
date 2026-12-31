#!/usr/bin/env python3
"""Run one headless Claude Code session with the model-routing plugin and
report which model did what.

Usage: run_case.py <label> <cwd> <prompt> [main_model] [effort]
Raw events are kept in tests/_runs/<label>.jsonl
"""
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "model-routing"
RUNS = ROOT / "tests" / "_runs"


def main() -> int:
    label, cwd, prompt = sys.argv[1], sys.argv[2], sys.argv[3]
    main_model = sys.argv[4] if len(sys.argv) > 4 else "sonnet"
    effort = sys.argv[5] if len(sys.argv) > 5 else "medium"
    RUNS.mkdir(parents=True, exist_ok=True)
    raw_path = RUNS / f"{label}.jsonl"

    cmd = [
        "claude", "-p", prompt,
        "--model", main_model,
        "--effort", effort,
        "--plugin-dir", str(PLUGIN),
        "--setting-sources", "project,local",
        "--output-format", "stream-json",
        "--verbose",
    ]
    if os.environ.get("RESUME"):
        cmd += ["--resume", os.environ["RESUME"]]
    proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=540)
    raw_path.write_text(proc.stdout)

    init, result = {}, {}
    delegations, models_seen = [], {}
    for line in proc.stdout.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        kind = ev.get("type")
        if kind == "system" and ev.get("subtype") == "init":
            init = ev
        elif kind == "assistant":
            msg = ev.get("message", {})
            where = "sous-agent" if ev.get("parent_tool_use_id") else "principal"
            key = (where, msg.get("model"))
            models_seen[key] = models_seen.get(key, 0) + 1
            for block in msg.get("content", []):
                if block.get("type") == "tool_use" and block.get("name") in ("Agent", "Task"):
                    delegations.append(block.get("input", {}).get("subagent_type", "?"))
        elif kind == "result":
            result = ev

    print(f"=== {label}")
    print("modèle principal :", init.get("model"))
    agents = init.get("agents") or []
    print("agents chargés   :", ", ".join(a for a in agents if "reader" in a or "expert" in a) or "(aucun du plugin)",
          f"(+{len(agents)} au total)")
    cmds = init.get("slash_commands") or []
    print("commande expert  :", [c for c in cmds if "expert" in c])
    print("délégations      :", delegations or "aucune")
    for (where, model), n in sorted(models_seen.items()):
        print(f"messages         : {where:10s} {model} x{n}")
    for model, usage in (result.get("modelUsage") or {}).items():
        print(f"coût             : {model:22s} {usage.get('costUSD', 0):.4f} $"
              f"  (sortie {usage.get('outputTokens')} tokens)")
    print("coût total       :", f"{result.get('total_cost_usd', 0):.4f} $",
          "| tours :", result.get("num_turns"), "| erreur :", result.get("is_error"))
    refus = result.get("permission_denials") or []
    if refus:
        print("refus permission :", [r.get("tool_name") for r in refus])
    print("session          :", result.get("session_id"))
    print("réponse (début)  :", (result.get("result") or proc.stderr or "")[:400].replace("\n", " "))
    return 0


if __name__ == "__main__":
    sys.exit(main())
