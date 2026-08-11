import cv2
import argparse
from pathlib import Path

# ========= 这里改成你自己的默认路径/输出目录 =========
DEFAULT_VIDEO = r"C:\Users\ZQY\Desktop\34538262126-1-192.mp4"
DEFAULT_OUTDIR = r"C:\Users\ZQY\Desktop\frames"
DEFAULT_STEP_SEC = 60          # 每隔多少秒抽一帧
DEFAULT_START_SEC = 0          # 从第几秒开始
DEFAULT_MAX_FRAMES = None      # 最多抽多少张；None 表示不限制
DEFAULT_PREFIX = "t"
# ====================================================

def extract_frames(video_path: str,
                   out_dir: str,
                   every_sec: int = 60,
                   prefix: str = "t",
                   start_sec: int = 0,
                   max_frames: int | None = None):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        raise RuntimeError(f"Cannot open video: {video_path}")

    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps <= 0:
        fps = None

    total_frames = cap.get(cv2.CAP_PROP_FRAME_COUNT)
    duration_sec = None
    if fps and total_frames and total_frames > 0:
        duration_sec = total_frames / fps

    step_ms = int(every_sec * 1000)
    if step_ms <= 0:
        step_ms = 1

    t_ms = int(start_sec * 1000)

    ts_path = out_dir / "timestamps.txt"
    with open(ts_path, "w", encoding="utf-8") as ts_f:
        idx = 0
        while True:
            cap.set(cv2.CAP_PROP_POS_MSEC, t_ms)
            ret, frame = cap.read()
            if not ret:
                break

            t = t_ms / 1000.0
            hh = int(t // 3600)
            mm = int((t % 3600) // 60)
            ss = int(t % 60)

            name = f"{prefix}_{hh:02d}{mm:02d}{ss:02d}.jpg"
            out_path = out_dir / name

            ok = cv2.imwrite(str(out_path), frame)
            if not ok:
                raise RuntimeError(f"Failed to write image: {out_path}")

            ts_f.write(f"{name}\t{t:.3f}s\n")

            idx += 1
            if max_frames is not None and idx >= max_frames:
                break

            t_ms += step_ms

            if duration_sec is not None and (t_ms / 1000.0) > (duration_sec + 1):
                break

    cap.release()
    print(f"Done. Extracted {idx} frames to: {out_dir}")
    print(f"Timestamps: {ts_path}")

def main():
    parser = argparse.ArgumentParser(description="Extract one frame every N seconds from a video.")
    parser.add_argument("--video", default=DEFAULT_VIDEO, help="Path to input video file")
    parser.add_argument("--out", default=DEFAULT_OUTDIR, help="Output directory")
    parser.add_argument("--step", type=int, default=DEFAULT_STEP_SEC, help="Seconds between frames")
    parser.add_argument("--start", type=int, default=DEFAULT_START_SEC, help="Start time in seconds")
    parser.add_argument("--max", type=int, default=DEFAULT_MAX_FRAMES, help="Max number of frames (None = no limit)")
    parser.add_argument("--prefix", default=DEFAULT_PREFIX, help="Filename prefix")
    args = parser.parse_args()

    extract_frames(args.video, args.out, every_sec=args.step, prefix=args.prefix,
                   start_sec=args.start, max_frames=args.max)

if __name__ == "__main__":
    main()
