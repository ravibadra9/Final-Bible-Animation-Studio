"""PAID (1 credit per character), ordered once: the job number is kept in voice_options/jobs.json.  usage: test_voice.py <name> <voice id>"""
import sys, json, subprocess; from pathlib import Path
H = Path(__file__).parent; sys.path.insert(0, str(H.parents[1] / "app"))
from elevenchime import ElevenChime
import requests
name, vid = sys.argv[1:3]; D = H / "voice_options"; J = D / "jobs.json"; jobs = json.loads(J.read_text()) if J.exists() else {}
T = ("Silent night. Holy night. That's how we sing it. But it was not silent for everyone. In a small town called Bethlehem, a baby is asleep in a feeding trough. "
     "And something is standing over him. So why was he so afraid of a child? He will bruise your head.")
print("characters", len(T)); ec = ElevenChime()
if name not in jobs: jobs[name] = ec.submit_tts(T, vid); J.write_text(json.dumps(jobs))
r = ec.wait(jobs[name], max_wait=100); u = r["output_uri"]; u = u if u.startswith("http") else "https://elevenchimetts.com" + u
b = requests.get(u, timeout=60); b.raise_for_status(); raw = D / f"{name}_raw.bin"; raw.write_bytes(b.content)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "44100", "-b:a", "192k", str(D / f"TEST_{name}.mp3")], check=True); raw.unlink()
print("cost", r["credit_cost"], "file ok")
