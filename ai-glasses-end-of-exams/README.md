# AI 안경과 시험의 종말

[![▶ 영상 바로 재생하기 (1080p · 10:00)](assets/scene_glasses.png)](https://laguna821.github.io/Hallym_Media_Day/ai-glasses-end-of-exams/)

▶ **[영상 바로 재생하기 — 1080p · 10:00](https://laguna821.github.io/Hallym_Media_Day/ai-glasses-end-of-exams/)** · [MP4 직접 스트리밍/다운로드](https://laguna821.github.io/Hallym_Media_Day/ai-glasses-end-of-exams/AI%EC%95%88%EA%B2%BD%EA%B3%BC_%EC%8B%9C%ED%97%98%EC%9D%98_%EC%A2%85%EB%A7%90_1080p.mp4)

> 단속할수록 드러나는 제도의 수명

10분(600초) 모션그래픽 영상의 **1080p 완성본**과 그 제작 소스 일체.

2026년 4월 25일 세무사 2차 시험에서 160문항 가운데 한 문제만 틀린 수석 합격자가 나왔고, 그가 쓴 것은 두꺼운 안경다리 끝의 초소형 카메라였다. 당국은 두 달 뒤 361개 시험실에 스마트 안경 식별 자료를 배포했지만, 적발은 0건이었다. 이 영상은 그 단속 경쟁의 끝에서 **닫힌 방에서 정답을 맞히던 시험이라는 제도 자체가 수명을 다했는가**를 묻는다.

- 갈래·분량: 구획형(L) 7개 구획 · 600초 · 63장(편집 50 / 인용 4 / 무문장 5 / 제목·이름 2 / 표기 2)
- 축이 되는 사실: 2026년 7월 세무사 2차 시험장 361개 실에 스마트 안경 식별 자료가 배포됐으나, 수석 합격자는 초소형 카메라로 적발 0건 속에 통과했다
- 마지막 질문: “우리가 막아야 할 것은 안경인가 / 아니면 이 종이 한 장의 수명인가”

## 1080p 완성본 스펙

| 항목 | 값 |
|---|---|
| 파일 | `AI안경과_시험의_종말_1080p.mp4` |
| 해상도 | 1920 × 1080 (16:9) |
| 프레임레이트 | 24 fps (24 tbr) |
| 길이 | 10:00.00 (600.0초) |
| 비디오 | H.264 High, yuv420p, CRF 24 (libx264) |
| 오디오 | AAC-LC, 160 kbps, 44.1 kHz 스테레오 |
| 파일 크기 | 17.2 MB (17,988,943 바이트) |
| 렌더 방식 | 7개 구획(b1~b7) 분할 렌더 → concat 병합 → 오디오 먹싱 |

최초 완성본은 1280×720(`render_video_fast.py`)이었고, 이 1080p판은 원본 720p 좌표계의 모든 텍스트 위치·폰트 크기(38/36/54/20 → 57/54/81/30 px)·줄 간격·여백·실사 배경 크롭·모션 도해 좌표를 **정확히 1.5배로 비례 확대**해 다시 렌더한 것이다(`render_video_1080p.py`, `S = 1920/1280`). 720p판과 같은 시점의 프레임을 비교했을 때 평균 절대차 1.56/255로 구도가 일치한다.

## 폴더 구성

```
ai-glasses-end-of-exams/
├── AI안경과_시험의_종말_1080p.mp4     # 1080p 완성본 (1920×1080, 10:00, 17.2MB)
├── index.html                         # GitHub Pages 바로재생 플레이어 (챕터·다운로드)
├── README.md                          # 이 문서
├── 2026-11-23-AI안경과-시험의-종말.md  # 기획 원문·구획 구성·음원 출처·63장 카드 대본
├── 대본.json                          # 카드 단위 렌더 입력(대사·자막·도해·모션·사운드 지시)
├── 받침.json                          # 카드별 사실 근거(출처·인용·검증 상태)
├── motion_project.json                # Motion Art Director 프로젝트 정의
├── render_video_1080p.py              # 1080p 렌더러 (이 완성본을 만든 스크립트)
├── render_video_fast.py               # 720p 고속 렌더러 (최초 완성본)
├── render_video.py                    # 720p 초기 렌더러
├── generate_all.py                    # 대본·받침·프로젝트 아티팩트 생성
├── build_artifacts.py                 # 63장 카드 및 근거표 빌드
├── finalize_and_commit.py             # 대본 마감(마지막 표기 카드 정리 등)
├── scripts/
│   ├── build_sheet.py                 # 시트 빌드 보조
│   └── check_backing.py               # 근거 누락 점검
├── assets/                            # 실사 톤 배경 5장 (이미지 생성 모델로 제작한 가상 장면)
│   ├── scene_exam_desk.png
│   ├── scene_glasses.png
│   ├── scene_security_gate.png
│   ├── scene_classroom.png
│   └── scene_rain_street.png
└── audio/
    ├── Crypto.mp3                     # Kevin MacLeod, CC BY 4.0
    ├── Distant_Tension.mp3            # Kevin MacLeod, CC BY 4.0
    ├── On_the_Passing_of_Time.mp3     # Kevin MacLeod, CC BY 4.0
    └── master_600s.m4a                # 위 3곡을 600초 타임라인에 맞춰 믹싱한 마스터
```

## 7개 구획

| 구획 | 시작 | 내용 |
|---|---|---|
| b1. 훅과 제목 | 0:00 | 160문항 중 1개 오답, 평균 30.18점 과목의 100점, 안경다리 끝의 작은 렌즈 → 제목 |
| b2. 단속의 역설 | 1:02 | 361개 시험실 스마트안경 교육자료 배포 → 첫 꺾임(초소형 카메라 적발 0건) |
| b3. 세계의 기술 전쟁 | 2:21 | 수능 1,312개 시험장, 영국 Ofqual 44.3%와 서한 인용 |
| b4. 둘째 꺾임과 개념 | 3:40 | 닫힌 방의 전제 붕괴 → 개념 ‘폐쇄형 시험의 수명’ |
| b5. 역사의 거울 | 5:22 | 수나라 과거제와 20세기 표준화 시험, 가드너의 형식적·도제적 모형 |
| b6. 창시자의 일침 | 7:11 | 리트 만점자 비극, 박도순 초대 평가원장 인터뷰 원문 인용 |
| b7. 결말과 여운 | 8:49 | 정리 → 8초 뜸 → 마지막 질문 |

## 다시 렌더하기

요구 사항

- Python 3.12, `opencv-python`, `numpy`, `Pillow`, `imageio-ffmpeg` (ffmpeg 바이너리 내장)
- 한글 폰트: `NotoSansCJKkr-Regular.otf`, `NotoSerifCJKkr-Regular.otf` (스크립트 내 경로 `/usr/share/fonts/pickle-hwp/`)
- 스크립트는 `work/ai-glasses-end-of-exams` 기준 상대 경로(`BASE`)를 쓰므로, 저장소에서 돌릴 때는 `BASE` 상수를 이 폴더 경로로 바꾼다

```bash
# 구획 단위 렌더 (한 프로세스가 길어지지 않도록 b1~b7을 나눠 실행)
python3 render_video_1080p.py b1
python3 render_video_1080p.py b2
# … b7까지

# 7개 클립 병합 + 오디오 먹싱 → AI안경과_시험의_종말_1080p.mp4
python3 render_video_1080p.py --mux
```

`render_video_1080p.py all` 은 7개 구획을 순차 렌더한 뒤 바로 먹싱한다.

## 음원 — Creative Commons Attribution 4.0

영상에 사용한 음악은 모두 **Kevin MacLeod (Incompetech)** 의 곡이며 **CC BY 4.0** 으로 배포된다.
원곡과 라이선스 전문: <https://creativecommons.org/licenses/by/4.0/>, <https://incompetech.com/music/royalty-free/>

| 구간 | 곡 | 작곡 | 길이 | 원본 |
|---|---|---|---|---|
| 0:17 ~ 3:41 | **Crypto** (80 BPM) | Kevin MacLeod (Incompetech) | 3:24 | <https://incompetech.com/music/royalty-free/mp3-royaltyfree/Crypto.mp3> |
| 4:00 ~ 7:36 | **Distant Tension** | Kevin MacLeod (Incompetech) | 3:48 | <https://incompetech.com/music/royalty-free/mp3-royaltyfree/Distant%20Tension.mp3> |
| 7:36 ~ 10:00 | **On the Passing of Time** (80 BPM) | Kevin MacLeod (Incompetech) | 3:45 | <https://incompetech.com/music/royalty-free/mp3-royaltyfree/On%20the%20Passing%20of%20Time.mp3> |

크레딧 표기: *Music by Kevin MacLeod (incompetech.com), Licensed under Creative Commons: By Attribution 4.0 License.*

## 배경 이미지

`assets/` 의 실사 톤 배경 5장은 이미지 생성 모델로 제작한 **가상 장면(스탠드인)** 이다. 실제 시험장·인물 사진이 아니며, 인물 식별이 가능한 요소는 넣지 않았다.

## 화면 표기 출처

한국산업인력공단(2026.11.15/20), 박수민 의원실·아주경제(2026.11.18), 영국 Ofqual(2025/2026.11.18), 한겨레 박도순 인터뷰(2026.11.23), 이윤미(2015), 이욱연(2023). 카드별 근거는 `받침.json` 참조.
