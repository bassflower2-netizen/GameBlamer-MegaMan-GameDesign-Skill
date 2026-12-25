"""Run the offline demo in an installed Chrome, using a disposable copy."""
from pathlib import Path
import tempfile
import shutil
import subprocess
import sys

TEST = """
<script>
const tests = () => {
 const assert=(ok)=>{if(!ok)throw Error('check failed')};
 const options=document.querySelectorAll('#options button');
 assert(options.length===13);
 assert(document.querySelectorAll('#options .good').length===5);
 for(const b of options){
   b.click();
   assert(b.getAttribute('aria-pressed')==='true');
   for(const action of document.querySelectorAll('nav button'))action.click();
   assert(Number(clock.value)===Number(clock.max));
   assert(document.documentElement.scrollWidth<=innerWidth);
 }
 options[5].click();
 assert(get('result').textContent.includes('Kontakt'));
 assert(Number(clock.value)===rows[5].contact_ms);
 clock.value=0;
 clock.dispatchEvent(new Event('input'));
 assert(get('time').textContent==='0 ms');
 assert(ctx.getImageData(0,0,canvas.width,canvas.height).data.some(v=>v>0));
 document.body.setAttribute('data-test','passed');
};
tests();
</script>
"""
if __name__=="__main__":
    chrome=shutil.which("google-chrome") or shutil.which("chromium")
    if not chrome:
        sys.exit("Install Chrome to run the separate page test.")
    source=Path(__file__).resolve().parents[1]/"examples/Pruefbruecke.html"
    with tempfile.TemporaryDirectory() as tmp:
        page=Path(tmp)/"demo.html"
        page.write_text(source.read_text(encoding="utf-8").replace("</html>",TEST+"</html>"),encoding="utf-8")
        for width in (390,1280):
            p=subprocess.run([chrome,"--headless","--disable-gpu","--disable-background-networking",
                "--user-data-dir="+str(Path(tmp)/str(width)),f"--window-size={width},920",
                "--dump-dom",page.as_uri()],capture_output=True,timeout=45)
            if p.returncode or b'data-test="passed"' not in p.stdout:
                sys.exit("Browser test failed at "+str(width)+" "+p.stderr.decode(errors="replace")[-800:])
            print("PASS Chrome viewport request",width)
