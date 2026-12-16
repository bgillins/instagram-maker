#!/usr/bin/env python3
"""Generate per-scene voiceover for scenes that have a "vo" line (MP3 + word timings) with ElevenLabs.

Cached by text hash in build/vo/, so editing one line only re-generates that line.
Usage: python3 tools/voiceover.py [video_id ...]
"""
import base64, hashlib, json, os, ssl, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / "spec.json").read_text())
OUT = ROOT / "build" / "vo"
OUT.mkdir(parents=True, exist_ok=True)

CA = "/root/.ccr/ca-bundle.crt"
CTX = ssl.create_default_context(cafile=CA if os.path.exists(CA) else None)
# The key is injected by the session proxy; locally, set ELEVENLABS_API_KEY.
KEY = os.environ.get("ELEVENLABS_API_KEY", "proxy-injected")


def words_from_alignment(al):
    chars, starts, ends = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    words, cur, ws = [], "", None
    for c, s, e in zip(chars, starts, ends):
        if c.isspace():
            if cur:
                words.append({"w": cur, "s": ws, "e": prev_e})
            cur, ws = "", None
            continue
        if ws is None:
            ws = s
        cur += c
        prev_e = e
    if cur:
        words.append({"w": cur, "s": ws, "e": prev_e})
    return words


def tts(text):
    h = hashlib.sha1((SPEC["voice"]["id"] + SPEC["voice"]["model"] + text).encode()).hexdigest()[:12]
    mp3, js = OUT / f"{h}.mp3", OUT / f"{h}.json"
    if mp3.exists() and js.exists():
        return h
    body = json.dumps({
        "text": text,
        "model_id": SPEC["voice"]["model"],
        "voice_settings": {"stability": 0.55, "similarity_boost": 0.8, "style": 0.15, "use_speaker_boost": True},
    }).encode()
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{SPEC['voice']['id']}/with-timestamps?output_format=mp3_44100_128",
        data=body, headers={"xi-api-key": KEY, "Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, context=CTX, timeout=120) as r:
        d = json.loads(r.read())
    mp3.write_bytes(base64.b64decode(d["audio_base64"]))
    al = d.get("normalized_alignment") or d["alignment"]
    js.write_text(json.dumps({"text": text, "words": words_from_alignment(al),
                              "duration": al["character_end_times_seconds"][-1]}, indent=1))
    print("  generated", h, repr(text[:50]))
    return h


def main():
    only = set(sys.argv[1:])
    for v in SPEC["videos"]:
        if only and v["id"] not in only:
            continue
        print(v["id"])
        for sc in v["scenes"]:
            if sc.get("vo"):
                tts(sc["vo"])


if __name__ == "__main__":
    main()
