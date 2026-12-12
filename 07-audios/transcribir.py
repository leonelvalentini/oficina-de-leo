#!/usr/bin/env python3
"""Pasa un audio a texto en tu computadora. Instalación: ver LEEME.md"""
import sys
from faster_whisper import WhisperModel

if len(sys.argv) < 2:
    sys.exit("Uso: transcribir.py AUDIO [small|medium]")
modelo = WhisperModel(sys.argv[2] if len(sys.argv) > 2 else "medium", device="cpu", compute_type="int8")
partes, _ = modelo.transcribe(sys.argv[1], vad_filter=True)
for p in partes:
    print(f"[{int(p.start) // 60:02d}:{int(p.start) % 60:02d}] {p.text.strip()}", flush=True)
