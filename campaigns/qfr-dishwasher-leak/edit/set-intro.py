"""Set the case-file intro length in index.html. Usage: python3 set-intro.py full|short|none
full = 3.6s (lines type on), short = 1.2s (file already filled in, stamp, punch in), none = no intro."""
import re, sys

mode = sys.argv[1]
NEW = {"full": 3.6, "short": 1.2, "none": 0.0}[mode]
h = open("index.html").read()
OLD = float(re.search(r"const I = ([\d.]+);", h).group(1))
BODY = 26.1

def shift(m):
    tag = m.group(0)
    if re.search(r'id="(root|intro|introsfx|flash)"', tag):
        return tag
    return re.sub(r'data-start="([\d.]+)"', lambda s: f'data-start="{round(float(s.group(1)) - OLD + NEW, 2):g}"', tag)

h = re.sub(r"<(video|div|audio)\b[^>]*data-start=[^>]*>", shift, h)
total = f"{round(BODY + NEW, 2):g}"
h = re.sub(r'(data-composition-id="main" data-start=")[-\d.]+(" data-duration=")[\d.]+', r"\g<1>0\g<2>" + total, h)
h = re.sub(r'(id="flash" class="clip" data-start="0" data-duration=")[\d.]+', r"\g<1>" + total, h)
dur = f"{NEW:g}" if NEW else "0.04"
h = re.sub(r'(id="intro" class="clip" data-start="0" data-duration=")[\d.]+', r"\g<1>" + dur, h)
h = re.sub(r'(id="introsfx" src=")[^"]+(" data-start="0" data-duration=")[\d.]+',
           r"\g<1>media/intro-audio" + ("-short" if mode == "short" else "") + r".m4a\g<2>" + dur, h)
h = re.sub(r'(id="introsfx"[^>]*data-volume=")[\d.]+', r"\g<1>" + ("0" if mode == "none" else "1"), h)
h = re.sub(r"const I = [\d.]+;", f"const I = {NEW:g};", h)
h = re.sub(r'(#intro \{ z-index: 60; background: #000; overflow: hidden;)( display: none;)?', r"\1" + (" display: none;" if mode == "none" else ""), h)

FULL = '''      tl.fromTo("#introcam", { scale: 1.5, y: 520, rotation: -5 }, { scale: 1.0, y: 0, rotation: 0, duration: 0.36, ease: "steps(6)" }, 0);
      tl.fromTo("#introfade", { opacity: 1 }, { opacity: 0, duration: 0.24, ease: "steps(4)" }, 0);
      tl.fromTo("#introcam", { scale: 1.0 }, { scale: 1.05, duration: 2.9, ease: "none", immediateRender: false }, 0.36);
      [[570,16],[620,19],[700,20],[730,21],[570,18],[460,14]].forEach(([w,n],i) => {
        tl.fromTo(`#ln${i+1}`, { width: 0 }, { width: w, duration: 0.2, ease: `steps(${n})` }, 0.5 + i * 0.25);
      });
      const K = 2.1;
      tl.fromTo("#stamp", { opacity: 0, scale: 2.4 }, { opacity: 1, scale: 1, duration: 0.09, ease: "steps(3)" }, K);
      [[14,-10],[-12,8],[7,-5],[0,0]].forEach(([x,y],i) => tl.to("#dossier", { x, y, duration: 0.04, ease: "none" }, K + 0.09 + i*0.04));
      tl.fromTo("#qfr", { opacity: 0 }, { opacity: 1, duration: 0.12, ease: "steps(2)" }, K + 0.3);
      tl.set("#press", { opacity: 0 }, 0);
      [2.55, 2.95].forEach((t) => { tl.set("#press", { opacity: 1 }, t); tl.set("#press", { opacity: 0 }, t + 0.25); });
      tl.set("#press", { opacity: 1 }, 3.3);
      tl.to("#introcam", { scale: 3.4, duration: 0.3, ease: "power3.in", overwrite: "auto" }, 3.3);
      tl.fromTo("#flash", { opacity: 0.8 }, { opacity: 0, duration: 0.18, ease: "power2.out", immediateRender: false }, I);
'''
SHORT = '''      // Short intro: the file is already filled in. Land, stamp, punch into the photo.
      tl.fromTo("#introcam", { scale: 1.3, y: 260 }, { scale: 1.0, y: 0, duration: 0.18, ease: "steps(4)" }, 0);
      tl.fromTo("#introfade", { opacity: 1 }, { opacity: 0, duration: 0.1, ease: "steps(2)" }, 0);
      const K = 0.3;
      tl.fromTo("#stamp", { opacity: 0, scale: 2.4 }, { opacity: 1, scale: 1, duration: 0.09, ease: "steps(3)" }, K);
      [[14,-10],[-12,8],[7,-5],[0,0]].forEach(([x,y],i) => tl.to("#dossier", { x, y, duration: 0.04, ease: "none" }, K + 0.09 + i*0.04));
      tl.to("#introcam", { scale: 3.4, duration: 0.3, ease: "power3.in", overwrite: "auto" }, 0.9);
      tl.fromTo("#flash", { opacity: 0.8 }, { opacity: 0, duration: 0.18, ease: "power2.out", immediateRender: false }, I);
'''
a = h.index("      // Case-file intro:"); a = h.index("\n", a) + 1
b = h.index('      // The "shot":')
h = h[:a] + {"full": FULL, "short": SHORT, "none": ""}[mode] + "\n" + h[b:]
open("index.html", "w").write(h)
print(mode, "intro =", NEW, "total =", total)
