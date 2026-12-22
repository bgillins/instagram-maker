"""Extra sound effects from ElevenLabs (key injected by the session proxy). Cached in assets/sfx."""
import json, os, pathlib, ssl, urllib.request
from concurrent.futures import ThreadPoolExecutor
O = pathlib.Path(__file__).resolve().parent.parent/"assets/sfx"; CA = "/root/.ccr/ca-bundle.crt"; C = ssl.create_default_context(cafile=CA if os.path.exists(CA) else None)
X = dict(desert=("Hot desert suburb at noon, steady cicadas buzzing, light dry breeze, no traffic, no voices", 7), rain=("Heavy monsoon rain hammering on concrete roof tiles, water gushing, one distant low thunder rumble", 5), wallbreak=("Short cinematic whoosh rushing forward ending in plaster and stucco cracking open with crumbling debris", 2.2), whoosh=("Soft quick cinematic air whoosh transition, clean", 1.0), boxes=("Cardboard box sliding on carpet, short", 1.4), dive=("Deep smooth cinematic zoom-in whoosh, long, descending, subtle low rumble", 3.5), roller=("Wet paint roller rolling on a wall, three quick strokes, close up", 2.0), tape=("Metal tape measure blade pulled out quickly then stops, close up", 1.0))
def go(k):
    p = O/f"{k}.mp3"
    if p.exists(): return k, "cached"
    r = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation", data=json.dumps(dict(text=X[k][0], duration_seconds=X[k][1], prompt_influence=.5)).encode(), headers={"xi-api-key": os.environ.get("ELEVENLABS_API_KEY", "proxy-injected"), "Content-Type": "application/json"}); p.write_bytes(urllib.request.urlopen(r, context=C, timeout=100).read()); return k, p.stat().st_size
with ThreadPoolExecutor(4) as e: print(list(e.map(go, X)))
