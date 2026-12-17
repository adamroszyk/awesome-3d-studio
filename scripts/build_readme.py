"""Build README.md from repos.json: a card grid per category (preview, live star badge, what it is, quickstart)."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((root / "repos.json").read_text())

def card(r):
    med = r["media"]; src = f"media/{med}"
    badge = f"https://img.shields.io/github/stars/{r['repo']}?style=flat&logo=github&label=%E2%98%85&color=0d1117"
    tag = f"<sub>{r['tag']}</sub>"
    note = f"<br><sub><i>{r['media_note']}</i></sub>" if r.get("media_note") else ""
    return (f'<td width="50%" valign="top">\n\n<a href="https://github.com/{r["repo"]}"><img src="{src}" width="100%" alt="{r["name"]} preview"></a>{note}\n\n'
            f'**{r["n"]:02d} · [{r["name"]}](https://github.com/{r["repo"]})** {tag} <img src="{badge}" height="16" alt="stars">\n\n'
            f'{r["what"]}\n\n```bash\n{r["try"]}\n```\n\n</td>')

out = [(root / "templates/head.md").read_text()]
for cat in data["categories"]:
    out.append(f'\n## {cat["title"]}\n\n{cat.get("blurb", "")}\n\n<table>')
    rs = cat["repos"]
    for i in range(0, len(rs), 2):
        cells = [card(r) for r in rs[i:i+2]] + ([] if len(rs[i:i+2]) == 2 else ['<td width="50%"></td>'])
        out.append("<tr>\n" + "\n".join(cells) + "\n</tr>")
    out.append("</table>\n")
out.append((root / "templates/tail.md").read_text())
(root / "README.md").write_text("\n".join(out))
print("README.md written")
