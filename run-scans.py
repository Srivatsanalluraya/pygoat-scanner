#!/usr/bin/env python3
"""
run_scans.py

Usage:
  python run_scans.py                 # scans current directory (.)
  python run_scans.py --target pygoat # scans directory 'pygoat'

This script runs Bandit, Semgrep, and pip-audit and writes reports to:
  security-reports/<target-name>/
"""

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def run(cmd, cwd=None, capture=True):
    print(f"\n>>> Running: {' '.join(cmd)} (cwd={cwd})")
    res = subprocess.run(cmd, cwd=cwd, capture_output=capture, text=True)
    if res.stdout:
        print(res.stdout)
    if res.stderr:
        print("--- stderr ---")
        print(res.stderr)
    return res

def ensure_tools():
    tools = ["bandit", "semgrep", "pip-audit"]
    for t in tools:
        chk = subprocess.run([sys.executable, "-m", "pip", "show", t], capture_output=True, text=True)
        if chk.returncode != 0:
            print(f"Installing {t} ...")
            run([sys.executable, "-m", "pip", "install", "--upgrade", t], capture=False)

def create_report_dir(target_name):
    dirpath = ROOT / "security-reports" / target_name
    dirpath.mkdir(parents=True, exist_ok=True)
    return dirpath

def run_bandit(target_path, outpath):
    run(["bandit", "-r", str(target_path), "-f", "json",_]()
