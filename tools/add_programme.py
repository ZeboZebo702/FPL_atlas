"""Add what the conference programme shows to the FPL programme files (only this atlas has this tool).

dblp lists the papers of the proceedings only. The programme of the conference also shows keynotes,
sessions and their chairs, panels, posters, the PhD forum and the demo night, and talks of the journal
track. These are read from the programme pages (one file per year: data/programme/fpl<year>.json)
and added to data/programs/fpl<year>.txt, which tools/import_dblp.py has written just before.

data/programme/fpl<year>.json:
    {"year": 2026, "source": "<address of the programme>", "read": "<date>", "note": "...",
     "sessions": [{"title": "...", "chairs": ["Name {Main Name Dblp...}", ...],
                   "items": [{"kind": "paper|poster|keynote|invited|talk|panel", "title": "...",
                              "authors": ["Name {Main Name Dblp...}", "Name [moderator]", ...]}]}]}
A name in braces is joined to a dblp person (found before by name: the only FPL author of nearby years
with this name, or the only dblp person with this full name); a name without braces is shown as printed.

How the file is written:
- every paper of the proceedings that the programme names is moved into its session (title compared
  with small differences allowed); the line from dblp is kept as it is;
- a paper in a poster session, the PhD forum or the demo night becomes a poster;
- what the proceedings do not have (keynotes, panels, journal-track talks, posters, PhD forum, demos)
  is written from the programme; a talk of a paper session that is not in the proceedings is written
  as a talk (@talk), so the paper numbers stay those of the proceedings;
- papers of the proceedings that the programme does not name stay at the top, outside the sessions.

Run:  python3 tools/import_dblp.py ... && python3 tools/add_programme.py
"""
import difflib
import json
import re

from atlas_lib import DATA, PROGRAMS, title_key

KIND = {"paper": "@talk ", "poster": "", "keynote": "@keynote ", "invited": "@invited ", "talk": "@talk ",
        "panel": "@panel "}


def close(a, b):
    return a == b or (min(len(a), len(b)) > 15 and difflib.SequenceMatcher(None, a, b).ratio() >= 0.88)


def surnames(authors):
    """last word of each printed name ("Jan Kuper {...}" -> "kuper")"""
    out = set()
    for a in authors:
        a = re.sub(r"\s*[{\[].*$", "", a).strip()
        if a:
            out.add(title_key(a.split()[-1]))
    return out


def same_paper(k, kk, a, b):
    """retitled between programme and proceedings: similar title and the same authors"""
    if not a or not b or difflib.SequenceMatcher(None, k, kk).ratio() < 0.55:
        return False
    return len(a & b) >= max(1, (min(len(a), len(b)) + 1) // 2)


def main():
    for src in sorted((DATA / "programme").glob("fpl*.json")):
        prog = json.loads(src.read_text(encoding="utf-8"))
        path = PROGRAMS / f"fpl{prog['year']}.txt"
        lines = path.read_text(encoding="utf-8").splitlines()
        if any(l.startswith("@session ") for l in lines):
            raise SystemExit(f"{path.name} has sessions already: run tools/import_dblp.py first")
        head = [l for l in lines if l.startswith("#")]
        body = [l for l in lines if l.strip() and not l.startswith("#")]
        keys = [title_key(l.split("|")[0].lstrip("@").split(" ", 1)[-1] if l.startswith("@") else l.split("|")[0])
                for l in body]
        used, out, added, moved = set(), [], 0, 0
        for s in prog["sessions"]:
            out.append(f"@session {s['title'].replace('|', '/')} | {'; '.join(s['chairs'])}")
            for it in s["items"]:
                k = title_key(it["title"])
                hit = next((i for i, kk in enumerate(keys) if i not in used and close(k, kk)), None)
                if hit is None and it["kind"] in ("paper", "poster"):
                    sa = surnames(it["authors"])
                    hit = next((i for i, kk in enumerate(keys) if i not in used
                                and same_paper(k, kk, sa, surnames(body[i].split("|", 1)[-1].split(";")))), None)
                if hit is not None:
                    used.add(hit)
                    line = body[hit]
                    if it["kind"] not in ("paper", "poster", "talk") and not line.startswith("@"):
                        line = KIND[it["kind"]] + line   # a keynote that the proceedings print as a paper
                    out.append(line)
                    moved += 1
                    continue
                title = it["title"].replace("|", "/").strip()
                if any(close(k, kk) for kk in keys):   # the same work shown a second time (e.g. PhD forum + demo)
                    title += " (demo)" if "demo" in s["title"].lower() else " (second presentation)"
                if title[:1] in "@#":
                    title = "​" + title
                out.append(f"{KIND[it['kind']]}{title} | {'; '.join(it['authors'])}")
                added += 1
        rest = [body[i] for i in range(len(body)) if i not in used]
        note = [f"# programme: {prog['source']} (read {prog['read']})",
                f"#   sessions, chairs, keynotes, panels, posters, PhD forum and demos added by tools/add_programme.py;"
                f" {moved} papers of the proceedings placed in their sessions, {added} items only in the programme,"
                f" {len(rest)} papers of the proceedings not named in the programme (kept at the top)"]
        if prog.get("note"):
            note.append(f"#   {prog['note']}")
        head = [h for h in head if not h.startswith(("# GAP: no sessions", "# Short papers, posters"))]
        path.write_text("\n".join(head + note + rest + out) + "\n", encoding="utf-8")
        print(f"{path.name}: {moved} placed in sessions, {added} added from the programme, {len(rest)} not in the programme")


if __name__ == "__main__":
    main()
