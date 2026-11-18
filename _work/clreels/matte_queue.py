"""Run the RVM matte for the pre-cut reels r3..r8 one after another (CPU-bound: never two at once).
Waits for reel9's matte to finish first. Writes _work/reel<r+7>/matte/NNNN.png + head.json, exactly like
reel8's `prep.py matte` (it imports that file and points it at each source)."""
import importlib.util, json, os, sys, time
SP = os.path.dirname(os.path.abspath(__file__))
W8 = os.path.join(SP, "..", "reel8")
def wait_reel9():
    log = os.path.join(SP, "..", "reel9", "matte.log")
    while not (os.path.exists(log) and "matte:" in open(log, encoding="utf-8", errors="ignore").read()):
        time.sleep(30)
for r in [int(a) for a in sys.argv[1:]] or [3, 4, 5, 6, 7, 8]:
    wait_reel9()
    out = os.path.abspath(os.path.join(SP, "..", f"reel{r + 7}"))
    if os.path.exists(os.path.join(out, "head.json")):
        print(f"r{r}: reel{r + 7} already has head.json, skipped", flush=True); continue
    os.makedirs(out, exist_ok=True)
    spec = importlib.util.spec_from_file_location(f"prep{r}", os.path.join(W8, "prep.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    info = json.load(open(f"{m.ROOT}/sources/REELS/clusag/r{r}_cuts.json", encoding="utf-8"))
    m.SP = out
    m.SRC = f"{m.ROOT}/sources/REELS/clusag/r{r}.mp4"
    m.NFRAMES = info["frames"]
    m.SP_MODEL = None
    import onnxruntime as ort
    orig = ort.InferenceSession
    ort.InferenceSession = lambda path, **kw: orig(os.path.join(W8, "models", os.path.basename(path)), **kw)
    print(f"r{r} -> reel{r + 7}: {info['frames']} frames, start {time.strftime('%H:%M')}", flush=True)
    m.matte()
    ort.InferenceSession = orig
    print(f"r{r} -> reel{r + 7}: done {time.strftime('%H:%M')}", flush=True)
print("all mattes done", flush=True)
