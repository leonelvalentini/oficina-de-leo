#!/usr/bin/env python3
"""Turns an audio file into text on your own computer. Setup: see README.md"""
import sys
from faster_whisper import WhisperModel

if len(sys.argv) < 2:
    sys.exit("Usage: transcribe.py AUDIO [small|medium]")
model = WhisperModel(sys.argv[2] if len(sys.argv) > 2 else "medium", device="cpu", compute_type="int8")
parts, _ = model.transcribe(sys.argv[1], vad_filter=True)
for p in parts:
    print(f"[{int(p.start) // 60:02d}:{int(p.start) % 60:02d}] {p.text.strip()}", flush=True)
