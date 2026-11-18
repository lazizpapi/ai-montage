import time, numpy as np, render as r
fr, _ = r.grab(10.0)
out = np.zeros_like(fr)
for t in (0.45, 0.75, 10.3, 12.95, 16.9, 20.4, 21.1, 22.8, 24.0, 30.65, 40.6, 44.4, 45.1, 46.5):
    t0 = time.time(); r.render_frame(fr, t, out); print(f"{t:6.2f}  {time.time() - t0:5.2f} s")
