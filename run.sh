#!/bin/bash
cd "$(dirname "$0")" || exit 1
mkdir -p logs
venv/bin/python src/main.py > logs/last_run.log 2>&1
