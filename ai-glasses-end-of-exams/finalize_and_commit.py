import base64
import json
import subprocess
from pathlib import Path

OUT_DIR = Path("work/ai-glasses-end-of-exams")
p = OUT_DIR / "대본.json"
s = json.loads(p.read_text(encoding="utf-8"))
for c in s["cards"]:
    if c["id"] == "c63":
        c["lines"] = ["참고: 이윤미(2015)·이욱연(2023)", "음악: Kevin MacLeod(CC BY)"]
p.write_text(json.dumps(s, ensure_ascii=False, indent=2), encoding="utf-8")

title = s["meta"]["screen_title"]
axis = s["meta"]["axis_fact"]

lines = [
    "---",
    "type: capture",
    "aliases: []",
    'description: "10-minute motion-graphics script, fact-backing table, and Motion Art Director 4.1.0 plan on AI glasses and the end of closed-book exams."',
    "author:",
    '  - "Pickle (mobile agent)"',
    "date created: 2026-11-23",
    "date modified: 2026-11-23",
    "tags:",
    "  - capture",
    "  - pickle-mobile",
    "  - video-script",
    "  - motion-art-director",
    "source_type: pickle-mobile",
    "status: captured",
    "---",
    "",
    f"# {title}",
    "",
    "## 원문",
    "",
    "> “AI안경과 시험의 종말“이라는 내용으로 생각읗 하고 있어 - AI 안경 관련해서, 뭐 그, 이렇게 말도 말고 탈도 많았고 했지만, 결국 세무사 시험도 그렇고 어쨌든 근본적으로는 시험이라는 제도가 수명을 다했다라는 것이 본질이라는 생각이 들거든요. 이에 관한 문제의식을 깊게 다루는 영상을 만들어 볼까 해요.",
    "",
    "## 정리",
    "",
    "- 사용 스킬: `[[achmage-video-script]]` → `[[achmage-story-research]]` → `[[motion-art-director]]` (4.1.0)",
    "- 갈래·분량: **L(구획형, 7개 구획)** · **600초(10분 00초)** · 총 **63장**(편집 50장 1,253자, 인용 4장, 무문장 5장, 제목·이름 2장, 표기 2장)",
    f"- 축이 되는 사실: {axis}",
    "- PC에서 실행 필요: 현재 모바일 환경에는 Node.js·FFmpeg가 없어 `motion-art-director` 4.1.0 실제 MP4 렌더링은 PC에서 진행해야 합니다.",
    "",
    "## 1. 7개 구획 구성 (600초)",
    "",
    "| 구획 | 시작 | 내용 |",
    "|---|---|---|",
    "| b1. 훅과 제목 | 0:00 | 160문항 중 1개 오답, 평균 30.18점 과목 100점, 안경다리 렌즈 → 제목 |",
    "| b2. 단속의 역설 | 0:54 | 7월 2차 361개 실 스마트안경 교육자료 배포 → 첫 꺾임(초소형 카메라 적발 0건) |",
    "| b3. 세계의 기술 전쟁 | 2:24 | 기술자격·토익·논술·내신·수능 1,312개 시험장, 영국 Ofqual 44.3% & 서한 인용 |",
    "| b4. 둘째 꺾임과 개념 | 3:54 | 둘째 꺾임('하지만') → 닫힌 방의 전제 붕괴 → 개념 '폐쇄형 시험의 수명' |",
    "| b5. 역사의 거울 | 5:34 | 수나라 과거제(1894·1905 폐지)와 20세기 표준화 시험, 가드너 형식적 vs 도제적 모형 |",
    "| b6. 창시자의 일침 | 7:14 | 11/19 리트 만점자 비극 & 11/23 박도순 초대 평가원장 인터뷰 원문 인용 3건 |",
    "| b7. 결말과 여운 | 8:49 | 정리 → 8초 뜸 → '우리가 막아야 할 것은 안경인가 / 아니면 이 종이 한 장의 수명인가' |",
    "",
    "## 2. 오픈소스 음악 (Incompetech, CC BY 4.0)",
    "",
    "- `b1~b3` (0:17~3:41): **Crypto** (Kevin MacLeod, 03:24, 80 BPM) — `https://incompetech.com/music/royalty-free/mp3-royaltyfree/Crypto.mp3`",
    "- `b4~b5` (4:00~7:36): **Distant Tension** (Kevin MacLeod, 03:48) — `https://incompetech.com/music/royalty-free/mp3-royaltyfree/Distant%20Tension.mp3`",
    "- `b6~b7` (7:36~10:00): **On the Passing of Time** (Kevin MacLeod, 03:45, 80 BPM) — `https://incompetech.com/music/royalty-free/mp3-royaltyfree/On%20the%20Passing%20of%20Time.mp3`",
    "",
    "## 3. 카드 전체 대본 (63장)",
    "",
]

for c in s["cards"]:
    txt = " / ".join(c["lines"]) if c["lines"] else "(무문장)"
    lbl = f" `[{c['label']}]`" if c.get("label") else ""
    lines.append(f"- **{c['id']}** ({c['t']}s, +{c['d']}s, {c['kind']}): {txt}{lbl}")

lines.extend([
    "",
    "## 4. 받침 취재 요약 (원자료 직접 열람)",
    "",
    "- 인용 4건(`c22` 영국 Ofqual 서한, `c51·c53·c54` 한겨레 박도순 인터뷰) 모두 원문 직접 대조 완료.",
    "- 주요 출처: 한국산업인력공단(11/15·11/20), 아주경제·박수민 의원실(11/18), 영국 Ofqual(2025 통계·2026.11.18 서한), 한겨레 박도순 인터뷰(11/23), 이윤미(2015), 이욱연(2023).",
])

md_path = OUT_DIR / "2026-11-23-AI안경과-시험의-종말.md"
md_path.write_text("\n".join(lines), encoding="utf-8")

content = base64.b64encode(md_path.read_bytes()).decode("ascii")
payload = json.dumps({
    "message": "Add 10-min motion script & research capture: AI glasses and end of exams",
    "content": content,
    "branch": "main",
})
proc = subprocess.run(
    [
        "gh", "api", "-X", "PUT",
        "repos/laguna821/achmage-os-pocket/contents/01_Inbox/pickle-mobile/2026-11-23-AI%EC%95%88%EA%B2%BD%EA%B3%BC-%EC%8B%9C%ED%97%98%EC%9D%98-%EC%A2%85%EB%A7%90.md",
        "--input", "-",
    ],
    input=payload,
    text=True,
    capture_output=True,
)
print("EXIT:", proc.returncode)
if proc.returncode != 0:
    print("STDERR:", proc.stderr)
else:
    d = json.loads(proc.stdout)
    print("COMMIT:", d.get("commit", {}).get("html_url"))
