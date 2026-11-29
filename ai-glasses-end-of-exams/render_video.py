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
FONT_SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
FONT_SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.otf"

font_main = ImageFont.truetype(FONT_SANS, 38)
font_quote = ImageFont.truetype(FONT_SERIF, 36)
font_title = ImageFont.truetype(FONT_SANS, 54)
font_label = ImageFont.truetype(FONT_SANS, 20)
font_small = ImageFont.truetype(FONT_SANS, 18)

BG_COLOR = np.array([11, 13, 16], dtype=np.uint8)
BLUE = (246, 130, 59)   # BGR for #3B82F6
RED = (68, 68, 239)     # BGR for #EF4444
WHITE = (250, 248, 248) # BGR for #F8FAFC
MUTED = (139, 116, 100) # BGR for #64748B

def ease_out(p):
    p = max(0.0, min(1.0, p))
    return 1.0 - (1.0 - p) ** 3

def load_scene(name):
    img = cv2.imread(str(BASE / "assets" / name))
    return cv2.resize(img, (int(W * 1.12), int(H * 1.12)), interpolation=cv2.INTER_AREA)

SCENES = {
    "exam_desk": load_scene("scene_exam_desk.png"),
    "glasses": load_scene("scene_glasses.png"),
    "security_gate": load_scene("scene_security_gate.png"),
    "classroom": load_scene("scene_classroom.png"),
    "rain_street": load_scene("scene_rain_street.png"),
}

def render_ken_burns(scene_img, p, zoom_start=1.0, zoom_end=1.08, dark=0.52):
    sh, sw = scene_img.shape[:2]
    z = zoom_start + (zoom_end - zoom_start) * p
    cw, ch = int(W / z * 1.12), int(H / z * 1.12)
    cw = min(sw, max(W, cw))
    ch = min(sh, max(H, ch))
    x0 = (sw - cw) // 2
    y0 = (sh - ch) // 2
    crop = scene_img[y0:y0+ch, x0:x0+cw]
    frame = cv2.resize(crop, (W, H), interpolation=cv2.INTER_LINEAR)
    if dark < 1.0:
        frame = (frame.astype(np.float32) * dark).astype(np.uint8)
    return frame

def draw_diagram(frame, cid, p):
    e = ease_out(min(1.0, p * 1.6))
    cx, cy = W // 2, H // 2
    if cid == "c02":  # 160 grid, 159 lit, 1 blank
        cols, rows = 20, 8
        cw, ch = 28, 18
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
    elif cid == "c03":  # distribution 30.18 vs 100
        base_y = H - 100
        cv2.line(frame, (240, base_y), (1040, base_y), MUTED, 1, cv2.LINE_AA)
        pts = []
        for x in range(260, 740, 8):
            nx = (x - 420) / 85.0
            y = int(base_y - 130 * math.exp(-0.5 * nx * nx) * e)
            pts.append((x, y))
        if len(pts) > 1:
            cv2.polylines(frame, [np.array(pts)], False, BLUE, 2, cv2.LINE_AA)
        bh = int(180 * e)
        cv2.rectangle(frame, (980, base_y - bh), (1010, base_y), RED, -1)
    elif cid == "c05":  # lens ring highlight
        cv2.circle(frame, (790, 395), int(24 * e) + 4, BLUE, 2, cv2.LINE_AA)
    elif cid == "c09":  # 361 dots grid
        cols, rows = 29, 13
        sx, sy = cx - 420, H - 220
        cnt = int(361 * e)
        idx = 0
        for r in range(rows):
            for c in range(cols):
                if idx >= 361:
                    break
                col = BLUE if idx < cnt else (40, 45, 55)
                cv2.circle(frame, (sx + c * 30, sy + r * 14), 3, col, -1, cv2.LINE_AA)
                idx += 1
    elif cid in ("c10", "c11"):  # 3 glasses frames with blue markers
        for i in range(3):
            ox = 320 + i * 320
            oy = H - 130
            cv2.rectangle(frame, (ox - 65, oy - 24), (ox - 10, oy + 20), WHITE, 2, cv2.LINE_AA)
            cv2.rectangle(frame, (ox + 10, oy - 24), (ox + 65, oy + 20), WHITE, 2, cv2.LINE_AA)
            cv2.line(frame, (ox - 10, oy - 5), (ox + 10, oy - 5), WHITE, 2, cv2.LINE_AA)
            if p > 0.25:
                cv2.rectangle(frame, (ox + 52, oy - 26), (ox + 72, oy - 6), BLUE, 2, cv2.LINE_AA)
    elif cid in ("c13", "c14"):  # red dot / 3-step path bypassing blue shield
        y = H - 120
        cv2.rectangle(frame, (cx - 120, y - 40), (cx + 120, y + 40), BLUE, 2, cv2.LINE_AA)
        px = int(300 + 680 * e)
        cv2.line(frame, (300, y + 70), (px, y + 70), RED, 3, cv2.LINE_AA)
        cv2.circle(frame, (px, y + 70), 7, RED, -1, cv2.LINE_AA)
    elif cid == "c15":  # big 0
        cv2.ellipse(frame, (cx, H - 130), (36, 52), 0, 0, int(360 * e), RED, 3, cv2.LINE_AA)
    elif cid in ("c17", "c19"):  # spreading nodes
        np.random.seed(42)
        pts = np.random.randint([240, H - 220], [1040, H - 70], size=(45, 2))
        n = int(len(pts) * e)
        for i in range(n):
            cv2.circle(frame, tuple(pts[i]), 4, BLUE, -1, cv2.LINE_AA)
    elif cid == "c18":  # 3 bars
        heights = [110, 75, 95]
        for i, h in enumerate(heights):
            x = 440 + i * 180
            bh = int(h * e)
            cv2.rectangle(frame, (x, H - 80 - bh), (x + 48, H - 80), BLUE, -1)
    elif cid == "c20":  # 44.3% donut
        cv2.ellipse(frame, (cx, H - 135), (65, 65), -90, 0, 360, (45, 50, 60), 14, cv2.LINE_AA)
        cv2.ellipse(frame, (cx, H - 135), (65, 65), -90, 0, int(160 * e), BLUE, 14, cv2.LINE_AA)
    elif cid in ("c21", "c22", "c50", "c51"):  # document card / underline
        cv2.rectangle(frame, (300, H - 190), (980, H - 65), (30, 36, 44), -1)
        cv2.rectangle(frame, (300, H - 190), (980, H - 65), MUTED, 1, cv2.LINE_AA)
        cv2.line(frame, (340, H - 140), (940, H - 140), (70, 80, 95), 2)
        cv2.line(frame, (340, H - 105), (int(340 + 520 * e), H - 105), BLUE, 3, cv2.LINE_AA)
    elif cid == "c23":  # endless cycle
        cv2.ellipse(frame, (cx, H - 130), (90, 45), 0, 0, int(360 * e), BLUE, 2, cv2.LINE_AA)
    elif cid in ("c26", "c27", "c28", "c29", "c30", "c31", "c32", "c33"):  # closed room & red penetration
        y0, y1 = H - 200, H - 70
        cv2.rectangle(frame, (cx - 140, y0), (cx + 140, y1), WHITE if cid < "c31" else MUTED, 2, cv2.LINE_AA)
        if cid in ("c31", "c32", "c33"):
            lx = int((cx - 240) + 480 * e)
            cv2.line(frame, (cx - 240, (y0 + y1) // 2), (lx, (y0 + y1) // 2), RED, 3, cv2.LINE_AA)
    elif cid in ("c36", "c37", "c38", "c39", "c40", "c41", "c42", "c43", "c44"):  # timeline & comparison
        y = H - 120
        cv2.line(frame, (240, y), (int(240 + 800 * e), y), WHITE, 2, cv2.LINE_AA)
        for mx in (340, 560, 780, 960):
            if mx < 240 + 800 * e:
                cv2.circle(frame, (mx, y), 6, BLUE if cid < "c40" else RED, -1, cv2.LINE_AA)
    elif cid in ("c47", "c49", "c52", "c53", "c54", "c55", "c56", "c57", "c58"):  # 20pt error band / balance / single line
        y = H - 125
        bw = int(380 * e)
        cv2.rectangle(frame, (cx - bw, y - 28), (cx + bw, y + 28), (50, 60, 80), -1)
        cv2.line(frame, (cx, y - 45), (cx, y + 45), RED, 3, cv2.LINE_AA)

def make_text_overlay(card):
    """Pre-render 3 states of text RGBA overlay: 0 lines, 1 line, 2 lines."""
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

        # Corner label
        if label:
            bbox = draw.textbbox((0, 0), label, font=font_label)
            tw = bbox[2] - bbox[0]
            draw.text((W - tw - 48, 36), label, font=font_label, fill=(160, 174, 192, 210))

        visible = lines[:step]
        if visible:
            total_h = len(lines) * line_h
            start_y = (H - total_h) // 2 - 20
            for idx, line in enumerate(visible):
                bbox = draw.textbbox((0, 0), line, font=fnt)
                tw = bbox[2] - bbox[0]
                x = (W - tw) // 2
                y = start_y + idx * line_h
                if em and em in line:
                    pre, rest = line.split(em, 1)
                    cx = x
                    for seg, col, bold in [(pre, (226, 232, 240, 240), False), (em, (255, 255, 255, 255), True), (rest, (226, 232, 240, 240), False)]:
                        if seg:
                            draw.text((cx, y), seg, font=fnt, fill=col)
                            if bold:
                                draw.text((cx + 1, y), seg, font=fnt, fill=col)
                            sb = draw.textbbox((0, 0), seg, font=fnt)
                            cx += (sb[2] - sb[0])
                else:
                    col = (255, 255, 255, 255) if is_title else (238, 242, 246, 245)
                    draw.text((x, y), line, font=fnt, fill=col)
        overlays.append(np.array(img))
    return overlays

def blend_rgba(bg_bgr, rgba, alpha_scale=1.0):
    a = (rgba[:, :, 3:4].astype(np.float32) / 255.0) * alpha_scale
    fg_bgr = rgba[:, :, 2::-1].astype(np.float32)
    out = bg_bgr.astype(np.float32) * (1.0 - a) + fg_bgr * a
    return out.astype(np.uint8)

def main():
    t0 = time.time()
    script = json.loads((BASE / "대본.json").read_text(encoding="utf-8"))
    cards = script["cards"]

    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    out_mp4 = BASE / "AI안경과_시험의_종말_완성본.mp4"
    cmd = [
        ffmpeg, "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo", "-s", f"{W}x{H}",
        "-pix_fmt", "bgr24", "-r", str(FPS), "-i", "-",
        "-i", str(BASE / "audio" / "master_600s.m4a"),
        "-c:v", "libx264", "-preset", "fast", "-crf", "21", "-pix_fmt", "yuv420p",
        "-c:a", "copy", "-shortest",
        str(out_mp4)
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)

    scene_map = {
        "c01": "exam_desk", "c04": "glasses", "c05": "glasses", "c06": "glasses",
        "c16": "classroom", "c24": "security_gate", "c35": "exam_desk",
        "c45": "classroom", "c46": "classroom", "c48": "rain_street",
        "c59": "exam_desk", "c60": "exam_desk", "c61": "exam_desk",
    }

    for card in cards:
        cid = card["id"]
        dur = card["d"]
        n_frames = dur * FPS
        overlays = make_text_overlay(card)
        sc_key = scene_map.get(cid)
        vtype = card["visual"]["type"]

        for fi in range(n_frames):
            sec = fi / FPS
            p = fi / max(1, n_frames - 1)

            if sc_key:
                frame = render_ken_burns(SCENES[sc_key], p, 1.0, 1.06, dark=0.50 if card["lines"] else 0.78)
            else:
                frame = np.full((H, W, 3), BG_COLOR, dtype=np.uint8)
                if vtype in ("도해", "기록", "일러스트"):
                    draw_diagram(frame, cid, p)

            # Determine text reveal step (staggered line-by-line)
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
                frame = blend_rgba(frame, ov, max(0.0, min(1.0, alpha)))

            proc.stdin.write(frame.tobytes())

    proc.stdin.close()
    err = proc.stderr.read().decode("utf-8", errors="ignore")
    rc = proc.wait()
    print(f"Render finished in {time.time()-t0:.1f}s, exit={rc}")
    if rc != 0:
        print("FFMPEG STDERR:", err[-1000:])
    else:
        print("Output:", out_mp4, f"{out_mp4.stat().st_size / (1024*1024):.1f} MB")

if __name__ == "__main__":
    main()
