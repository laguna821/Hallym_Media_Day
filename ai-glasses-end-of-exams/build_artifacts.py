import json
import re
from pathlib import Path

OUT_DIR = Path("work/ai-glasses-end-of-exams")

def clean_len(lines):
    s = "".join(lines)
    return len(re.sub(r"[\s\.,?!\"'“”‘’·—\-()]", "", s))

# 1. 대본.json
script = {
    "meta": {
        "title": "AI 안경과 시험의 종말 | 단속할수록 드러나는 제도의 수명",
        "screen_title": "AI 안경과 시험의 종말",
        "lang": "ko",
        "family": "L",
        "family_reason": "사건(세무사 시험)에서 세계적 확산, 역사적 기원(과거제·표준화 시험), 제도 본질(수능 창시자 증언)까지 7개 구획으로 10분간 단계적으로 깊이를 더한다",
        "target_seconds": 600,
        "hook_mode": "감춤",
        "logline": "AI 안경과 초소형 카메라 부정행위를 둘러싼 단속 경쟁은, 닫힌 방에서 정답을 맞히던 시험이라는 제도 자체가 수명을 다했음을 드러낸다.",
        "audience_belief": "AI 안경과 초소형 카메라만 철저히 단속하면 시험의 공정성을 지킬 수 있다",
        "axis_fact": "2026년 7월 세무사 2차 시험장 361개 실에 스마트 안경 식별 자료가 배포됐지만, 수석 합격자는 초소형 카메라로 적발 0건 속에 통과했다",
        "withhold": ["AI 안경", "스마트 안경", "세무사 시험", "시험의 종말"],
        "ending": {
            "type": "질문",
            "callback": "안경과 종이 한 장",
            "callback_kind": "낱말"
        },
        "materials": "실사(시험장·안경·감독관 재연/스톡), 기록(공단 교육자료·보도자료·Ofqual 서한·과거제/표준화 시험 사료), 도해(점수 분포·단속 사각지대·제도 전제 붕괴), 타이포",
        "type_style": {
            "pos": "가운데",
            "face": "가는 흰 고딕(Pretendard Light), 인용은 명조(Noto Serif KR)",
            "size": "화면 높이의 5%(1080p 기준 54px)",
            "em": "굵기 한 단계(SemiBold)",
            "ground": "어두운 화면(#0B0D10)"
        },
        "cast": [
            {"id": "시험지", "look": "어두운 책상 위 흰 OMR 답안지와 종이 시험지 한 장", "fixed": "화면 아래 3분의 1 또는 좌우 배치로 가운데 문장 영역 비움"},
            {"id": "검은안경", "look": "무광 검정 뿔테 안경 실루엣과 오른쪽 테두리 미세 렌즈", "fixed": "렌즈 반사광은 청색(#3B82F6) 포인트"}
        ],
        "visual_code": [
            {"sign": "파란색(#3B82F6) 테두리·하이라이트", "means": "단속이 겨냥한 기기·규제망"},
            {"sign": "붉은색(#EF4444) 점·선", "means": "단속망을 통과한 사각지대·붕괴된 전제"},
            {"sign": "백색(#F8FAFC) 선·도해", "means": "시험 제도의 구조와 역사적 흐름"}
        ],
        "music_brief": {
            "policy": "existing-recordings-only",
            "tracks": [
                {"seq": "b1-b3", "title": "Crypto", "artist": "Kevin MacLeod (Incompetech)", "license": "CC BY 4.0", "url": "https://incompetech.com/music/royalty-free/mp3-royaltyfree/Crypto.mp3", "length_sec": 204, "bpm": 80, "in": "c03", "out": "c24"},
                {"seq": "b4-b5", "title": "Distant Tension", "artist": "Kevin MacLeod (Incompetech)", "license": "CC BY 4.0", "url": "https://incompetech.com/music/royalty-free/mp3-royaltyfree/Distant%20Tension.mp3", "length_sec": 228, "bpm": None, "in": "c25", "out": "c46"},
                {"seq": "b6-b7", "title": "On the Passing of Time", "artist": "Kevin MacLeod (Incompetech)", "license": "CC BY 4.0", "url": "https://incompetech.com/music/royalty-free/mp3-royaltyfree/On%20the%20Passing%20of%20Time.mp3", "length_sec": 225, "bpm": 80, "in": "c47", "out": "c66", "end": "곡의 마지막 피아노 잔향이 마지막 한 줄 카드(c65)와 함께 잦아든다"}
            ],
            "avoid": "과도한 오케스트라 팡파르, 가사 있는 보컬, 합성 앰비언트"
        },
        "sources": [
            {"id": "S1", "label": "연합뉴스, 제63회 세무사 시험 수석 의혹·자수 보도, 2026.11.12/15", "url": "https://www.yna.co.kr/view/AKR20261112172800530", "checked": "160문제 중 1문제 오답(397.5점), 세법학개론 평균 30.18점 vs 100점", "status": "직접 확인 (일부는 발췌로 확인)"},
            {"id": "S2", "label": "한국산업인력공단, 제63회 세무사시험 AI기기 부정행위 공단 입장문, 2026.11.15", "url": "https://webzine.hrdkorea.or.kr/section/press/view?id=13804", "checked": "AI 인스펙터 확대, 안경 전수조사, 전파탐지기 도입 등 공식 입장 전문", "status": "직접 확인"},
            {"id": "S3", "label": "아주경제, 박수민 의원실 자료 기반 단독 보도, 2026.11.18", "url": "https://www.ajunews.com/view/20261118095419338", "checked": "7/18 2차 시험 20개 시험장 361개 실 스마트안경 교육자료 배포, 적발 0건, 초소형 카메라 사용", "status": "직접 확인"},
            {"id": "S4", "label": "한국산업인력공단, 세무사 1차 전자통신기기 관리 보도설명자료, 2026.11.20", "url": "https://webzine.hrdkorea.or.kr/section/press/view?id=13807&page=1", "checked": "10/31 공인중개사 269개 시험장 스마트안경 1명 적발 등 조치 내역", "status": "직접 확인"},
            {"id": "S5", "label": "BBC News 코리아, 스마트안경 AI 부정행위 국내외 현황, 2026.11.16", "url": "https://www.bbc.com/korean/articles/ckr5g6ng9115o", "checked": "수능 1312개 시험장 전담인력, 기술자격 6건, 토익 2건, 내신 4건, 시립대·연세대", "status": "직접 확인 (일부는 발췌로 확인)"},
            {"id": "S6", "label": "영국 Ofqual, 2025 여름 부정행위 통계 및 2026.11.18 최고규제책임자 서한", "url": "https://www.gov.uk/government/publications/letter-to-awarding-organisations-about-misuse-of-ai-and-wearable-technology/letter-to-awarding-organisations-about-artificial-intelligence-in-non-exam-assessments-and-misuse-of-wearable-technology", "checked": "2025 여름 휴대폰·통신기기 2,225건(44.3%), We cannot rely on invigilators alone 원문", "status": "직접 확인"},
            {"id": "S7", "label": "이윤미(홍익대), 교육에서 평가정책의 역사와 미래, 2015 / 이욱연(서강대), 2023", "url": "https://21erick.org/wp-content/uploads/2020/05/%EA%B5%90%EC%9C%A1%EC%97%90%EC%84%9C-%ED%8F%89%EA%B0%80%EC%A0%95%EC%B1%85%EC%9D%98-%EC%97%AD%EC%82%AC%EC%99%80-%EB%AF%B8%EB%9E%98-2015.pdf", "checked": "1845년 보스턴 표준화 시험, 1905년 비네 검사·중국 과거제 폐지, 가드너 형식적 vs 도제적 모형", "status": "직접 확인 (일부는 발췌로 확인)"},
            {"id": "S8", "label": "한겨레, 박도순 초대 한국교육과정평가원장 인터뷰, 2026.11.23", "url": "https://www.hani.co.kr/arti/society/schooling/1288496.html", "checked": "AI가 답할 수 있는 문제의 타당성, 수능 20점 오차 vs 1점 차 줄세우기, 가위바위보 비유 원문", "status": "직접 확인"},
            {"id": "S9", "label": "연합뉴스, 리트(LEET) 만점자 의혹과 평가 전환 전문가 제언, 2026.11.20", "url": "https://www.yna.co.kr/view/AKR20261119166800004", "checked": "수능 당일 리트 첫 만점자 사망 및 정답 맞히기 평가 한계 지적", "status": "직접 확인 (일부는 발췌로 확인)"}
        ],
        "assumptions": [
            "영상 길이 10분(600초), 7개 구획(L 갈래), 1080p 30fps 가로형(16:9) 기준",
            "실사 장면은 공개 라이선스 스톡·기록 자료 캡처·모션그래픽 도해·타이포를 혼합해 설계"
        ],
        "review_notes": []
    },
    "beats": [
        {"id": "b1", "name": "구획 1: 훅과 제목", "job": "이상한 점수 하나와 안경 실루엣으로 문을 열고 주제를 밝힌다", "scene": "어두운 책상 위 종이 한 장과 안경다리 클로즈업, 160칸 중 1칸만 다른 도해", "text": "160문제 중 단 한 문제, 수험생들이 먼저 의심한 물건"},
        {"id": "b2", "name": "구획 2: 단속의 역설", "job": "안경을 막기 위해 361개 시험실을 교육했으나 초소형 카메라에 뚫린 사실을 드러낸다", "scene": "파란 테두리가 표시된 스마트 안경 교육자료 도해에서 붉은 점이 빠져나가는 모션", "text": "361개 시험실의 대비, 적발 0건의 이유, 첫 꺾임"},
        {"id": "b3", "name": "구획 3: 세계의 기술 전쟁", "job": "한국과 영국·중국 시험장이 벌이는 끝없는 단속 군비경쟁을 보여준다", "scene": "수능 1,312개 시험장 지도, 영국 Ofqual 44.3% 도표, 서한 원문 캡처", "text": "전파탐지기와 전담 인력, 감독관만으로는 막을 수 없다는 고백"},
        {"id": "b4", "name": "구획 4: 둘째 꺾임과 개념", "job": "단속이 성공해도 남는 본질적 물음, 폐쇄형 시험의 전제 붕괴를 명명한다", "scene": "닫힌 교실 도해의 벽이 투명해지며 0.1초 만에 답이 들어오는 네트워크 모션", "text": "둘째 꺾임, 답을 아는 기계가 없던 시절의 전제, 개념 이름"},
        {"id": "b5", "name": "구획 5: 역사의 거울", "job": "1,400년 전 과거제와 20세기 표준화 시험이 태어난 조건과 폐지된 이유를 짚는다", "scene": "1894·1905년 연표, 가드너의 형식적 모형 vs 도제적 모형 대비 도해", "text": "신분을 깬 혁신에서 암기 경쟁으로, 조건이 바뀌면 제도도 끝난다"},
        {"id": "b6", "name": "구획 6: 창시자의 일침", "job": "1점 차 줄 세우기의 비극과 33년 전 수능 설계자의 증언을 대조한다", "scene": "20점 오차 폭 위에 1점 눈금을 긋는 모션그래픽, 인터뷰 원문 명조 인용", "text": "공정함과 타당함의 차이, 박도순 초대 평가원장 인용"},
        {"id": "b7", "name": "구획 7: 결말과 여운", "job": "보안 검색대가 된 시험장을 비추고 훅의 안경과 종이 한 장으로 되받는다", "scene": "검색대를 통과하는 실루엣 뒤로 다시 첫 장면의 종이 한 장과 안경", "text": "정리 카드, 5초 뜸, 마지막 한 줄 질문과 참고 자료"}
    ],
    "cards": [
        # b1: 0:00 ~ 0:54 (54s)
        {"id": "c01", "beat": "b1", "d": 5, "kind": "무문장", "lines": [], "sound": "적막한 시험지 넘기는 소리, 무음악",
         "visual": {"type": "실사", "desc": "어두운 책상 위 흰 OMR 답안지와 종이 시험지 한 장을 비추는 정적 클로즈업", "carries": "장소가 시험장임을 암시", "frame": "근접", "events": 1, "motion": "화면: 미세 줌인 / 대상: 종이 그림자 / 넘김: 컷", "callback": True, "footage": {"search": ["exam paper desk dark", "blank answer sheet"], "must": "어두운 책상, 글자 읽히지 않게", "min_len": 10, "stand_in": False}}},
        {"id": "c02", "beat": "b1", "d": 8, "kind": "편집", "lines": ["160개의 문항 가운데", "틀린 것은 단 하나였다"], "em": "단 하나", "src": "S1", "label": "2026년 4월 25일",
         "visual": {"type": "도해", "desc": "160개 작은 사각형 격자 중 159개가 흰색으로 채워지고 1개만 빈칸으로 남는다", "carries": "160문제 중 1문제 오답이라는 시각적 압도감", "frame": "중간", "events": 2, "motion": "화면: 고정 / 대상: 격자 순차 점등 / 넘김: 컷"}},
        {"id": "c03", "beat": "b1", "d": 9, "kind": "편집", "lines": ["응시자 평균 30점대인 과목에서", "홀로 100점을 받은 수석 합격자"], "em": "홀로 100점", "src": "S1", "label": "세법학개론 평균 30.18점", "sound": "Crypto 진입 (BPM 80, 조용한 긴장감)",
         "visual": {"type": "도해", "desc": "낮은 종 모양 정규분포(30점 부근) 오른쪽 끝에 홀로 떨어진 100점 막대", "carries": "통계적 이상치의 크기", "frame": "중간", "events": 2, "motion": "화면: 고정 / 대상: 분포 곡선 드로잉 / 넘김: 디졸브"}},
        {"id": "c04", "beat": "b1", "d": 8, "kind": "편집", "lines": ["수험생들이 가장 먼저", "의심한 것은 사람이 아니라"], "em": "사람이 아니라",
         "visual": {"type": "실사", "desc": "어두운 배경 위에 무광 검정 뿔테 안경 실루엣이 서서히 떠오른다", "carries": "의심의 대상이 착용 물건임", "frame": "근접", "events": 1, "motion": "화면: 얕은 심도 / 대상: 안경 회전 / 넘김: 컷", "footage": {"search": ["black eyeglasses dark background"], "must": "상표 없음, 어두운 배경", "min_len": 8, "stand_in": False}}},
        {"id": "c05", "beat": "b1", "d": 7, "kind": "편집", "lines": ["두꺼운 안경다리 끝에 숨은", "작은 렌즈 하나였다"], "em": "작은 렌즈",
         "visual": {"type": "도해", "desc": "(앞 장면 계속) 안경다리 모서리에 작은 원형 렌즈 외곽선이 점등된다", "carries": "일반 안경과 다른 미세 구조", "frame": "근접", "events": 1, "motion": "화면: 정지 / 대상: 렌즈 원형 스캔 / 넘김: 컷"}},
        {"id": "c06", "beat": "b1", "d": 8, "kind": "편집", "lines": ["하지만 진짜 질문은", "안경 너머에 있었다"], "em": "안경 너머",
         "visual": {"type": "실사", "desc": "안경 렌즈를 통과해 시험지가 일그러져 보이는 은유 컷", "carries": "시선이 기기에서 제도로 옮겨감", "frame": "근접", "events": 1, "motion": "화면: 포커스 이동 / 대상: 종이 흐려짐 / 넘김: 암전"}},
        {"id": "c07", "beat": "b1", "d": 9, "kind": "제목", "lines": ["AI 안경과", "시험의 종말"], "em": "시험의 종말",
         "visual": {"type": "타이포", "desc": "검은 화면 가운데 정갈한 흰 제목과 얇은 수평선 하나", "carries": "", "frame": "전경", "events": 1, "motion": "화면: 고정 / 대상: 수평선 확장 / 넘김: 컷"}},

        # b2: 0:54 ~ 2:24 (90s)
        {"id": "c08", "beat": "b2", "d": 4, "kind": "무문장", "lines": [],
         "visual": {"type": "기록", "desc": "2026년 7월 제63회 세무사 2차 시험 감독용 교육자료 도식 재구성", "carries": "공식 대응이 이미 존재했음", "frame": "전경", "events": 1, "motion": "화면: 서서히 패닝 / 대상: 문서 레이어 / 넘김: 컷"}},
        {"id": "c09", "beat": "b2", "d": 9, "kind": "편집", "lines": ["이미 당국은 두 달 뒤 2차 시험에", "정밀 단속망을 깔았다"], "em": "정밀 단속망", "src": "S3", "label": "2026년 7월 18일 · 박수민 의원실 자료",
         "visual": {"type": "도해", "desc": "전국 20개 시험장, 361개 시험실 아이콘이 격자로 펼쳐진다", "carries": "단속 규모(20개 시험장 361실)", "frame": "전경", "events": 2, "motion": "화면: 고정 / 대상: 361개 점 점등 / 넘김: 컷"}},
        {"id": "c10", "beat": "b2", "d": 9, "kind": "편집", "lines": ["시중 스마트 안경 기종마다", "렌즈 위치까지 파란 선으로 표시해"], "em": "파란 선", "src": "S3", "label": "메타 레이벤·오클리·알눈 등",
         "visual": {"type": "도해", "desc": "안경 3종의 정면·측면 도면 위에 파란색(#3B82F6) 사각형이 렌즈 위치를 짚는다", "carries": "구체적 식별 대상과 위치", "frame": "중간", "events": 2, "motion": "화면: 고정 / 대상: 파란 마커 깜빡임 / 넘김: 컷"}},
        {"id": "c11", "beat": "b2", "d": 8, "kind": "편집", "lines": ["전국 361개 시험실 감독관에게", "안경다리 터치까지 감시하게 했다"], "em": "감시하게 했다", "src": "S3",
         "visual": {"type": "도해", "desc": "감독 지침 항목(육안 점검, 다리 터치, 렌즈 점등) 체크리스트가 차례로 켜진다", "carries": "현장 감독 기준 3가지", "frame": "중간", "events": 2, "motion": "화면: 고정 / 대상: 체크 표시 / 넘김: 컷"}},
        {"id": "c12", "beat": "b2", "d": 3, "kind": "편집", "lines": ["그런데"], "turn": True,
         "visual": {"type": "타이포", "desc": "검은 화면 가운데 '그런데' 한 단어만 남고 파란 선들이 꺼진다", "carries": "", "frame": "전경", "events": 1, "motion": "화면: 고정 / 대상: 단색 전환 / 넘김: 컷"}},
        {"id": "c13", "beat": "b2", "d": 9, "kind": "편집", "lines": ["수석 합격자가 시험장에 들고 간 것은", "스마트 안경이 아니었다"], "em": "스마트 안경이 아니었다", "src": "S1",
         "visual": {"type": "도해", "desc": "파란 테두리 안경 도면 옆으로 작은 붉은(#EF4444) 점 하나가 비켜 지나간다", "carries": "단속망과 실제 도구의 어긋남", "frame": "중간", "events": 1, "motion": "화면: 고정 / 대상: 붉은 점 이동 / 넘김: 컷"}},
        {"id": "c14", "beat": "b2", "d": 9, "kind": "편집", "lines": ["별도의 초소형 카메라로 찍고", "AI로 풀어 스마트폰으로 받아 적었다"], "em": "초소형 카메라", "src": "S1", "label": "2026년 11월 15일 본인 자백",
         "visual": {"type": "도해", "desc": "카메라(촬영) → AI(풀이) → 스마트폰(수신) 3단계 붉은 연결선", "carries": "실제 부정행위 경로", "frame": "전경", "events": 3, "motion": "화면: 고정 / 대상: 화살표 순차 연결 / 넘김: 컷"}},
        {"id": "c15", "beat": "b2", "d": 8, "kind": "편집", "lines": ["1차와 2차 두 번의 시험 내내", "감독일지 적발은 0건이었다"], "em": "적발은 0건", "src": "S3", "label": "용마중 17실 · 서울반도체고 19실",
         "visual": {"type": "도해", "desc": "감독일지 양식 화면 위에 크게 찍히는 숫자 '0'", "carries": "현장 감시망의 완전한 무력화", "frame": "중간", "events": 1, "motion": "화면: 미세 줌인 / 대상: 숫자 0 / 넘김: 컷"}},
        {"id": "c16", "beat": "b2", "d": 9, "kind": "편집", "lines": ["본인이 유튜브에서 자백하기 전까지", "시험 제도는 아무것도 몰랐다"], "em": "아무것도 몰랐다", "src": "S3", "label": "2026년 11월 15일",
         "visual": {"type": "실사", "desc": "텅 빈 시험실 복도의 닫힌 문", "carries": "사후 적발 이전까지의 정적", "frame": "전경", "events": 1, "motion": "화면: 천천히 줌아웃 / 대상: 없음 / 넘김: 디졸브", "footage": {"search": ["empty school hallway door dark"], "must": "사람 없음, 어두운 톤", "min_len": 9, "stand_in": True}}},

        # b3: 2:24 ~ 3:54 (90s)
        {"id": "c17", "beat": "b3", "d": 8, "kind": "편집", "lines": ["이 균열은 자격시험 하나에서", "일어난 우연이 아니다"], "em": "우연이 아니다", "src": "S5",
         "visual": {"type": "도해", "desc": "점 하나가 한국 지도와 세계 지도로 번지며 여러 점으로 나뉜다", "carries": "사건의 동시다발적 확산", "frame": "전경", "events": 2, "motion": "화면: 줌아웃 / 대상: 점 확산 / 넘김: 컷"}},
        {"id": "c18", "beat": "b3", "d": 9, "kind": "편집", "lines": ["국가기술자격 6건, 토익 2건", "대학 논술과 중·고교 내신 4건까지"], "em": "중·고교 내신 4건", "src": "S5", "label": "2026년 국내 적발 사례",
         "visual": {"type": "도해", "desc": "나란한 3열 바 차트(기술자격·어학·입시/내신)가 차례로 올라온다", "carries": "시험 종류를 가리지 않는 확산", "frame": "중간", "events": 3, "motion": "화면: 고정 / 대상: 3개 막대 상승 / 넘김: 컷"}},
        {"id": "c19", "beat": "b3", "d": 9, "kind": "편집", "lines": ["수능 날에는 전국 1,312개 시험장에", "안경 감별 전담 인력이 배치됐다"], "em": "1,312개 시험장", "src": "S5", "label": "2026년 11월 19일 수능",
         "visual": {"type": "도해", "desc": "한반도 윤곽 안에 1,312개의 파란 점이 촘촘히 박힌다", "carries": "국가 단위 방어 비용의 규모", "frame": "전경", "events": 1, "motion": "화면: 고정 / 대상: 점군 점등 / 넘김: 컷"}},
        {"id": "c20", "beat": "b3", "d": 9, "kind": "편집", "lines": ["바다 건너 영국에서도 한 해 적발의", "44.3%가 통신·스마트 기기였다"], "em": "44.3%", "src": "S6", "label": "영국 Ofqual 2025 여름 통계",
         "visual": {"type": "도해", "desc": "5,025건의 원형 도표 중 2,225건(44.3%) 영역이 파란색으로 분리된다", "carries": "전체 부정행위 중 기기 비중", "frame": "중간", "events": 2, "motion": "화면: 고정 / 대상: 도넛 차트 분할 / 넘김: 컷"}},
        {"id": "c21", "beat": "b3", "d": 9, "kind": "편집", "lines": ["그리고 이틀 뒤 영국의 시험 감독청은", "시험판 전체에 편지를 보냈다"], "em": "시험판 전체에", "src": "S6", "label": "2026년 11월 18일",
         "visual": {"type": "기록", "desc": "영국 GOV.UK 공식 서한 상단 헤더와 날짜(18 November 2026) 클로즈업", "carries": "공식 문서의 실제 존재", "frame": "근접", "events": 1, "motion": "화면: 아래로 천천히 스크롤 / 대상: 문서 / 넘김: 컷"}},
        {"id": "c22", "beat": "b3", "d": 10, "kind": "인용", "lines": ["“우리는 더 이상 감독관에게만", "의존할 수 없다.”"], "em": "감독관에게만 의존할 수 없다", "voice": "인용", "src": "S6", "attribution": "이언 보컴 영국 Ofqual 최고규제책임자, 2026.11.18", "quote_form": "번역", "original": "But we cannot rely on invigilators alone.",
         "visual": {"type": "기록", "desc": "(앞 장면 계속) 서한 2절의 영문 문장 위에 얇은 밑줄이 그어진다", "carries": "원문과 번역의 일치", "frame": "근접", "events": 1, "motion": "화면: 고정 / 대상: 밑줄 드로잉 / 넘김: 컷"}},
        {"id": "c23", "beat": "b3", "d": 9, "kind": "편집", "lines": ["안경에 이어 렌즈와 칩까지 거론되며", "단속은 끝없는 군비경쟁이 됐다"], "em": "끝없는 군비경쟁", "src": "S2",
         "visual": {"type": "도해", "desc": "스마트안경 → 초소형 카메라 → 전파탐지기 → AI 인스펙터가 꼬리를 무는 순환 고리", "carries": "기술과 규제의 추격전", "frame": "중간", "events": 2, "motion": "화면: 고정 / 대상: 고리 회전 / 넘김: 컷"}},
        {"id": "c24", "beat": "b3", "d": 9, "kind": "편집", "lines": ["기기를 막으려 할수록 기기는 작아지고", "시험장은 공항 검색대를 닮아간다"], "em": "공항 검색대", "src": "S4", "label": "금속탐지기·무작위 전화·전수조사",
         "visual": {"type": "실사", "desc": "금속탐지기 게이트를 통과하는 사람들의 어두운 실루엣", "carries": "통제 공간으로 변한 시험장 분위기", "frame": "전경", "events": 1, "motion": "화면: 천천히 줌인 / 대상: 실루엣 / 넘김: 암전", "footage": {"search": ["airport security gate silhouette dark"], "must": "실루엣, 얼굴 식별 불가", "min_len": 9, "stand_in": True}}},

        # b4: 3:54 ~ 5:34 (100s) - 둘째 꺾임 & 개념
        {"id": "c25", "beat": "b4", "d": 3, "kind": "편집", "lines": ["하지만"], "turn": True, "sound": "Distant Tension 진입 (서늘한 현악과 비올라)",
         "visual": {"type": "타이포", "desc": "어두운 화면 한가운데 '하지만' 한 단어", "carries": "", "frame": "전경", "events": 1, "motion": "화면: 고정 / 대상: 없음 / 넘김: 컷"}},
        {"id": "c26", "beat": "b4", "d": 9, "kind": "편집", "lines": ["설령 모든 안경과 카메라를", "완벽히 막아낸다 해도 남는 물음이 있다"], "em": "남는 물음",
         "visual": {"type": "도해", "desc": "단단한 파란 방패가 시험실 네 벽을 감싸지만 그 안의 시험지가 흔들린다", "carries": "보안 성공과 제도 가치의 분리", "frame": "중간", "events": 1, "motion": "화면: 고정 / 대상: 벽 강조 / 넘김: 컷"}},
        {"id": "c27", "beat": "b4", "d": 9, "kind": "편집", "lines": ["우리가 치르는 시험은 원래", "단 하나의 전제 위에 서 있었다"], "em": "단 하나의 전제",
         "visual": {"type": "도해", "desc": "네 벽으로 닫힌 사각형 방 가운데 사람 한 명과 책상 하나", "carries": "고립된 시험 공간의 구조", "frame": "전경", "events": 1, "motion": "화면: 고정 / 대상: 사각형 드로잉 / 넘김: 컷"}},
        {"id": "c28", "beat": "b4", "d": 9, "kind": "편집", "lines": ["‘이 닫힌 방 안에는 지금", "답을 아는 기계가 없다’는 전제"], "em": "답을 아는 기계가 없다",
         "visual": {"type": "도해", "desc": "(앞 장면 계속) 사각형 벽 바깥의 지식 네트워크가 점선으로 차단되어 있다", "carries": "지식 차단이 시험의 조건이었음", "frame": "전경", "events": 1, "motion": "화면: 고정 / 대상: 차단선 점멸 / 넘김: 컷"}},
        {"id": "c29", "beat": "b4", "d": 9, "kind": "편집", "lines": ["머릿속에서 지식을 꺼내", "제한 시간 안에 옮겨 적는 능력"], "em": "제한 시간",
         "visual": {"type": "도해", "desc": "사람 아이콘에서 종이로 이어지는 단방향 화살표와 초시계 눈금", "carries": "전통적 시험이 측정하던 대상", "frame": "중간", "events": 2, "motion": "화면: 고정 / 대상: 초시계 회전 / 넘김: 컷"}},
        {"id": "c30", "beat": "b4", "d": 9, "kind": "편집", "lines": ["그것이 곧 한 사람의 실력이라고", "믿을 수 있었던 시절의 규칙이다"], "em": "믿을 수 있었던 시절",
         "visual": {"type": "도해", "desc": "시험 점수 아이콘과 실력 아이콘이 등호(=)로 연결된다", "carries": "점수=실력이라는 기존 등식", "frame": "중간", "events": 1, "motion": "화면: 고정 / 대상: 등호 생성 / 넘김: 컷"}},
        {"id": "c31", "beat": "b4", "d": 9, "kind": "편집", "lines": ["방 밖의 AI가 0.1초 만에", "그 문제의 정답을 내놓는 순간"], "em": "0.1초",
         "visual": {"type": "도해", "desc": "붉은(#EF4444) 선들이 닫힌 사각형 벽을 뚫고 순식간에 문제지를 채운다", "carries": "정보 장벽의 붕괴", "frame": "전경", "events": 2, "motion": "화면: 고정 / 대상: 붉은 선 관통 / 넘김: 컷"}},
        {"id": "c32", "beat": "b4", "d": 8, "kind": "편집", "lines": ["닫힌 방에서 혼자 푸는 점수는", "더 이상 실력을 보증하지 못한다"], "em": "보증하지 못한다",
         "visual": {"type": "도해", "desc": "점수와 실력 사이의 등호(=) 가운데가 붉은 선으로 끊어진다", "carries": "점수와 실력의 연결고리 단절", "frame": "중간", "events": 1, "motion": "화면: 고정 / 대상: 등호 파단 / 넘김: 컷"}},
        {"id": "c33", "beat": "b4", "d": 8, "kind": "편집", "lines": ["단속의 실패가 아니라", "제도 자체의 유효기간이 다한 현상"], "em": "유효기간",
         "visual": {"type": "도해", "desc": "깨진 모래시계 도형으로 전환", "carries": "수명의 종료를 은유", "frame": "중간", "events": 1, "motion": "화면: 고정 / 대상: 모래 멈춤 / 넘김: 컷"}},
        {"id": "c34", "beat": "b4", "d": 6, "kind": "이름", "lines": ["폐쇄형 시험의 수명"], "em": "폐쇄형 시험의 수명",
         "visual": {"type": "타이포", "desc": "어두운 화면 가운데 크게 뜨는 개념 이름", "carries": "", "frame": "전경", "events": 1, "motion": "화면: 고정 / 대상: 텍스트 페이드인 / 넘김: 컷"}},
        {"id": "c35", "beat": "b4", "d": 12, "kind": "무문장", "lines": [],
         "visual": {"type": "실사", "desc": "빈 책상 위에 놓인 연필과 시험지 위를 스쳐 가는 저녁 그림자", "carries": "시청자가 방금 명명된 개념을 곱씹는 여백", "frame": "중간", "events": 1, "motion": "화면: 아주 느린 줌아웃 / 대상: 그림자 이동 / 넘김: 디졸브", "footage": {"search": ["empty desk pencil shadow classroom"], "must": "인물 없음, 정적", "min_len": 12, "stand_in": True}}},

        # b5: 5:34 ~ 7:14 (100s) - 역사의 거울
        {"id": "c36", "beat": "b5", "d": 8, "kind": "편집", "lines": ["사실 시험은 영원한 제도가 아니라", "특정 시대가 만든 도구였다"], "em": "시대가 만든 도구", "src": "S7",
         "visual": {"type": "기록", "desc": "19세기 과거 시험지 목판화와 20세기 OMR 카드가 좌우에 나란히 놓인다", "carries": "역사적 변천의 대비", "frame": "전경", "events": 1, "motion": "화면: 고정 / 대상: 좌우 분할 / 넘김: 컷"}},
        {"id": "c37", "beat": "b5", "d": 9, "kind": "편집", "lines": ["1,400여 년 전 수나라가 연 과거제는", "집안 대신 글 실력으로 관리를 뽑던 혁신이었다"], "em": "집안 대신", "src": "S7", "label": "이욱연, 2023 / 이윤미, 2015",
         "visual": {"type": "도해", "desc": "'세습' 아이콘이 내려가고 '시험지' 아이콘이 올라가는 시소 도해", "carries": "과거제의 원래 기능(귀족 세습 해체)", "frame": "중간", "events": 2, "motion": "화면: 고정 / 대상: 시소 균형 이동 / 넘김: 컷"}},
        {"id": "c38", "beat": "b5", "d": 9, "kind": "편집", "lines": ["20세기에는 1905년 비네 검사가", "군대와 학교의 대량 선발에 쓰이며"], "em": "대량 선발", "src": "S7", "label": "이윤미(홍익대), 2015",
         "visual": {"type": "도해", "desc": "1845년 보스턴 → 1905년 비네 → 1926년 SAT로 이어지는 연표 선", "carries": "근대 표준화 시험의 계보", "frame": "전경", "events": 2, "motion": "화면: 좌에서 우로 팬 / 대상: 연표 점등 / 넘김: 컷"}},
        {"id": "c39", "beat": "b5", "d": 8, "kind": "편집", "lines": ["모두에게 똑같은 시간과 문제를 주는", "표준화 시험이 완성됐다"], "em": "표준화 시험", "src": "S7",
         "visual": {"type": "도해", "desc": "수백 개의 동일한 격자 칸이 일렬로 정렬되는 공장형 패턴", "carries": "획일성과 표준화의 구조", "frame": "전경", "events": 1, "motion": "화면: 줌아웃 / 대상: 격자 복제 / 넘김: 컷"}},
        {"id": "c40", "beat": "b5", "d": 9, "kind": "편집", "lines": ["인재를 가려내려던 그 제도는", "경쟁이 쌓이자 탈락시키는 도구로 굳어졌다"], "em": "탈락시키는 도구", "src": "S7",
         "visual": {"type": "도해", "desc": "격자 칸 가운데 붉은 선 하나가 그어지며 상하로 갈라진다", "carries": "선발에서 배제로의 변질", "frame": "중간", "events": 1, "motion": "화면: 고정 / 대상: 붉은 컷라인 / 넘김: 컷"}},
        {"id": "c41", "beat": "b5", "d": 9, "kind": "편집", "lines": ["천 년을 넘게 버틴 과거제도", "시대의 조건이 바뀌자 결국 폐지됐다"], "em": "결국 폐지됐다", "src": "S7", "label": "한국 1894년 · 중국 1905년",
         "visual": {"type": "도해", "desc": "연표의 1894·1905 지점에서 오래된 붓글씨 선이 끊어진다", "carries": "과거제의 실제 종료 시점", "frame": "중간", "events": 1, "motion": "화면: 고정 / 대상: 선 소멸 / 넘김: 컷"}},
        {"id": "c42", "beat": "b5", "d": 9, "kind": "편집", "lines": ["교육학자 가드너는 이를", "도제식 평가와 구분되는 형식적 시험이라 불렀다"], "em": "형식적 시험", "src": "S7", "label": "Howard Gardner, 1992",
         "visual": {"type": "도해", "desc": "좌(맥락 없는 객관식 카드) vs 우(현장 도제 모형) 2분할 비교", "carries": "두 평가 모형의 대비", "frame": "전경", "events": 2, "motion": "화면: 고정 / 대상: 좌우 대비 강조 / 넘김: 컷"}},
        {"id": "c43", "beat": "b5", "d": 9, "kind": "편집", "lines": ["삶과 일의 맥락을 떼어낸 시험지는", "정보를 기계가 쥔 시대에 가장 먼저 무너진다"], "em": "가장 먼저 무너진다", "src": "S7",
         "visual": {"type": "도해", "desc": "좌측의 맥락 없는 카드가 금이 가며 조각난다", "carries": "탈맥락 시험의 구조적 취약성", "frame": "중간", "events": 1, "motion": "화면: 고정 / 대상: 카드 균열 / 넘김: 컷"}},
        {"id": "c44", "beat": "b5", "d": 9, "kind": "편집", "lines": ["모든 시스템은 자신을 성립시킨", "조건이 달라지면 한계에 이른다"], "em": "조건이 달라지면", "src": "S7", "label": "이욱연, 2023",
         "visual": {"type": "도해", "desc": "기둥 4개 중 '정보 독점' 기둥 하나가 빠지며 지붕이 기운다", "carries": "전제 붕괴의 필연성", "frame": "중간", "events": 1, "motion": "화면: 고정 / 대상: 구조물 기울어짐 / 넘김: 컷"}},
        {"id": "c45", "beat": "b5", "d": 9, "kind": "편집", "lines": ["그 조건의 변화가 이제", "우리 교실의 책상 위에 도착했다"], "em": "우리 교실",
         "visual": {"type": "실사", "desc": "빛이 드는 빈 교실의 책상 열", "carries": "역사에서 현재 우리 현장의 복귀", "frame": "전경", "events": 1, "motion": "화면: 천천히 전진 / 대상: 없음 / 넘김: 디졸브", "footage": {"search": ["empty classroom desks window light"], "must": "인물 없음, 차분한 톤", "min_len": 9, "stand_in": True}}},
        {"id": "c46", "beat": "b5", "d": 13, "kind": "무문장", "lines": [],
         "visual": {"type": "실사", "desc": "복도 창밖으로 해가 지며 교실이 어두워지는 타임랩스", "carries": "다음 장(증언)으로 넘어가는 시간의 숨 고르기", "frame": "전경", "events": 1, "motion": "화면: 고정 / 대상: 빛 이동 / 넘김: 디졸브", "footage": {"search": ["classroom sunset shadow timelapse"], "must": "어두워지는 톤", "min_len": 13, "stand_in": True}}},

        # b6: 7:14 ~ 8:49 (95s) - 창시자의 일침
        {"id": "c47", "beat": "b6", "d": 9, "kind": "편집", "lines": ["그럼에도 시험에 인생 전체를 거는", "사회에서 균열은 더 깊다"], "em": "인생 전체", "src": "S9", "label": "2026년 11월 19일", "sound": "On the Passing of Time 진입 (피아노 독주, BPM 80)",
         "visual": {"type": "도해", "desc": "하나의 점수 막대 위에 집, 직업, 자격이 모두 매달린 균형추 도해", "carries": "고부담 시험 사회의 압력", "frame": "중간", "events": 1, "motion": "화면: 고정 / 대상: 추 흔들림 / 넘김: 컷"}},
        {"id": "c48", "beat": "b6", "d": 9, "kind": "편집", "lines": ["2026년 11월 19일 수능 날", "법학적성시험 첫 만점자가 의혹 속에 숨졌다"], "em": "의혹 속에 숨졌다", "src": "S9", "label": "연합뉴스, 2026.11.20",
         "visual": {"type": "실사", "desc": "비 내리는 어두운 밤 거리나 빈 가로등 아래 아스팔트", "carries": "사건의 비극적 무게(인물 얼굴 없이)", "frame": "전경", "events": 1, "motion": "화면: 느린 팬 / 대상: 빗방울 반사 / 넘김: 컷", "footage": {"search": ["dark rainy street night asphalt streetlight"], "must": "인물 없음, 어두운 톤", "min_len": 9, "stand_in": True}}},
        {"id": "c49", "beat": "b6", "d": 9, "kind": "편집", "lines": ["단 한 번의 점수가 인간을 가르는 곳에서", "시험은 이미 한계에 닿아 있었다"], "em": "한계에 닿아", "src": "S9",
         "visual": {"type": "도해", "desc": "가느다란 1점 눈금선 위에 쏠린 무게", "carries": "1점 변별력의 비합리성 예고", "frame": "근접", "events": 1, "motion": "화면: 줌인 / 대상: 눈금 진동 / 넘김: 컷"}},
        {"id": "c50", "beat": "b6", "d": 9, "kind": "편집", "lines": ["그리고 나흘 뒤, 33년 전 수능을 설계한", "초대 평가원장이 입을 열었다"], "em": "33년 전 수능을 설계한", "src": "S8", "label": "박도순 초대 한국교육과정평가원장",
         "visual": {"type": "기록", "desc": "한겨레 2026년 11월 23일 자 인터뷰 지면 캡처", "carries": "화자의 권위와 시점", "frame": "중간", "events": 1, "motion": "화면: 천천히 줌인 / 대상: 기사 제목 / 넘김: 컷"}},
        {"id": "c51", "beat": "b6", "d": 10, "kind": "인용", "lines": ["“AI가 물어보면 대답할 수 있는 것을", "시험문제로 내는 게 타당한지 따져봐야 한다.”"], "em": "시험문제로 내는 게 타당한지", "voice": "인용", "src": "S8", "attribution": "박도순 초대 한국교육과정평가원장, 한겨레 2026.11.23", "quote_form": "줄임", "original": "어떤 식으로 시험의 부정을 막느냐 이전에, 인공지능이 물어보면 대답할 수 있는 것을 시험문제로 내는게 타당한지 먼저 따져봐야 한다",
         "visual": {"type": "기록", "desc": "(앞 장면 계속) 인용 대목 텍스트 하이라이트", "carries": "원문의 핵심 질문", "frame": "근접", "events": 1, "motion": "화면: 고정 / 대상: 줄 긋기 / 넘김: 컷"}},
        {"id": "c52", "beat": "b6", "d": 9, "kind": "편집", "lines": ["그는 적어도 20점의 측정오차가 있는 시험이", "1점 차로 당락을 가른다고 짚었다"], "em": "20점의 측정오차", "src": "S8", "compare": True,
         "visual": {"type": "도해", "desc": "넓은 20점 오차 밴드 위에 그어진 가느다란 1점 합격선", "carries": "20점 오차 vs 1점 변별력의 모순", "frame": "중간", "events": 2, "motion": "화면: 고정 / 대상: 오차 밴드 확장 / 넘김: 컷"}},
        {"id": "c53", "beat": "b6", "d": 10, "kind": "인용", "lines": ["“이건 공정하다고 할 수 있을지는 몰라도", "타당성은 전혀 없다.”"], "em": "타당성은 전혀 없다", "voice": "인용", "src": "S8", "attribution": "박도순 초대 한국교육과정평가원장, 한겨레 2026.11.23", "quote_form": "원문", "original": "이건 공정하다고 할 수 있을지는 몰라도 타당성은 전혀 없다",
         "visual": {"type": "도해", "desc": "'공정성'과 '타당성' 두 저울 중 '타당성' 쪽이 비어 기울어진다", "carries": "공정성과 타당성의 분리", "frame": "중간", "events": 1, "motion": "화면: 고정 / 대상: 저울 기울어짐 / 넘김: 컷"}},
        {"id": "c54", "beat": "b6", "d": 10, "kind": "인용", "lines": ["“공정성을 앞세우면, 가위바위보에서", "지는 사람이 떨어진다고 해도 그만이다.”"], "em": "가위바위보", "voice": "인용", "src": "S8", "attribution": "박도순 초대 한국교육과정평가원장, 한겨레 2026.11.23", "quote_form": "원문", "original": "공정성을 앞세우면, 가위바위보에서 지는 사람이 떨어진다고 해도 그만",
         "visual": {"type": "일러스트", "desc": "미니멀한 흰 선으로 그려진 가위·바위·보 기호 세 개", "carries": "내용 없는 형식적 공정성의 비유", "frame": "중간", "events": 1, "motion": "화면: 고정 / 대상: 선 드로잉 / 넘김: 컷"}},
        {"id": "c55", "beat": "b6", "d": 10, "kind": "편집", "lines": ["원래 자격시험으로 설계된 제도가", "한 줄 세우기 기계로 변질된 끝에서"], "em": "한 줄 세우기", "src": "S8",
         "visual": {"type": "도해", "desc": "가로 평면 위 수많은 점들이 세로 한 줄 서열로 압축된다", "carries": "자격시험에서 서열화로의 변질", "frame": "전경", "events": 1, "motion": "화면: 고정 / 대상: 점 정렬 / 넘김: 컷"}},
        {"id": "c56", "beat": "b6", "d": 10, "kind": "편집", "lines": ["AI 안경은 이 낡은 기계를", "가장 먼저 비춘 거울일 뿐이다"], "em": "가장 먼저 비춘 거울",
         "visual": {"type": "도해", "desc": "검은 안경 렌즈 표면 위로 낡은 시험지 격자가 반사되어 비친다", "carries": "AI 안경이 원인이 아니라 거울임", "frame": "근접", "events": 1, "motion": "화면: 미세 줌인 / 대상: 반사광 / 넘김: 디졸브"}},

        # b7: 8:49 ~ 10:00 (71s) - 결말 & 참고자료
        {"id": "c57", "beat": "b7", "d": 9, "kind": "편집", "lines": ["정답이 기계의 손에 놓인 시대", "평가는 이제 다른 질문을 요구한다"], "em": "다른 질문",
         "visual": {"type": "도해", "desc": "객관식 OMR 5개 원이 지워지고 열린 백지 한 장이 남는다", "carries": "정답 고르기에서 과정으로의 전환", "frame": "중간", "events": 1, "motion": "화면: 고정 / 대상: 원 소멸 / 넘김: 컷"}},
        {"id": "c58", "beat": "b7", "d": 9, "kind": "편집", "lines": ["무엇을 외웠는가가 아니라", "무엇을 묻고 검증할 수 있는가"], "em": "묻고 검증할 수 있는가", "src": "S8",
         "visual": {"type": "도해", "desc": "암기 상자 아이콘이 닫히고 질문과 검증의 쌍방향 선이 열린다", "carries": "평가 기준의 이동", "frame": "중간", "events": 2, "motion": "화면: 고정 / 대상: 쌍방향 선 확장 / 넘김: 컷"}},
        {"id": "c59", "beat": "b7", "d": 9, "kind": "편집", "lines": ["그 질문 앞에서 아직 바뀌지 않은 것은", "기술이 아니라 우리의 시험지다"], "em": "우리의 시험지",
         "visual": {"type": "실사", "desc": "처음의 어두운 책상 위 흰 시험지와 검은 안경이 다시 나타난다", "carries": "정리 카드에서 첫 장면으로 복귀", "frame": "근접", "events": 1, "motion": "화면: 고정 / 대상: 조명 어두워짐 / 넘김: 컷", "reuse_note": "c01 세트 재등장"}},
        {"id": "c60", "beat": "b7", "d": 6, "kind": "무문장", "lines": [],
         "visual": {"type": "실사", "desc": "(앞 장면 계속) 문장 없이 안경과 종이 한 장만 6초간 머문다", "carries": "마지막 한 줄 직전의 뜸", "frame": "근접", "events": 1, "motion": "화면: 극히 느린 줌인 / 대상: 없음 / 넘김: 컷", "callback": True}},
        {"id": "c61", "beat": "b7", "d": 10, "kind": "편집", "lines": ["우리가 막아야 할 것은 안경인가", "아니면 이 종이 한 장의 수명인가"], "em": "이 종이 한 장의 수명", "voice": "말걸기",
         "visual": {"type": "실사", "desc": "(앞 장면 계속) 검은 안경이 화면 밖으로 천천히 밀려나고 시험지 한 장만 남는다", "carries": "도구가 아니라 제도 자체가 본질임", "frame": "근접", "events": 1, "motion": "화면: 고정 / 대상: 안경 퇴장 / 넘김: 페이드아웃"}},
        {"id": "c62", "beat": "b7", "d": 28, "kind": "표기", "lines": ["출처: 한국산업인력공단(2026.11.15/20), 박수민 의원실·아주경제(2026.11.18), 영국 Ofqual(2025/2026.11.18), 한겨레 박도순 인터뷰(2026.11.23), 이윤미(2015), 이욱연(2023) | 음악: Kevin MacLeod (CC BY 4.0)"], "sound": "On the Passing of Time 마지막 피아노 음 잦아들며 완전 정적",
         "visual": {"type": "타이포", "desc": "어두운 화면 위 작은 흰 글씨로 출처와 CC BY 4.0 음원 크레딧 표기", "carries": "", "frame": "전경", "events": 1, "motion": "화면: 고정 / 대상: 정적 / 넘김: 페이드아웃"}}
    ]
}

# Total time calculation & auto validation
t = 0
total_edit_chars = 0
edit_cards = 0
errors = []
warnings = []

for c in script["cards"]:
    c["t"] = t
    t += c["d"]
    clen = clean_len(c["lines"])
    raw_len = len("".join(c["lines"]))
    kind = c["kind"]
    if kind == "편집":
        edit_cards += 1
        total_edit_chars += clen
        if not c.get("turn") and clen > 40:
            errors.append(f"{c['id']}: 40자 초과 ({clen}자)")
        elif not c.get("turn") and (clen < 18 or clen > 36):
            warnings.append(f"{c['id']}: 권장 20~35자 범위 밖 ({clen}자)")
        read_floor = raw_len / 7.0 + 2.0
        if c["d"] < read_floor:
            errors.append(f"{c['id']}: 읽기 하한 미달 (d={c['d']}, floor={read_floor:.2f})")
    elif kind == "인용":
        if clen > 70:
            errors.append(f"{c['id']}: 인용 70자 초과 ({clen}자)")
        read_floor = raw_len / 7.0 + 2.0 + 1.5
        if c["d"] < read_floor:
            errors.append(f"{c['id']}: 인용 읽기 하한 미달 (d={c['d']}, floor={read_floor:.2f})")
    if c.get("em"):
        joined = "".join(c["lines"])
        if c["em"] not in joined:
            errors.append(f"{c['id']}: em '{c['em']}'이 lines에 없음")

print(f"Total duration: {t}s ({t//60}m {t%60}s)")
print(f"Total cards: {len(script['cards'])}, Edit cards: {edit_cards}, Total edit chars: {total_edit_chars}")
print(f"Errors: {errors}")
print(f"Warnings: {warnings}")

(OUT_DIR / "대본.json").write_text(json.dumps(script, ensure_ascii=False, indent=2), encoding="utf-8")
