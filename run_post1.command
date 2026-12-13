#!/bin/bash
# Double-click this file in Finder to run post 1's experiment end to end.
# It opens the repo in VS Code, installs what's needed, runs every available model, and shows the chart.

set -u
cd "$(dirname "$0")" || exit 1
REPO="$(pwd)"

echo "== Opening the repo in VS Code"
open -a "Visual Studio Code" "$REPO" 2>/dev/null || echo "(VS Code not found; continuing)"

echo "== Setting up Python (venv + requirements)"
{ python3 -m venv .venv && source .venv/bin/activate && pip install --quiet -r requirements.txt; } \
  || { echo "Python setup failed"; read -r -p "Press Return to close"; exit 1; }

echo "== Checking Ollama"
if ! curl -s http://localhost:11434/api/tags >/dev/null; then
  echo "Starting Ollama..."
  open -a Ollama 2>/dev/null || (ollama serve >/dev/null 2>&1 &)
  sleep 5
fi
if curl -s http://localhost:11434/api/tags >/dev/null; then
  read -r -p "Download the three local models (about 14 GB in total, first time only)? [y/N] " PULL
  if [[ "${PULL:-n}" =~ ^[Yy] ]]; then
    ollama pull llama3.1:8b && ollama pull qwen2.5:7b && ollama pull mistral:7b
  else
    echo "Skipping downloads; local models you already have will still run."
  fi
else
  echo "Ollama isn't running; local models will be skipped."
fi

echo
echo "== Free Groq API key (optional; press Return to skip the hosted models)"
echo "   Your typing is hidden and the key is only used for this run."
read -r -s -p "Groq API key (console.groq.com): " GROQ_API_KEY; echo
[ -n "$GROQ_API_KEY" ] && export GROQ_API_KEY

read -r -p "Runs per request: 20 for the real post, 5 for a quick check [20]: " N
N="${N:-20}"

echo
echo "== Running the experiment (caffeinate keeps the Mac awake; keep it plugged in with the lid open)"
caffeinate -i python3 run_all.py 01-action-stability --n "$N"

echo
echo "== Analysing"
cd 01-action-stability && python3 analyze.py && open results/chart.png && open -a "Visual Studio Code" results/summary.md 2>/dev/null

echo
read -r -p "Done. Results are in 01-action-stability/results. Press Return to close."
