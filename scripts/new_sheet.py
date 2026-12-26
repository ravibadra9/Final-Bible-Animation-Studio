"""One picture with all new pictures of a film (cut out, on green). usage (in the film folder): python ../../scripts/new_sheet.py   -> build/new_sheet.jpg"""
import cv2, sys, numpy as np; sys.path.insert(0, "."); from newp import P
W = []
for k in P:
    ch = k[:3] != "bg-"; o = cv2.imread(f"build/public/art/{k}.{'png' if ch else 'jpg'}", -1); c = np.full((300, 290, 3), (170, 190, 120), np.uint8)
    if o is None: print("missing", k); continue
    s = min(270 / o.shape[0], 285 / o.shape[1]); o = cv2.resize(o, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); h, w = o.shape[:2]; y, x = 275 - h, (290 - w) // 2
    if ch: al = o[..., 3:] / 255.; c[y:y+h, x:x+w] = (c[y:y+h, x:x+w] * (1 - al) + o[..., :3] * al).astype(np.uint8)
    else: c[y:y+h, x:x+w] = o
    cv2.putText(c, k[3:-3], (4, 294), 0, .5, (0, 0, 0), 1, cv2.LINE_AA); W.append(c)
while len(W) % 8: W.append(np.zeros((300, 290, 3), np.uint8))
cv2.imwrite("build/new_sheet.jpg", np.vstack([np.hstack(W[i:i+8]) for i in range(0, len(W), 8)]), [1, 88])
