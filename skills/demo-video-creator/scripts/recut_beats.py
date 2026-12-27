"""Re-time a clip so each of its own cuts lands on the beat grid.
usage: python3 recut_beats.py in.mp4 out.mp4 cuts.json [fps=60]
cuts.json: [[start_s, end_s, target_s], ...] — pieces play in list order, so you can also reorder them.
Find the source cuts first:  ffmpeg -i in.mp4 -vf "select='gt(scene,0.2)',showinfo" -f null - 2>&1 | grep pts_time
target_s should be a whole number of output frames (150 BPM: half beat = 0.2s)."""
import json, subprocess, sys
if len(sys.argv) < 4: sys.exit(__doc__)
src, dst, spec = sys.argv[1:4]; fps = int(sys.argv[4]) if len(sys.argv) > 4 else 60
S = json.load(open(spec)); k = len(S)
if not k: sys.exit("cuts.json is empty")
PAD = .012  # stay off the neighbouring shot's frame
fc = f"[0:v]split={k}" + "".join(f"[i{j}]" for j in range(k)) + ";"
for j, (a, b, d) in enumerate(S):
    n = round(d * fps)
    if b - a <= 3 * PAD or n < 1: sys.exit(f"piece {j} is too short: {S[j]}")
    if abs(n / fps - d) > 1e-3: print(f"note: piece {j} target {d}s is not a whole frame at {fps}fps, using {n/fps:.4f}s")
    a += PAD; b -= PAD
    fc += (f"[i{j}]trim={a}:{b},setpts=(PTS-STARTPTS)*{d/(b-a):.5f},fps={fps},tpad=stop_mode=clone:stop_duration={d+1},"
           f"trim=end_frame={n},setpts=PTS-STARTPTS[o{j}];")
fc += "".join(f"[o{j}]" for j in range(k)) + f"concat=n={k}:v=1,format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709[v]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", fc, "-map", "[v]", "-an", "-c:v", "libx264",
                "-crf", "10", "-preset", "slow", "-g", "6", dst], check=True)
print("wrote", dst, f"{sum(round(x[2]*fps) for x in S)/fps:.3f}s")
