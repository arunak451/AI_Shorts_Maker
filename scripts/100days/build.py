"""Builds public/scripts.json and scripts/100days/README.md from b01.py ... b10.py."""
import json, pathlib
here = pathlib.Path(__file__).parent
days = []
for i in range(1, 11):
    ns = {}; exec((here / f"b{i:02d}.py").read_text(encoding="utf-8"), ns); days += ns["D"]
assert [d[0] for d in days] == list(range(1, 101))
out = []
for day, title, name, summary, tamil in days:
    assert len(title) <= 32, title
    out.append({"id": str(day), "name": f"Day {day} – {name}", "title": title, "summary": summary,
                "yt": f"{name} | Day {day}/100 AI in Tamil #shorts", "tamil": tamil.strip()})
(here.parent.parent / "public/scripts.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
md = ["# 100 Days of AI & ML – Tamil Shorts scripts", "",
      "Each script is ~65-80 words (~45-60 s of speech). Edit b01.py ... b10.py, then run `python3 scripts/100days/build.py`.", "",
      "| Day | Screen title | Topic |", "|---|---|---|"]
md += [f"| {d['id']} | {d['title']} | {d['summary']} |" for d in out]
(here / "README.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print(len(out), "scripts")
