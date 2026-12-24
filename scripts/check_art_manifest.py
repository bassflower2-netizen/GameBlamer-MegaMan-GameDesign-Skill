"""Read-only art declaration validation; optional project file checks, no UE proof."""
import argparse
import copy
import json
from pathlib import Path, PurePosixPath
import unittest
import tempfile

ROOT=Path(__file__).resolve().parents[1]
STATES=["REFERENCE","PROXY","RIGGED","IMPORTED","IN_GAME","REVIEWED"]
KINDS={"reference","static_mesh","skeletal_mesh","sprite","material","ui"}
PERMISSIONS={"self_created","user_approved","licensed","public_domain"}

def need(ok,msg):
    if not ok: raise ValueError(msg)

def pathcheck(value, name, suffixes=None):
    need(isinstance(value,str) and bool(value.strip()) and "\\" not in value and ":" not in value, name)
    p=PurePosixPath(value)
    need(not p.is_absolute() and ".." not in p.parts and str(p)==value and value!=".",name)
    if suffixes: need(p.suffix.lower() in suffixes,name+" suffix")
    return p

def filecheck(root, path):
    full=(root/str(path)).resolve()
    need(full.is_relative_to(root),f"path escape: {path}")
    need(full.is_file() and full.stat().st_size>0, f"missing or empty: {path}")
    with full.open("rb") as f:
        need(not f.read(70).startswith(b"version https://git-lfs.github.com/spec/v1"),f"LFS pointer not materialized: {path}")

def validate(data, root=None, release=False):
    need(isinstance(data,dict) and type(data.get("schema")) is int and data["schema"]==1,"schema")
    assets=data["assets"]
    need(isinstance(assets,list) and bool(assets),"assets")
    root=Path(root).resolve() if root is not None else None
    ids=set(); target_paths=set(); required=0; reviewed=0
    for a in assets:
        need(isinstance(a,dict),"asset must be object")
        id=a["id"]; kind=a["kind"]; status=a["status"]; req=a["required_for_release"]
        need(isinstance(id,str) and id.strip() and id not in ids, "asset ID"); ids.add(id)
        need(kind in KINDS and status in STATES and type(req) is bool,id+" state")
        need(a["permission"] in PERMISSIONS,id+" permission undeclared")
        if kind=="reference":
            need(status=="REFERENCE" and not req,id+" reference is not gameplay asset")
        if status=="RIGGED": need(kind=="skeletal_mesh",id+" rig must be skeletal")
        if req: required+=1
        src=pathcheck(a["source"],id+" source")
        if root: filecheck(root,src)
        target=a["ue_asset"]; map_path=a["map"]; evidence=a["review_evidence"]
        need(isinstance(evidence,list),id+" evidence")
        if STATES.index(status)>=STATES.index("IMPORTED"):
            p=pathcheck(target,id+" UE asset",{".uasset"})
            need(p.parts[0]=="Content",id+" UE path")
            need(str(p).casefold() not in target_paths,id+" duplicate target")
            target_paths.add(str(p).casefold())
            if root: filecheck(root,p)
        else:
            need(target is None,id+" unimported target claim")
        if STATES.index(status)>=STATES.index("IN_GAME"):
            p=pathcheck(map_path,id+" map",{".umap"})
            need(p.parts[0]=="Content",id+" map path")
            if root: filecheck(root,p)
        else:
            need(map_path is None,id+" world claim before import")
        if status=="REVIEWED":
            need(bool(evidence) and all(isinstance(v,str) for v in evidence),id+" missing evidence")
            need(len(evidence)==len(set(evidence)),id+" duplicate evidence")
            for v in evidence:
                p=pathcheck(v,id+" evidence",{".png",".jpg",".webp",".mp4",".json",".md"})
                if root: filecheck(root,p)
            reviewed+=1
        else:
            need(not evidence,id+" review claim before review")
        if release and req: need(status=="REVIEWED",id+" release asset not reviewed")
    if release: need(required>0,"release manifest has no required assets")
    return {"assets":len(assets),"required":required,"reviewed":reviewed,
            "file_presence_checked":root is not None,"declaration_only":True}

class Tests(unittest.TestCase):
    def setUp(self):
        self.d=json.loads((ROOT/"examples/neutral-art-manifest.json").read_text())
        self.a=self.d["assets"][1]
    def promote(self):
        self.a.update(status="REVIEWED",ue_asset="Content/Art/SM_Neutral.uasset",
                      map="Content/Maps/L_Neutral.umap",review_evidence=["Evidence/neutral.png"])
    def rejects(self, key, value):
        self.a[key]=value
        self.assertRaises((ValueError,TypeError,KeyError),validate,self.d)
    def test_fixture(self): self.assertEqual(validate(self.d)["assets"],2)
    def test_release_proxy(self): self.assertRaises(ValueError,validate,self.d,None,True)
    def test_reviewed(self): self.promote(); self.assertEqual(validate(self.d,None,True)["reviewed"],1)
    def test_unknown_provenance(self): self.rejects("permission","unknown")
    def test_abs_path(self): self.rejects("source","/private/person.png")
    def test_traversal(self): self.rejects("source","../person.png")
    def test_windows_drive(self): self.rejects("source","C:/person.png")
    def test_duplicate_id(self): self.rejects("id",self.d["assets"][0]["id"])
    def test_bool_flag(self): self.rejects("required_for_release",1)
    def test_concept_cannot_release(self):
        self.d["assets"][0]["required_for_release"]=True
        self.assertRaises(ValueError,validate,self.d)
    def test_wrong_kind_rigged(self): self.rejects("status","RIGGED")
    def test_import_needs_asset(self): self.rejects("status","IMPORTED")
    def test_premature_map(self): self.rejects("map","Content/Maps/Stage.umap")
    def test_review_needs_evidence(self): self.promote(); self.rejects("review_evidence",[])
    def test_wrong_target_suffix(self): self.promote(); self.rejects("ue_asset","Content/Art/picture.png")
    def test_duplicate_target(self):
        self.promote(); b=copy.deepcopy(self.a); b["id"]="second"; self.d["assets"].append(b)
        self.assertRaises(ValueError,validate,self.d)
    def test_missing_source(self):
        with tempfile.TemporaryDirectory() as t: self.assertRaises(ValueError,validate,self.d,t)
    def test_lfs_pointer(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/self.d["assets"][0]["source"]; p.parent.mkdir(parents=True)
            p.write_text("version https://git-lfs.github.com/spec/v1\noid sha256:0000\n")
            with self.assertRaisesRegex(ValueError,"LFS pointer"): validate(self.d,t)
    def test_presence_not_engine_proof(self):
        self.promote()
        with tempfile.TemporaryDirectory() as t:
            for a in self.d["assets"]:
                for s in [a["source"],a["ue_asset"],a["map"],*a["review_evidence"]]:
                    if s:
                        p=Path(t)/s; p.parent.mkdir(parents=True,exist_ok=True)
                        p.write_text("synthetic bytes, not a real asset")
            self.assertTrue(validate(self.d,t,True)["declaration_only"])

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test",action="store_true")
    parser.add_argument("--manifest",type=Path); parser.add_argument("--root",type=Path)
    parser.add_argument("--release",action="store_true")
    args=parser.parse_args()
    if args.self_test:
        return 0 if unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Tests)).wasSuccessful() else 1
    if not args.manifest: parser.error("use --self-test or --manifest")
    try: result=validate(json.loads(args.manifest.read_text(encoding="utf-8")),args.root,args.release)
    except (ValueError,TypeError,KeyError,OSError) as exc: print("FAIL:",exc); return 1
    print(json.dumps(result,indent=2)); print("PASS declaration only; no authenticity, import, rendering or playtest verified")
    return 0
if __name__=="__main__": raise SystemExit(main())
