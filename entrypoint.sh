#!/bin/bash
set -e

# Pass inputs from action.yml into the python executor
python3 /llm_firewall.py "$1" "$2"
