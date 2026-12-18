#!/usr/bin/env python3
"""Fail if the `agents` entry's agent list drifts from lx-wnk/agents.

lx-wnk/agents keeps its agents in subagents/ (not the default agents/ folder),
so this catalog must list every file; a missing entry silently drops an agent.
Usage: check_agents_list.py [path-or-url of lx-wnk/agents marketplace.json]
"""
import json
import sys
import urllib.request

SOURCE = sys.argv[1] if len(sys.argv) > 1 else (
    "https://raw.githubusercontent.com/lx-wnk/agents/main/.claude-plugin/marketplace.json")


def load(src):
    if src.startswith("https://"):
        with urllib.request.urlopen(src, timeout=30) as r:
            return json.load(r)
    with open(src, encoding="utf-8") as f:
        return json.load(f)


def bundle(catalog):
    return next(p for p in catalog["plugins"] if p["name"] == "agents")


ours = sorted(bundle(load(".claude-plugin/marketplace.json")).get("agents", []))
theirs = sorted(bundle(load(SOURCE))["agents"])
if ours != theirs:
    print("agents list drifted from lx-wnk/agents:")
    for path in sorted(set(theirs) - set(ours)):
        print(f"  missing here: {path}")
    for path in sorted(set(ours) - set(theirs)):
        print(f"  not in lx-wnk/agents: {path}")
    sys.exit(1)
print(f"OK: {len(ours)} agents match lx-wnk/agents")
