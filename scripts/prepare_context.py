"""Build a selective skill context without silent truncation; character budget, not token count."""
import argparse
import json
import re
import sys
import unittest
from pathlib import Path
from select_context import select, MODULES

ROOT=Path(__file__).resolve().parents[1]
REG="research/sources.md"
KEY=re.compile(r"\b[CSPDR]\d{1,3}\b")
RANGE=re.compile(r"\b([CSPDR])(\d{1,3})\s*[–—-]\s*\1(\d{1,3})\b")

def source_rows():
    rows={}
    for line in (ROOT/REG).read_text(encoding="utf-8").splitlines():
        m=re.match(r"^\| ([CSPDR]\d+) \|",line)
        if m:
            if m[1] in rows: raise ValueError(f"duplicate source ID {m[1]}")
            rows[m[1]]=line
    return rows

def refs(content, known):
    ids=set(KEY.findall(content))
    for m in RANGE.finditer(content):
        start,end=int(m[2]),int(m[3])
        if start<=end and end-start<=200:
            width=len(m[2])
            ids.update(f"{m[1]}{i:0{width}d}" for i in range(start,end+1))
    return ids & set(known)

def assemble(topics, full_sources=False):
    paths=select(topics)
    docs=[(p,(ROOT/p).read_text(encoding="utf-8")) for p in paths if p!=REG]
    rows=source_rows()
    # Inspect content except SKILL's menu (references unrelated to selected task).
    relevant=set().union(*(refs(content,rows) for p,content in docs if p!="SKILL.md"))
    if full_sources or "research" in topics:
        docs.append((REG,(ROOT/REG).read_text(encoding="utf-8")))
    elif relevant:
        subset=["# Relevante Quellen (Auszug aus research/sources.md)",
                "ID-gebundene Registerzeilen; kein Volltext der externen Quellen. Suchauszüge sind begrenzt, Entwicklerabsicht ist keine Messung. Versionshinweise und Fundstellen bleiben verbindlich.",
                "| ID | Quelle | Evidenz/Fundstelle |","|---|---|---|"]
        subset.extend(row for key,row in rows.items() if key in relevant)
        docs.append((REG+" [selected]", "\n".join(subset)+"\n"))
    elif REG in paths:
        docs.append((REG+" [selected]", "Keine expliziten Quellen-IDs im geladenen Themenmodul; für Tatsachenbehauptungen das Register separat konsultieren.\n"))
    text="<!-- GameBlamer Skill: selected context, complete modules, not a project snapshot -->\n"
    text+=f"<!-- Topics: {', '.join(topics)} -->\n"
    for p,s in docs:
        text+=f"\n---\n<!-- FILE: {p} -->\n"+s.rstrip()+"\n"
    return text, {"topics":topics,"chars":len(text),"utf8_bytes":len(text.encode("utf-8")),
                  "source_ids":sorted(relevant),"files":[{"path":p,"chars":len(s)} for p,s in docs]}

def pack(topics, max_chars, full_sources=False):
    if type(max_chars) is not int or max_chars<=0: raise ValueError("positive character budget required")
    text,manifest=assemble(topics,full_sources)
    if len(text)>max_chars:
        raise ValueError(f"Context {len(text)} chars exceeds budget {max_chars}; nothing truncated. Use --plan and --part, or choose one smaller topic (slice-movement, slice-combat, slice-stage, slice-art), inspect --describe, or explicitly increase budget after checking model tokenizer.")
    return text,manifest

def pages(topics, limit=32000, full_sources=False):
    """Repeat the skill on every page, keep topic files intact, split only source sections."""
    if type(limit) is not int or limit<=0:
        raise ValueError("positive character budget required")
    text,manifest=assemble(topics,full_sources)
    if len(text)<=limit:
        return [text]
    sections=re.split(r"(?=\n---\n<!-- FILE: )",text)
    if len(sections)<2 or "<!-- FILE: SKILL.md -->" not in sections[1]:
        raise ValueError("missing skill block")
    header=sections[0].replace("complete modules","paged context")+sections[1]
    chunks=[]
    for block in sections[2:]:
        if block.startswith("\n---\n<!-- FILE: research/sources.md -->"):
            chunks.extend(re.split(r"(?=^## )",block,flags=re.M))
        else:
            chunks.append(block)
    out=[]
    page=""
    for block in chunks:
        if len(header)+len(block)+100>limit:
            raise ValueError("individual module or source section exceeds budget, inspect --describe")
        if len(header)+len(page)+len(block)+100>limit:
            out.append(page)
            page="\n---\n<!-- FILE: research/sources.md -->\n" if block.startswith("## ") else ""
        page+=block
    if not page:
        raise ValueError("skill exceeds budget")
    out.append(page)
    return [header+f"\n<!-- Part {i} of {len(out)}. Source sections may continue. -->\n"+block
            for i,block in enumerate(out,1)]


class Tests(unittest.TestCase):
    def test_every_selector_pages(self):
        for topic in MODULES:
            parts=pages([topic])
            self.assertTrue(all(len(item)<=32000 and "<!-- FILE: SKILL.md -->" in item for item in parts),topic)
    def test_all_prototype_files(self):
        parts=pages(["prototype"])
        for path in select(["prototype"])[1:]:
            self.assertEqual(sum((ROOT/path).read_text(encoding="utf-8").rstrip() in p for p in parts),1,path)
    def test_register_complete(self):
        joined="".join(pages(["research"]))
        for row in source_rows().values():
            self.assertEqual(joined.count(row),1)
    def test_same_small(self):
        self.assertEqual(pages(["cl01"]),[assemble(["cl01"])[0]])
    def test_reject_tiny(self):
        self.assertRaises(ValueError,pages,["prototype"],20)
    def test_full_register(self):
        joined="".join(pages(["cl02"],full_sources=True))
        self.assertIn("| P124 |",joined)

    def test_exact_key(self):
        known={"P05","P50","P06","R2","D01"}
        self.assertEqual(refs("P05 text P500 and P06",known),{"P05","P06"})
    def test_expanded_range(self):
        self.assertEqual(refs("P05–P07",{"P05","P06","P07","P08"}),{"P05","P06","P07"})
    def test_unknown_range(self):
        self.assertEqual(refs("P04–P06",{"P04","P06"}),{"P04","P06"})
    def test_title_only(self):
        t,m=assemble(["cl02"])
        paths=[v["path"] for v in m["files"]]
        self.assertIn("research/classic/CL02-mega-man-2.md",paths)
        self.assertNotIn("research/classic/CL03-mega-man-3.md",paths)
        self.assertIn("P05",m["source_ids"])
        self.assertNotIn("| P99 |",t)
    def test_engine_sources(self):
        t,m=assemble(["performance-budget"])
        self.assertIn("| P95 |",t)
        self.assertIn("| P99 |",t)
    def test_research_full(self):
        _,m=assemble(["research"])
        self.assertIn(REG,[v["path"] for v in m["files"]])
    def test_explicit_full(self):
        t,m=assemble(["movement"],True)
        self.assertIn("| P99 |",t)
    def test_refuse_tiny(self):
        self.assertRaises(ValueError,pack,["movement"],10)
    def test_budget_boundary(self):
        t,_=assemble(["movement"])
        self.assertEqual(pack(["movement"],len(t))[0],t)
        self.assertRaises(ValueError,pack,["movement"],len(t)-1)
    def test_no_silent_cut(self):
        t,m=pack(["slice-art"],32000)
        q=(ROOT/"engine/ue59-art-pipeline.md").read_text().rstrip()
        self.assertIn(q,t)
        self.assertEqual(m["chars"],len(t))
    def test_dedup(self):
        _,m=assemble(["boss","combat"])
        self.assertEqual([v["path"] for v in m["files"]].count("rules/combat-boss.md"),1)
    def test_stable(self):
        self.assertEqual(assemble(["ue-verify"]),assemble(["ue-verify"]))
    def test_small_topics(self):
        for topic in ["slice-movement","slice-combat","slice-stage","slice-art","autonomous-production"]:
            pack([topic],32000)
    def test_portfolio_budget_and_refs(self):
        _, m = pack(["stage-portfolio"], 32000)
        self.assertEqual(set(m["source_ids"]), {"D01","D09","D18","D19","D20","D23","D26","D29","D30"})
    def test_invalid_budget(self):
        self.assertRaises(ValueError,pack,["movement"],0)
    def test_unsupported_topic(self):
        self.assertRaises(ValueError,pack,["not-a-topic"],32000)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("topics",nargs="*",choices=sorted(MODULES))
    parser.add_argument("--max-chars",type=int,default=32000)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--describe",action="store_true")
    mode.add_argument("--plan",action="store_true")
    mode.add_argument("--part",type=int)
    parser.add_argument("--full-sources",action="store_true")
    parser.add_argument("--self-test",action="store_true")
    args=parser.parse_args()
    if args.self_test:
        return 0 if unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Tests)).wasSuccessful() else 1
    if not args.topics: parser.error("select topic(s)")
    try:
        if args.describe: _,m=assemble(args.topics,args.full_sources); print(json.dumps(m,indent=2)); return 0
        if args.plan or args.part is not None:
            chunks=pages(args.topics,args.max_chars,args.full_sources)
            if args.plan:
                print(json.dumps({"topics":args.topics,"parts":[{"part":i,"chars":len(chunk),
                    "files":re.findall(r"<!-- FILE: (.*?) -->",chunk),
                    "source_sections":re.findall(r"^## (.*?[(]2026-.*?[)])$",chunk,re.M)}
                    for i,chunk in enumerate(chunks,1)]},indent=2))
                return 0
            if not 1<=args.part<=len(chunks):
                raise ValueError(f"part must be between 1 and {len(chunks)}")
            t=chunks[args.part-1]
        else:
            t,_=pack(args.topics,args.max_chars,args.full_sources)
    except ValueError as exc:
        print(f"Context not emitted: {exc}",file=sys.stderr); return 2
    print(t,end="")
    return 0
if __name__=="__main__": raise SystemExit(main())
