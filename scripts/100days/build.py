"""Builds public/scripts.json and scripts/100days/README.md from b01.py ... b10.py."""
import json, pathlib, re
CHANNEL = "https://www.youtube.com/channel/UCo1KPrjb2q77NFdaFUS86zA"

def tag(title):
    words = re.findall(r"[A-Za-z0-9]+", re.sub(r"Day 100.*| in 60 sec", "", title))
    t = "".join(w[0].upper() + w[1:] for w in words)
    return f"#{t}" if t and not t[0].isdigit() else ""

def description(day, name, title, summary, tamil, nxt):
    hook = tamil.strip().split("\n")[0]
    lines = [f"Day {day}/100 – {name} 🤖", "", hook, summary, ""]
    if nxt: lines.append(f"⏭️ Tomorrow: Day {nxt[0]} – {nxt[2]}")
    else:   lines.append("🎉 The last day of the series. Thank you for learning with me!")
    lines += ["📚 100 Days of AI & ML in Tamil – one simple concept every day.",
              f"🔔 Subscribe: {CHANNEL}?sub_confirmation=1", "",
              "ℹ️ This video uses an AI-generated avatar and AI voice.", "",
              " ".join(x for x in ["#AI", "#MachineLearning", "#Tamil", "#TamilTech", "#100DaysOfAI", tag(title), "#shorts"] if x)]
    return "\n".join(lines)
here = pathlib.Path(__file__).parent
days = []
for i in range(1, 11):
    ns = {}; exec((here / f"b{i:02d}.py").read_text(encoding="utf-8"), ns); days += ns["D"]
assert [d[0] for d in days] == list(range(1, 101))
out = []
for i, (day, title, name, summary, tamil) in enumerate(days):
    assert len(title) <= 32, title
    yt = f"{name} | Day {day}/100 AI in Tamil #shorts"
    assert len(yt) <= 100, yt
    desc = description(day, name, title, summary, tamil, days[i + 1] if i + 1 < len(days) else None)
    assert len(desc) <= 5000 and "<" not in desc and ">" not in desc, day
    out.append({"id": str(day), "name": f"Day {day} – {name}", "title": title, "summary": summary,
                "yt": yt, "desc": desc, "tamil": tamil.strip()})
(here.parent.parent / "public/scripts.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
md = ["# 100 Days of AI & ML – Tamil Shorts scripts", "",
      "Each script is ~65-80 words (~45-60 s of speech). Edit b01.py ... b10.py, then run `python3 scripts/100days/build.py`.", "",
      "| Day | Screen title | Topic |", "|---|---|---|"]
md += [f"| {d['id']} | {d['title']} | {d['summary']} |" for d in out]
(here / "README.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print(len(out), "scripts")
