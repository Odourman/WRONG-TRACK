#!/usr/bin/env python3
"""Compatibility entry point; all builds go to the isolated ROM DEV V path."""
import argparse, os, subprocess, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--dasm',default=os.environ.get('DASM','tools/dasm'))
    ap.add_argument('--preserve-evidence',action='store_true',help=argparse.SUPPRESS)
    args=ap.parse_args()
    cmd=[sys.executable,str(ROOT/'tools/build_romdev_v.py'),args.dasm]
    subprocess.run(cmd,cwd=ROOT,check=True)
if __name__=='__main__': main()
