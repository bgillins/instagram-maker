"""Derive shot lengths from the voiceover timings -> shots.json"""
import json, hashlib, pathlib
R = pathlib.Path(__file__).resolve().parent.parent; S = json.loads((R/"spec.json").read_text()); FPS = 24
pad = dict(room=(.35,.45), leak=(.25,.6), soak=(.2,.5), window=(.2,.5), macro=(.2,.6), grow=(.2,.7), outside=(.2,.5), burst=(.15,1.0), open=(.3,.7), fix=(.2,.5), end=(.25,2.2))
sh = {}; seq = []; t = 0
for sc in S["videos"][0]["scenes"]:
    h = hashlib.sha1((S["voice"]["id"]+S["voice"]["model"]+sc["vo"]).encode()).hexdigest()[:12]; d = json.loads((R/f"build/vo/{h}.json").read_text())
    a, b = pad[sc["id"]]; n = round((a+d["duration"]+b)*FPS); seq.append(dict(id=sc["id"], vo=h, start=t, frames=n, vo_at=t/FPS+a, vo_len=d["duration"])); sh[sc["id"]] = dict(frames=n); t += n
n = sh.pop("fix")["frames"]; k = round(n*.52); sh["fix1"] = dict(frames=k); sh["fix2"] = dict(frames=n-k); sh["roomcut"] = dict(frames=sh["room"]["frames"], start=sh["room"]["frames"]-22)
json.dump(dict(fps=FPS, total=t, days=dict(soak=[.12,1.0], window=[1.0,2.0], grow=[3.0,18.1]), seq=seq, shots=sh), open(R/"shots.json","w"), indent=1); print(t, t/FPS, sh)
