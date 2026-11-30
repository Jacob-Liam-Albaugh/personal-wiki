import re, sys
from pathlib import Path

R = Path(__file__).resolve().parent.parent
W = R / "wiki"
ORDER = ["classes", "ml", "lab"]
LAB_AUTHORS = ["Ilias Bilionis", "Motahareh Mirfarah", "Alexander Alberts", "Alana Lund",
               "Maxwell Bolt", "Anubhav Dey", "Abhishek Singh", "Atharva Hans"]
LAB_SURNAMES = ["Bilionis", "Mirfarah", "Alberts", "Lund", "Bolt", "Singh", "Hans"]
COURSE_AREAS = {"em", "dsp", "digital", "me697", "me539"}
BILIONIS_COURSES = {"me697", "me539"}
ML_AREAS = {"ml", "bayesian", "gp", "ift", "operators", "physics-informed", "symmetry", "dsl",
            "stochastic", "habitats"} | BILIONIS_COURSES
FM = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def field(fm, key):
    m = re.search(rf"^{key}:\s*(.*)$", fm, re.M)
    return m.group(1).strip() if m else ""


def info(path):
    text = path.read_text()
    m = FM.match(text)
    if not m:
        return None
    fm = m.group(1)
    areas = {field(fm, "area")} | {a.strip() for a in field(fm, "areas").strip("[]").split(",") if a.strip()}
    links = {l.split("|")[0].split("#")[0].strip() for l in re.findall(r"\[\[([^\]]+)\]\]", text[m.end():])}
    return dict(type=field(fm, "type"), areas=areas, src=field(fm, "source-ref"),
                authors=field(fm, "authors"), example="examples" in path.parts, links=links)


def lab_paper(p):
    return p["type"] == "paper" and (any(n in p["authors"] for n in LAB_AUTHORS)
                                     or any(re.search(rf"\b{s}\b", p["src"]) for s in LAB_SURNAMES))


def memberships(pages):
    out = {n: set() for n in pages}
    for n, p in pages.items():
        if p["areas"] & COURSE_AREAS or re.search(r"\bECE ?\d|\bME ?(697|539)\b", p["src"]):
            out[n].add("classes")
        if lab_paper(p) or p["example"] or p["areas"] & BILIONIS_COURSES:
            out[n] |= {"lab", "ml"}
        if p["areas"] & ML_AREAS:
            out[n].add("ml")
    core = [n for n in pages if "ml" in out[n]]
    for n in core:
        for l in pages[n]["links"] & pages.keys():
            out[l].add("ml")
    return {n: [w for w in ORDER if w in s] for n, s in out.items()}


def pages():
    found = {}
    for path in sorted(W.rglob("*.md")):
        if {"authors", "meta", ".obsidian"} & set(path.relative_to(W).parts):
            continue
        p = info(path)
        if p:
            found[path.stem] = dict(p, path=path)
    return found


def write(path, wikis):
    text = path.read_text()
    fm = FM.match(text).group(1)
    lines = [l for l in fm.split("\n") if not l.startswith("wikis:")]
    if wikis:
        after = next(i for key in ("areas:", "area:", "type:", "") for i, l in enumerate(lines) if l.startswith(key))
        lines.insert(after + 1, f"wikis: [{', '.join(wikis)}]")
    new = "---\n" + "\n".join(lines) + "\n---\n" + text[FM.match(text).end():]
    if new != text:
        path.write_text(new)
        return True
    return False


def main(args):
    ps = pages()
    mem = memberships(ps)
    for w in ORDER:
        print(f"{w:8} {sum(w in v for v in mem.values())}")
    print(f"personal only {sum(not v for v in mem.values())} of {len(mem)}")
    if "--show" in args:
        w = args[args.index("--show") + 1]
        for n in sorted(k for k, v in mem.items() if w in v):
            print(f"  {n}")
    if "--write" in args:
        changed = sum(write(ps[n]["path"], v) for n, v in mem.items())
        print(f"{changed} pages updated")


if __name__ == "__main__":
    main(sys.argv[1:])
