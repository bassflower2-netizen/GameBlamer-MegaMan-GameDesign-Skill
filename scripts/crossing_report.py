"""Generate a local inspection page from a synthetic crossing model."""
import argparse
import json
from pathlib import Path
from check_crossing import analyze, SAMPLE

ROOT=Path(__file__).resolve().parents[1]
DEMO=ROOT/"examples/Pruefbruecke.html"


def render(d):
    result=analyze(d)
    f=d["ferry"]
    payload=dict(rows=result["rows"],visible=result["cue"]["visible_since_ms"],
                 earliest=result["earliest_input_ms"],jump=d["jump_from_launch"],
                 hazard=d["threat"]["points"],size=d["threat"]["half_cm"],
                 body=d["player_half_cm"],margin=d["collision_margin_cm"],
                 deck=f["platform_x_cm"],width=f["half_width_cm"],top=d["deck_top_cm"],
                 period=f["period_ms"],phase=d["phase_at_start_ms"])
    data=json.dumps(payload,allow_nan=False,separators=(",",":")).replace("<","\\u003c")
    return (ROOT/"scripts/crossing.template.html").read_text(encoding="utf-8").replace("/*DATA*/",data)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--model",type=Path,default=SAMPLE)
    p.add_argument("--out",type=Path)
    p.add_argument("--check-demo",action="store_true")
    args=p.parse_args()
    html=render(json.loads(args.model.read_text(encoding="utf-8")))
    if args.check_demo:
        if DEMO.read_text(encoding="utf-8")!=html:
            raise SystemExit("Demo differs from the model or template")
        print("PASS crossing demo matches analyzer")
    elif args.out:
        with args.out.open("x",encoding="utf-8") as file:
            file.write(html)
    else:
        p.error("choose --out NEW.html or --check-demo")
