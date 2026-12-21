"""Local label audit. Run from any checkout with original supplements in Downloads.
No extraction or program execution from archives. Pass another Downloads path as argv[1].
"""
import collections, gzip, hashlib, io, json, re, subprocess, sys, unicodedata, zipfile
from pathlib import Path
import pymupdf

here = Path(__file__).resolve().parent
downloads = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / "Downloads"
def git(*args):
    return subprocess.check_output(["git", *args], cwd=here)
def digest(data):
    return hashlib.sha256(data).hexdigest()
def norm(s):
    return unicodedata.normalize("NFKC", s).replace("\xad", "")
# Match stand-alone labels, including T_{0}, T-00, Thm. zero and math/subscript glyphs.
pat = re.compile(r"(?<![^\W_])(?:t(?:h(?:eorem|m|eor))?\.?|theorem|thm)[\s#_{}:.\-–—‐~]*(?:0+(?![^\W_])|zero\b)|(?<![^\W_])(?:zeroth|zero)[\s_\-]+theorem\b", re.I)
summary = collections.Counter()
hits = []
turns = collections.Counter()
pdfs = {}
def examine(s, key, loc=""):
    # Digit followed by a word character is not a zero identifier (e.g. T01).
    if '0' not in s and 'zero' not in s.lower() and s.isascii():
        return
    text = norm(s) if not s.isascii() else s
    if '0' not in text and 'zero' not in text.lower():
        return
    for m in pat.finditer(text):
        if "/PC-TAU-anonymous/llm1/raw/" in key and m.group(0)=="t0" and text[m.start()-1:m.start()]=="|":
            turns[key]+=1
            continue
        context = " ".join(text[max(0,m.start()-32):m.end()+45].split())
        hits.append((key,loc or ("line "+str(1+text.count("\n",0,m.start()))),m.group(0),context))
def scan(data,key):
    examine(key, key, "name")
    if data.startswith(b"%PDF"):
        sha = digest(data)
        with pymupdf.open(stream=data,filetype="pdf") as pdf:
            pdfs[key] = [sha, len(pdf)]
            for page in pdf:
                examine(page.get_text(),key,"page "+str(page.number+1))
                summary["pdf_pages"] += 1
        return
    if data.startswith(b"\x1f\x8b"):
        summary["gzip"] += 1
        data = gzip.decompress(data)
    if data.startswith(b"PK\x03\x04") and key.lower().endswith(".zip"):
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            for item in z.infolist():
                if item.is_dir():
                    continue
                summary["zip_file_members"] += 1
                scan(z.read(item),key+"!"+item.filename)
        return
    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        examine(data.decode("utf-16"), key)
        summary["utf16"] += 1
        return
    if b"\0" in data:
        summary["binary_skipped"+Path(key).suffix] += 1
        return
    # Skip files without a possible initial letter.
    if data.isascii() and not re.search(br'[tT]|[zZ][eE][rR][oO]',data):
        return
    examine(data.decode("utf-8","replace"),key)

def main():
    refs = git("for-each-ref","--format=%(objectname) %(refname)").decode().splitlines()
    names = {row[:40]:row[41:] for row in git("rev-list","--all","--reflog","--objects").decode().splitlines()}
    summary["refs"] = len(refs)
    summary["reachable_and_reflog_objects"] = len(names)
    summary["reachable_commits"] = int(git("rev-list","--count","--all"))
    examine("\n".join(refs),"refs")
    examine(git("log","--all","--reflog","--name-only","--format=%H").decode(),"historical paths")
    # All objects in this local store, also including dangling objects.
    proc = subprocess.Popen(["git","cat-file","--batch-all-objects","--batch"],cwd=here,stdout=subprocess.PIPE)
    while header := proc.stdout.readline():
        oid,kind,length = header.decode().split()
        data = proc.stdout.read(int(length))
        assert proc.stdout.read(1)==b"\n"
        summary[kind] += 1
        if kind in ("blob","commit","tag"):
            scan(data,oid+" "+names.get(oid,""))
    assert proc.wait()==0
    originals = {}
    for p in sorted(downloads.iterdir()):
        if p.is_file() and p.name.lower().startswith(("24823_perceptive_closure","pc-x","pcx_cost_check","universal_resource_federation_pcx")):
            data = p.read_bytes()
            originals[p.name] = digest(data)
            scan(data,p.name)
    assert originals["24823_Perceptive_Closure_Ident.pdf"]=="f27b6f6e593129592577a0863f46853540b4377ec9393a4f28d48026dd2ebcd4"
    assert originals["PC-X_Final_Theorem_Package.pdf"]=="3110e8020cc1b86cdf7ba389602fb0ce0b941be84dfdef05d3eeb5580dec06bc"
    assert originals["24823_Perceptive_Closure_Ident_Supplementary Material.zip"]=="0cd72cbea44c4ab54bbc1240f7de44cce81c3c8f4937c457f38c07a3c77ed62f"
    assert digest(git("show","0b181f24e637a0905a6f993cd1bfc48ba6de45da:PAPER/PC-X-FULL-PAPER.pdf"))=="e5d66ff327525237290516354e75b1d59beebb551158a26e60815f63bb43f248"
    print(json.dumps(dict(engine=pymupdf.__version__, refs_hash=digest("\n".join(refs).encode()), counts=summary, downloaded=originals, pdfs=pdfs, turn_ids=turns, n_other_hits=len(hits), hits=hits), ensure_ascii=False,indent=2))
if __name__=="__main__":
    main()
