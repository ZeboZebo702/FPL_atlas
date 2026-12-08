# FPL Authors Atlas

**Open the atlas: https://zebozebo702.github.io/FPL_atlas/**

A map of the people of **FPL (the International Conference on Field-Programmable Logic and Applications)**,
the oldest conference on FPGAs and reconfigurable computing, held every year since 1991,
almost always in Europe.

- Every circle is a person who wrote a paper at FPL.
- A line joins two people who wrote a paper together. A thicker line means more joint papers.
- People linked by a chain of co-authors (a co-author of a co-author, and so on) form a *group*.
  The colours show the largest groups.

Click a circle to see the person's FPL papers and co-authors.
Type a name or a word of a title in the search box.

## What is inside

The atlas has the papers of 34 FPL conferences: FPL 1992 (2nd, Vienna) and every FPL from
FPL 1994 (4th, Prague) to FPL 2026 (36th, Ghent).
FPL 1991 and FPL 1993 (1st and 3rd, both in Oxford) are named in the list of conferences, but their papers
are not in the atlas yet: they were printed as books ("FPGAs", 1991, and "More FPGAs", 1994) and are
in no open database.
The exact numbers of the current build are in [`data/stats.json`](data/stats.json).

## Where the data come from

- **Papers and authors**: from **dblp**, the computer science bibliography (https://dblp.org/db/conf/fpl/):
  every paper of the proceedings with its authors, read from the dblp XML dump (https://dblp.org/xml/).
  dblp files the papers of FPL 1992 under https://dblp.org/db/conf/fpga/fpga1992.html.
  `tools/import_dblp.py` turns it into one text file per year in [`data/programs/`](data/programs/).
  Keynotes and tutorials are marked as such and counted apart from the papers.
- **Programmes** (FPL 1996-2009 and 2011-2026): sessions with their chairs, keynotes, invited and
  industry talks, panels, poster sessions, PhD forum and demo night, from the programme pages of each
  conference (read on the conference sites or on their copies at https://web.archive.org/).
  The programme of each year, with its source, is in [`data/programme/`](data/programme/);
  `tools/add_programme.py` puts the papers of the proceedings into their sessions and adds what only
  the programme has. A paper shown in a poster session, the PhD forum or the demo night counts as a poster.
  A name in a programme is joined to a dblp person when one FPL author of the years around it has
  the same name, or one FPL author has the same first name and surname, or (except for common surnames)
  exactly one dblp person has the same full name. Other names are shown as printed.
- **Completeness check**: every year was compared once with Crossref (https://www.crossref.org/,
  the DOI records of the Springer and IEEE proceedings) and OpenAlex (https://openalex.org/).
  For 1992-2025 dblp lists every paper of the proceedings (the only differences are front matter:
  covers, prefaces, committees).
- **FPL 2026** is not in dblp yet: its papers come from the Crossref records of its proceedings.
  A person is joined to a dblp person when exactly one FPL author of 2020-2025 has the same name,
  or exactly one dblp person has the same full name, or the person's ORCID is on their dblp records.
  The others (28 names) are shown by name only. When dblp lists FPL 2026, the file is made again from dblp.
- **Dates and places** of the conferences: the dblp records of the proceedings for 1992-2025, and the
  Crossref record of the proceedings for 2026. They are in [`data/workshops.yaml`](data/workshops.yaml).

## How a person is found

dblp gives every author an id of their own and keeps people with the same name apart
("Gang Li 0001", "Gang Li 0015"). The atlas follows dblp exactly: one dblp person is one circle,
and the circle links to the person's dblp page. If dblp is wrong (one person split in two, or two
people joined), the fix is a line in [`data/people.yaml`](data/people.yaml). Even better, tell dblp,
so that every user of dblp gets the fix.

## Not in yet

- FPL 1991 and FPL 1993 (printed books only).
- Sessions of FPL 1992-1995 and FPL 2010 (no programme found); the oral sessions of FPL 2005 (only its posters and PhD forum are known); session chairs of FPL 1996-2000, 2002 and 2003 (not named in the programmes found).
- Affiliations.

## One of several conference atlases

This atlas is built with the same tools and the same data format as the other conference atlases
(for example the [IWLS Authors Atlas](https://github.com/ZeboZebo702/IWLS_ATLAS)). Every build also writes
[`docs/exchange.json`](docs/exchange.json) in the shared format described in
[`CONFERENCE-ATLAS.md`](CONFERENCE-ATLAS.md), so that a combined atlas can follow one person
across conferences.

## Files

| File | What it is |
|---|---|
| `data/atlas.yaml` | settings of this atlas: name, links, texts of the page |
| `data/programs/fpl<year>.txt` | the papers of one conference ([format](data/programs/README.md)) |
| `data/workshops.yaml` | number, year, dates and place of every FPL |
| `data/people.yaml` | fixes to dblp, and the dblp id of every person |
| `data/authors.csv` | one line per person: name, papers, co-authors, group |
| `data/papers.csv` | one line per paper |
| `data/layout.json` | positions of the circles (kept between builds) |
| `docs/index.html`, `docs/atlas.js` | the web page (served by GitHub Pages) |
| `docs/exchange.json` | all data in the shared format of the conference atlases |
| `tools/` | the scripts below |

## Building it again

```
pip install -r requirements.txt
python3 tools/import_dblp.py dblp-fpl.tsv extra-fpl.tsv 1992 1994 1995 ... 2026   # the papers
python3 tools/check_atlas.py           # are the data files correct?
python3 tools/build_atlas.py           # build docs/atlas.js, docs/exchange.json, data/*.csv, data/stats.json
python3 tools/build_atlas.py --layout  # the same, with new positions for everyone
```

The page uses [vis-network](https://visjs.github.io/vis-network/) for the drawing.

## Visit counter

The page counts visits with [GoatCounter](https://www.goatcounter.com/). It sets no cookies and
stores no personal data: only the page, the site a visitor came from, the country, the browser
and the screen size.
