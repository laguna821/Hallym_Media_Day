"""AI 안경과 시험의 종말 — 1080p(1920x1080) 렌더러.

render_video_fast.py(1280x720)의 모든 좌표·폰트·여백을 S=1.5로 정확히 비례 확대한 버전.
단일 프로세스 300초 타임아웃을 피하기 위해 구획(beat) 단위로 나누어 렌더한다.

사용법:
    python3 render_video_1080p.py b1        # 구획 b1 렌더 -> clips_1080p/b1.mp4
    python3 render_video_1080p.py all       # 7개 구획 전체 (beat 프로세스를 순차 실행)
    python3 render_video_1080p.py --mux     # concat + 오디오 병합 -> AI안경과_시험의_종말_1080p.mp4
"""
import json
import math
import subprocess
import sys
import time
from pathlib import Path

import cv2
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# --- 기준(720p) 좌표계를 1080p로 비례 확대 ---
W, H = 1920, 1080
S = W / 1280.0  # 1.5
FPS = 24
BASE = Path("work/ai-glasses-end-of-exams")
CLIPS_DIR = BASE / "clips_1080p"
CLIPS_DIR.mkdir(exist_ok=True)

FONT_SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
FONT_SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.otf"


def fs(px):
    """720p 기준 폰트 크기 -> 1080p 픽셀."""
    return int(round(px * S))


font_main = ImageFont.truetype(FONT_SANS, fs(38))
font_quote = ImageFont.truetype(FONT_SERIF, fs(36))
font_title = ImageFont.truetype(FONT_SANS, fs(54))
font_label = ImageFont.truetype(FONT_SANS, fs(20))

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
    if img is None:
        raise FileNotFoundError(name)
    return cv2.resize(img, (int(W * 1.10), int(H * 1.10)), interpolation=cv2.INTER_CUBIC)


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
    frame = cv2.resize(scene_img[y0:y0 + ch, x0:x0 + cw], (W, H), interpolation=cv2.INTER_AREA)
    if dark < 1.0:
        cv2.convertScaleAbs(frame, alpha=dark, beta=0, dst=frame)
    return frame


def draw_diagram(frame, cid, p):
    """720p 기준 좌표로 작성된 도해를 S배 확대해 그린다."""
    e = ease_out(min(1.0, p * 1.6))
    cx = W // 2

    def P(pt):
        return (int(round(pt[0] * S)), int(round(pt[1] * S)))

    def L(p1, p2, c, t):
        cv2.line(frame, P(p1), P(p2), c, max(1, int(round(t * S))), cv2.LINE_AA)

    def R(p1, p2, c, t):
        cv2.rectangle(frame, P(p1), P(p2), c, -1 if t < 0 else max(1, int(round(t * S))), cv2.LINE_AA)

    def C(center, r, c, t):
        cv2.circle(frame, P(center), max(1, int(round(r * S))), c,
                   -1 if t < 0 else max(1, int(round(t * S))), cv2.LINE_AA)

    def E(center, axes, ang, a0, a1, c, t):
        cv2.ellipse(frame, P(center), (int(round(axes[0] * S)), int(round(axes[1] * S))),
                    ang, a0, a1, c, max(1, int(round(t * S))), cv2.LINE_AA)

    def PL(pts, c, t):
        cv2.polylines(frame, [np.array([P(pt) for pt in pts])], False, c,
                      max(1, int(round(t * S))), cv2.LINE_AA)

    if cid == "c02":
        cols, rows, cw, ch = 20, 8, 28, 18
        sx, sy = cx - (cols * cw * S) // 2, H - int(210 * S)
        lit = int(159 * e)
        idx = 0
        for r in range(rows):
            for c in range(cols):
                x, y = (sx + c * cw * S) / S, (sy + r * ch * S) / S
                p1 = (x + 2, y + 2)
                p2 = (x + cw - 4, y + ch - 4)
                if idx == 159:
                    R(p1, p2, RED, 2)
                elif idx < lit:
                    R(p1, p2, (200, 195, 190), -1)
                else:
                    R(p1, p2, (45, 50, 58), 1)
                idx += 1
    elif cid == "c03":
        base_y = H - int(100 * S)
        L((240, base_y / S), (1040, base_y / S), MUTED, 1)
        pts = [(x, (base_y - int(130 * S * math.exp(-0.5 * ((x - 420) / 85.0) ** 2) * e)) / S)
               for x in range(260, 740, 10)]
        if len(pts) > 1:
            PL(pts, BLUE, 2)
        R((980, (base_y - int(180 * S * e)) / S), (1010, base_y / S), RED, -1)
    elif cid == "c05":
        C((790, 395), int(24 * e) + 4, BLUE, 2)
    elif cid == "c09":
        sx, sy = (cx - 420 * S) / S, (H - 220 * S) / S
        cnt = int(361 * e)
        for idx in range(361):
            r, c = divmod(idx, 29)
            C((sx + c * 30, sy + r * 14), 3, BLUE if idx < cnt else (40, 45, 55), -1)
    elif cid in ("c10", "c11"):
        for i in range(3):
            ox, oy = 320 + i * 320, H / S - 130
            R((ox - 65, oy - 24), (ox - 10, oy + 20), WHITE, 2)
            R((ox + 10, oy - 24), (ox + 65, oy + 20), WHITE, 2)
            L((ox - 10, oy - 5), (ox + 10, oy - 5), WHITE, 2)
            if p > 0.25:
                R((ox + 52, oy - 26), (ox + 72, oy - 6), BLUE, 2)
    elif cid in ("c13", "c14"):
        y = H / S - 120
        R((cx / S - 120, y - 40), (cx / S + 120, y + 40), BLUE, 2)
        px = 300 + 680 * e
        L((300, y + 70), (px, y + 70), RED, 3)
        C((px, y + 70), 7, RED, -1)
    elif cid == "c15":
        E((cx / S, H / S - 130), (36, 52), 0, 0, int(360 * e), RED, 3)
    elif cid in ("c17", "c19"):
        rng = np.random.default_rng(42)
        pts = rng.integers([240, H / S - 220], [1040, H / S - 70], size=(45, 2))
        for i in range(int(len(pts) * e)):
            C(tuple(pts[i]), 4, BLUE, -1)
    elif cid == "c18":
        for i, h in enumerate([110, 75, 95]):
            x = 440 + i * 180
            R((x, H / S - 80 - int(h * e)), (x + 48, H / S - 80), BLUE, -1)
    elif cid == "c20":
        E((cx / S, H / S - 135), (65, 65), -90, 0, 360, (45, 50, 60), 14)
        E((cx / S, H / S - 135), (65, 65), -90, 0, int(160 * e), BLUE, 14)
    elif cid in ("c21", "c22", "c50", "c51"):
        R((300, H / S - 190), (980, H / S - 65), (30, 36, 44), -1)
        R((300, H / S - 190), (980, H / S - 65), MUTED, 1)
        L((340, H / S - 140), (940, H / S - 140), (70, 80, 95), 2)
        L((340, H / S - 105), (340 + 520 * e, H / S - 105), BLUE, 3)
    elif cid == "c23":
        E((cx / S, H / S - 130), (90, 45), 0, 0, int(360 * e), BLUE, 2)
    elif cid in ("c26", "c27", "c28", "c29", "c30", "c31", "c32", "c33"):
        y0, y1 = H / S - 200, H / S - 70
        R((cx / S - 140, y0), (cx / S + 140, y1), WHITE if cid < "c31" else MUTED, 2)
        if cid in ("c31", "c32", "c33"):
            lx = (cx / S - 240) + 480 * e
            L((cx / S - 240, (y0 + y1) / 2), (lx, (y0 + y1) / 2), RED, 3)
    elif cid in ("c36", "c37", "c38", "c39", "c40", "c41", "c42", "c43", "c44"):
        y = H / S - 120
        L((240, y), (240 + 800 * e, y), WHITE, 2)
        for mx in (340, 560, 780, 960):
            if mx < 240 + 800 * e:
                C((mx, y), 6, BLUE if cid < "c40" else RED, -1)
    elif cid in ("c47", "c49", "c52", "c53", "c54", "c55", "c56", "c57", "c58"):
        y, bw = H / S - 125, int(380 * e)
        R((cx / S - bw, y - 28), (cx / S + bw, y + 28), (50, 60, 80), -1)
        L((cx / S, y - 45), (cx / S, y + 45), RED, 3)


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
    line_h = fs(70) if is_title else (fs(36) if is_credit else fs(54))
    margin = int(round(48 * S))
    label_y = int(round(36 * S))

    for step in range(len(lines) + 1):
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        if label:
            bbox = draw.textbbox((0, 0), label, font=font_label)
            draw.text((W - (bbox[2] - bbox[0]) - margin, label_y), label, font=font_label,
                      fill=(160, 174, 192, 210))
        visible = lines[:step]
        if visible:
            start_y = (H - len(lines) * line_h) // 2 - int(round(20 * S))
            for idx, line in enumerate(visible):
                bbox = draw.textbbox((0, 0), line, font=fnt)
                x = (W - (bbox[2] - bbox[0])) // 2
                y = start_y + idx * line_h
                if em and em in line:
                    pre, rest = line.split(em, 1)
                    cx = x
                    for seg, col, bold in [(pre, (226, 232, 240, 240), False),
                                           (em, (255, 255, 255, 255), True),
                                           (rest, (226, 232, 240, 240), False)]:
                        if seg:
                            draw.text((cx, y), seg, font=fnt, fill=col)
                            if bold:
                                draw.text((cx + int(round(1 * S)), y), seg, font=fnt, fill=col)
                            bb = draw.textbbox((0, 0), seg, font=fnt)
                            cx += (bb[2] - bb[0])
                else:
                    draw.text((x, y), line, font=fnt,
                              fill=(255, 255, 255, 255) if is_title else (238, 242, 246, 245))
        arr = np.array(img)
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


SCENE_MAP = {
    "c01": "exam_desk", "c04": "glasses", "c05": "glasses", "c06": "glasses",
    "c16": "classroom", "c24": "security_gate", "c35": "exam_desk",
    "c45": "classroom", "c46": "classroom", "c48": "rain_street",
    "c59": "exam_desk", "c60": "exam_desk", "c61": "exam_desk",
}


def load_cards():
    script = json.loads((BASE / "대본.json").read_text(encoding="utf-8"))
    return script["cards"]


def render_beat(bid, crf="24"):
    t0 = time.time()
    cards = load_cards()
    beats = {}
    for c in cards:
        beats.setdefault(c["beat"], []).append(c)
    if bid not in beats:
        raise SystemExit(f"unknown beat {bid}")

    clip_path = CLIPS_DIR / f"{bid}.mp4"
    cmd = [
        imageio_ffmpeg.get_ffmpeg_exe(), "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo", "-s", f"{W}x{H}",
        "-pix_fmt", "bgr24", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", crf,
        "-pix_fmt", "yuv420p", "-threads", "2",
        str(clip_path),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    for card in beats[bid]:
        cid, dur = card["id"], card["d"]
        n_frames = dur * FPS
        overlays = make_text_overlay(card)
        sc_key = SCENE_MAP.get(cid)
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
    err = proc.stderr.read().decode("utf-8", "ignore")
    rc = proc.wait()
    size = clip_path.stat().st_size / (1024 * 1024) if clip_path.exists() else 0
    print(f"Beat {bid} rendered in {time.time() - t0:.1f}s rc={rc} size={size:.1f}MB", flush=True)
    if rc != 0:
        print(err[-1500:])
        raise SystemExit(1)


def mux(crf_note=""):
    clips = [CLIPS_DIR / f"b{i}.mp4" for i in range(1, 8)]
    missing = [str(c) for c in clips if not c.exists()]
    if missing:
        raise SystemExit(f"missing clips: {missing}")
    concat_txt = CLIPS_DIR / "concat.txt"
    concat_txt.write_text("\n".join(f"file '{c.name}'" for c in clips), encoding="utf-8")
    out = BASE / "AI안경과_시험의_종말_1080p.mp4"
    cmd = [
        imageio_ffmpeg.get_ffmpeg_exe(), "-y",
        "-f", "concat", "-safe", "0", "-i", str(concat_txt),
        "-i", str(BASE / "audio" / "master_600s.m4a"),
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
        "-movflags", "+faststart",
        "-shortest", str(out),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    print(f"Mux rc={res.returncode}")
    if res.returncode != 0:
        print(res.stderr[-1500:])
        raise SystemExit(1)
    print(f"Output: {out}  {out.stat().st_size / (1024 * 1024):.1f} MB {crf_note}")


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "all"
    if arg == "--mux":
        mux()
    elif arg == "all":
        for b in ("b1", "b2", "b3", "b4", "b5", "b6", "b7"):
            render_beat(b)
        mux()
    else:
        render_beat(arg)
