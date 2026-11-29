import json
import math
import subprocess
import time
from pathlib import Path

import cv2
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720
FPS = 24
BASE = Path("work/ai-glasses-end-of-exams")
CLIPS_DIR = BASE / "clips"
CLIPS_DIR.mkdir(exist_ok=True)

FONT_SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
FONT_SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.otf"

font_main = ImageFont.truetype(FONT_SANS, 38)
font_quote = ImageFont.truetype(FONT_SERIF, 36)
font_title = ImageFont.truetype(FONT_SANS, 54)
font_label = ImageFont.truetype(FONT_SANS, 20)

BG_COLOR = np.array([11, 13, 16], dtype=np.uint8)
BLUE = (246, 130, 59)
RED = (68, 68, 239)
WHITE = (250, 248, 248)
MUTED = (139, 116, 100)

def ease_out(p):
    p = max(0.0, min(1.0, p))
    return 1.0 - (1.0 - p) ** 3

def load_scene(name):
    img = cv2.imread(str(BASE / "assets" / name))
    return cv2.resize(img, (int(W * 1.10), int(H * 1.10)), interpolation=cv2.INTER_AREA)

SCENES = {
    "exam_desk": load_scene("scene_exam_desk.png"),
    "glasses": load_scene("scene_glasses.png"),
    "security_gate": load_scene("scene_security_gate.png"),
    "classroom": load_scene("scene_classroom.png"),
    "rain_street": load_scene("scene_rain_street.png"),
}

def render_ken_burns(scene_img, p, dark=0.50):
    sh, sw = scene_img.shape[:2]
    z = 1.0 + 0.06 * p
    cw, ch = min(sw, max(W, int(sw / z))), min(sh, max(H, int(sh / z)))
    x0, y0 = (sw - cw) // 2, (sh - ch) // 2
    frame = cv2.resize(scene_img[y0:y0+ch, x0:x0+cw], (W, H), interpolation=cv2.INTER_LINEAR)
    if dark < 1.0:
        cv2.convertScaleAbs(frame, alpha=dark, beta=0, dst=frame)
    return frame

def draw_diagram(frame, cid, p):
    e = ease_out(min(1.0, p * 1.6))
    cx = W // 2
    if cid == "c02":
        cols, rows, cw, ch = 20, 8, 28, 18
        sx, sy = cx - (cols * cw) // 2, H - 210
        lit = int(159 * e)
        idx = 0
        for r in range(rows):
            for c in range(cols):
                x, y = sx + c * cw, sy + r * ch
                if idx == 159:
                    cv2.rectangle(frame, (x+2, y+2), (x+cw-4, y+ch-4), RED, 2, cv2.LINE_AA)
                elif idx < lit:
                    cv2.rectangle(frame, (x+2, y+2), (x+cw-4, y+ch-4), (200, 195, 190), -1)
                else:
                    cv2.rectangle(frame, (x+2, y+2), (x+cw-4, y+ch-4), (45, 50, 58), 1)
                idx += 1
    elif cid == "c03":
        base_y = H - 100
        cv2.line(frame, (240, base_y), (1040, base_y), MUTED, 1, cv2.LINE_AA)
        pts = [(x, int(base_y - 130 * math.exp(-0.5 * ((x - 420) / 85.0) ** 2) * e)) for x in range(260, 740, 10)]
        if len(pts) > 1:
            cv2.polylines(frame, [np.array(pts)], False, BLUE, 2, cv2.LINE_AA)
        cv2.rectangle(frame, (980, base_y - int(180 * e)), (1010, base_y), RED, -1)
    elif cid == "c05":
        cv2.circle(frame, (790, 395), int(24 * e) + 4, BLUE, 2, cv2.LINE_AA)
    elif cid == "c09":
        sx, sy = cx - 420, H - 220
        cnt = int(361 * e)
        for idx in range(361):
            r, c = divmod(idx, 29)
            cv2.circle(frame, (sx + c * 30, sy + r * 14), 3, BLUE if idx < cnt else (40, 45, 55), -1)
    elif cid in ("c10", "c11"):
        for i in range(3):
            ox, oy = 320 + i * 320, H - 130
            cv2.rectangle(frame, (ox - 65, oy - 24), (ox - 10, oy + 20), WHITE, 2, cv2.LINE_AA)
            cv2.rectangle(frame, (ox + 10, oy - 24), (ox + 65, oy + 20), WHITE, 2, cv2.LINE_AA)
            cv2.line(frame, (ox - 10, oy - 5), (ox + 10, oy - 5), WHITE, 2, cv2.LINE_AA)
            if p > 0.25:
                cv2.rectangle(frame, (ox + 52, oy - 26), (ox + 72, oy - 6), BLUE, 2, cv2.LINE_AA)
    elif cid in ("c13", "c14"):
        y = H - 120
        cv2.rectangle(frame, (cx - 120, y - 40), (cx + 120, y + 40), BLUE, 2, cv2.LINE_AA)
        px = int(300 + 680 * e)
        cv2.line(frame, (300, y + 70), (px, y + 70), RED, 3, cv2.LINE_AA)
        cv2.circle(frame, (px, y + 70), 7, RED, -1, cv2.LINE_AA)
    elif cid == "c15":
        cv2.ellipse(frame, (cx, H - 130), (36, 52), 0, 0, int(360 * e), RED, 3, cv2.LINE_AA)
    elif cid in ("c17", "c19"):
        rng = np.random.default_rng(42)
        pts = rng.integers([240, H - 220], [1040, H - 70], size=(45, 2))
        for i in range(int(len(pts) * e)):
            cv2.circle(frame, tuple(pts[i]), 4, BLUE, -1)
    elif cid == "c18":
        for i, h in enumerate([110, 75, 95]):
            x = 440 + i * 180
            cv2.rectangle(frame, (x, H - 80 - int(h * e)), (x + 48, H - 80), BLUE, -1)
    elif cid == "c20":
        cv2.ellipse(frame, (cx, H - 135), (65, 65), -90, 0, 360, (45, 50, 60), 14, cv2.LINE_AA)
        cv2.ellipse(frame, (cx, H - 135), (65, 65), -90, 0, int(160 * e), BLUE, 14, cv2.LINE_AA)
    elif cid in ("c21", "c22", "c50", "c51"):
        cv2.rectangle(frame, (300, H - 190), (980, H - 65), (30, 36, 44), -1)
        cv2.rectangle(frame, (300, H - 190), (980, H - 65), MUTED, 1, cv2.LINE_AA)
        cv2.line(frame, (340, H - 140), (940, H - 140), (70, 80, 95), 2)
        cv2.line(frame, (340, H - 105), (int(340 + 520 * e), H - 105), BLUE, 3, cv2.LINE_AA)
    elif cid == "c23":
        cv2.ellipse(frame, (cx, H - 130), (90, 45), 0, 0, int(360 * e), BLUE, 2, cv2.LINE_AA)
    elif cid in ("c26", "c27", "c28", "c29", "c30", "c31", "c32", "c33"):
        y0, y1 = H - 200, H - 70
        cv2.rectangle(frame, (cx - 140, y0), (cx + 140, y1), WHITE if cid < "c31" else MUTED, 2, cv2.LINE_AA)
        if cid in ("c31", "c32", "c33"):
            lx = int((cx - 240) + 480 * e)
            cv2.line(frame, (cx - 240, (y0 + y1) // 2), (lx, (y0 + y1) // 2), RED, 3, cv2.LINE_AA)
    elif cid in ("c36", "c37", "c38", "c39", "c40", "c41", "c42", "c43", "c44"):
        y = H - 120
        cv2.line(frame, (240, y), (int(240 + 800 * e), y), WHITE, 2, cv2.LINE_AA)
        for mx in (340, 560, 780, 960):
            if mx < 240 + 800 * e:
                cv2.circle(frame, (mx, y), 6, BLUE if cid < "c40" else RED, -1)
    elif cid in ("c47", "c49", "c52", "c53", "c54", "c55", "c56", "c57", "c58"):
        y, bw = H - 125, int(380 * e)
        cv2.rectangle(frame, (cx - bw, y - 28), (cx + bw, y + 28), (50, 60, 80), -1)
        cv2.line(frame, (cx, y - 45), (cx, y + 45), RED, 3, cv2.LINE_AA)

def make_text_overlay(card):
    overlays = []
    kind = card["kind"]
    lines = card["lines"]
    em = card.get("em", "")
    label = card.get("label", "") or card.get("attribution", "")
    is_quote = (kind == "인용")
    is_title = (kind in ("제목", "이름"))
    is_credit = (kind == "표기")

    fnt = font_title if is_title else (font_quote if is_quote else (font_label if is_credit else font_main))
    line_h = 70 if is_title else (36 if is_credit else 54)

    for step in range(len(lines) + 1):
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        if label:
            bbox = draw.textbbox((0, 0), label, font=font_label)
            draw.text((W - (bbox[2] - bbox[0]) - 48, 36), label, font=font_label, fill=(160, 174, 192, 210))
        visible = lines[:step]
        if visible:
            start_y = (H - len(lines) * line_h) // 2 - 20
            for idx, line in enumerate(visible):
                bbox = draw.textbbox((0, 0), line, font=fnt)
                x = (W - (bbox[2] - bbox[0])) // 2
                y = start_y + idx * line_h
                if em and em in line:
                    pre, rest = line.split(em, 1)
                    cx = x
                    for seg, col, bold in [(pre, (226, 232, 240, 240), False), (em, (255, 255, 255, 255), True), (rest, (226, 232, 240, 240), False)]:
                        if seg:
                            draw.text((cx, y), seg, font=fnt, fill=col)
                            if bold:
                                draw.text((cx + 1, y), seg, font=fnt, fill=col)
                            cx += (draw.textbbox((0, 0), seg, font=fnt)[2] - draw.textbbox((0, 0), seg, font=fnt)[0])
                else:
                    draw.text((x, y), line, font=fnt, fill=(255, 255, 255, 255) if is_title else (238, 242, 246, 245))
        arr = np.array(img)
        # Pre-extract non-zero mask bbox for ultra-fast blending
        ys, xs = np.where(arr[:, :, 3] > 0)
        if len(ys) > 0:
            y0, y1 = int(ys.min()), int(ys.max()) + 1
            x0, x1 = int(xs.min()), int(xs.max()) + 1
            sub = arr[y0:y1, x0:x1]
            a = sub[:, :, 3:4].astype(np.float32) / 255.0
            fg = sub[:, :, 2::-1].astype(np.float32)
            overlays.append((x0, y0, x1, y1, fg, a))
        else:
            overlays.append(None)
    return overlays

def blend_fast(frame, ov, alpha_scale):
    if ov is None or alpha_scale <= 0.01:
        return
    x0, y0, x1, y1, fg, a = ov
    roi = frame[y0:y1, x0:x1].astype(np.float32)
    aa = a * alpha_scale
    frame[y0:y1, x0:x1] = (roi * (1.0 - aa) + fg * aa).astype(np.uint8)

def main():
    t0 = time.time()
    script = json.loads((BASE / "대본.json").read_text(encoding="utf-8"))
    cards = script["cards"]
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()

    scene_map = {
        "c01": "exam_desk", "c04": "glasses", "c05": "glasses", "c06": "glasses",
        "c16": "classroom", "c24": "security_gate", "c35": "exam_desk",
        "c45": "classroom", "c46": "classroom", "c48": "rain_street",
        "c59": "exam_desk", "c60": "exam_desk", "c61": "exam_desk",
    }

    beats = {}
    for c in cards:
        beats.setdefault(c["beat"], []).append(c)

    clip_files = []
    for bid in sorted(beats.keys()):
        clip_path = CLIPS_DIR / f"{bid}.mp4"
        clip_files.append(clip_path)
        cmd = [
            ffmpeg, "-y",
            "-f", "rawvideo", "-vcodec", "rawvideo", "-s", f"{W}x{H}",
            "-pix_fmt", "bgr24", "-r", str(FPS), "-i", "-",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
            str(clip_path)
        ]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
        for card in beats[bid]:
            cid, dur = card["id"], card["d"]
            n_frames = dur * FPS
            overlays = make_text_overlay(card)
            sc_key = scene_map.get(cid)
            vtype = card["visual"]["type"]

            for fi in range(n_frames):
                sec = fi / FPS
                p = fi / max(1, n_frames - 1)
                if sc_key:
                    frame = render_ken_burns(SCENES[sc_key], p, dark=0.50 if card["lines"] else 0.78)
                else:
                    frame = np.full((H, W, 3), BG_COLOR, dtype=np.uint8)
                    if vtype in ("도해", "기록", "일러스트"):
                        draw_diagram(frame, cid, p)

                if card["lines"]:
                    if len(card["lines"]) == 1:
                        ov = overlays[1]
                        alpha = min(1.0, sec / 0.4) * min(1.0, (dur - sec) / 0.35)
                    else:
                        if sec < 1.1:
                            ov = overlays[1]
                            alpha = min(1.0, sec / 0.4)
                        else:
                            ov = overlays[2]
                            alpha = min(1.0, (dur - sec) / 0.35)
                    blend_fast(frame, ov, max(0.0, min(1.0, alpha)))
                proc.stdin.write(frame.tobytes())
        proc.stdin.close()
        rc = proc.wait()
        print(f"Beat {bid} rendered in {time.time()-t0:.1f}s (rc={rc})", flush=True)

    concat_txt = CLIPS_DIR / "concat.txt"
    concat_txt.write_text("\n".join(f"file '{p.name}'" for p in clip_files), encoding="utf-8")
    out_mp4 = BASE / "AI안경과_시험의_종말_완성본.mp4"
    mux_cmd = [
        ffmpeg, "-y",
        "-f", "concat", "-safe", "0", "-i", str(concat_txt),
        "-i", str(BASE / "audio" / "master_600s.m4a"),
        "-c:v", "copy", "-c:a", "copy", "-shortest",
        str(out_mp4)
    ]
    res = subprocess.run(mux_cmd, capture_output=True, text=True)
    print(f"Mux rc={res.returncode}, total time={time.time()-t0:.1f}s")
    if res.returncode == 0:
        print("Output:", out_mp4, f"{out_mp4.stat().st_size / (1024*1024):.1f} MB")
    else:
        print(res.stderr[-800:])

if __name__ == "__main__":
    main()
