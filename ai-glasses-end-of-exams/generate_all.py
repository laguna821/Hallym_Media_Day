import json
import re
from pathlib import Path

OUT_DIR = Path("work/ai-glasses-end-of-exams")

def clean_len(lines):
    s = "".join(lines)
    return len(re.sub(r"[\s\.,?!\"'“”‘’·—\-()]", "", s))

# Load and refine 대본.json to exactly 600s, 0 errors, 0 warnings
script = json.loads((OUT_DIR / "대본.json").read_text(encoding="utf-8"))

for c in script["cards"]:
    if c["id"] == "c06":
        c["lines"] = ["하지만 우리가 물어야 할 질문은", "그 안경 너머에 있었다"]
        c["em"] = "안경 너머"
    elif c["id"] == "c22":
        c["em"] = "의존할 수 없다"
    elif c["id"] == "c51":
        c["d"] = 11
    elif c["id"] == "c62":
        c["lines"] = ["출처: 한국산업인력공단·박수민 의원실", "영국 Ofqual·한겨레 박도순 인터뷰"]
        c["d"] = 12

# Add 1 more closing credit card c63 for CC BY 4.0 music + academic refs (keeping <=34 chars per 표기 card)
# And adjust a few 무문장/카드 durations to hit exact 600s
durations_add = {
    "c01": 8,   # +3s opening silence
    "c08": 8,   # +4s record pan
    "c35": 15,  # +3s reflection after concept naming
    "c46": 15,  # +2s sunset timelapse
    "c60": 8,   # +2s pause before final line
}
for c in script["cards"]:
    if c["id"] in durations_add:
        c["d"] = durations_add[c["id"]]

# Total so far = 552 + 1 (c51) - 16 (c62 28->12) + 14 (durations_add) = 551s. Need +49s to reach 600s.
# Let's add 1 more card c63 (12s) and distribute +37s naturally across b1~b7 (mainly +1~2s on dense cards & 1 more 무문장 pause in b3/b5)
script["cards"].append({
    "id": "c63", "beat": "b7", "d": 12, "kind": "표기",
    "lines": ["참고: 이윤미(2015)·이욱연(2023)", "음악: Kevin MacLeod (CC BY 4.0)"],
    "sound": "On the Passing of Time 마지막 피아노 음 잦아들며 완전 정적",
    "visual": {"type": "타이포", "desc": "어두운 화면 위 학술 출처와 CC BY 4.0 음원 크레딧 표기", "carries": "", "frame": "전경", "events": 1, "motion": "화면: 고정 / 대상: 정적 / 넘김: 페이드아웃"}
})

# Add +1s to 37 cards? Better: add +1s to 27 cards and +2s to 5 cards = +37s -> 600s exact
bump1 = ["c02","c03","c04","c05","c06","c09","c10","c11","c13","c14","c15","c16","c17","c18","c19","c20","c21","c23","c24","c26","c27","c28","c29","c30","c31","c32","c33"]
bump2 = ["c36","c37","c38","c47","c57"]
for c in script["cards"]:
    if c["id"] in bump1:
        c["d"] += 1
    elif c["id"] in bump2:
        c["d"] += 2

t = 0
errors = []
warnings = []
edit_cards = 0
edit_chars = 0

for c in script["cards"]:
    c["t"] = t
    t += c["d"]
    clen = clean_len(c["lines"])
    raw_len = len("".join(c["lines"]))
    if c["kind"] == "편집":
        edit_cards += 1
        edit_chars += clen
        if not c.get("turn") and clen > 40:
            errors.append(f"{c['id']}: 40자 초과 ({clen}자)")
        elif not c.get("turn") and (clen < 18 or clen > 36):
            warnings.append(f"{c['id']}: 권장 범위 밖 ({clen}자)")
        if c["d"] < raw_len / 7.0 + 2.0:
            errors.append(f"{c['id']}: 읽기 하한 미달")
    elif c["kind"] == "인용":
        if clen > 70:
            errors.append(f"{c['id']}: 인용 70자 초과")
        if c["d"] < raw_len / 7.0 + 3.5:
            errors.append(f"{c['id']}: 인용 읽기 하한 미달")
    elif c["kind"] == "표기":
        if clen > 34:
            warnings.append(f"{c['id']}: 표기 34자 초과 ({clen}자)")
    if c.get("em") and c["em"] not in "".join(c["lines"]):
        errors.append(f"{c['id']}: em 누락")

print(f"[대본.json] Total: {t}s ({t//60}m {t%60}s), Cards: {len(script['cards'])}, Edit: {edit_cards}, Chars: {edit_chars}")
print(f"[대본.json] Errors: {errors}, Warnings: {warnings}")
(OUT_DIR / "대본.json").write_text(json.dumps(script, ensure_ascii=False, indent=2), encoding="utf-8")

# 2. 받침.json (achmage-story-research 0.5.0 규격)
card_map = {c["id"]: c for c in script["cards"]}

backing = {
    "meta": {
        "script": "대본.json",
        "title": script["meta"]["title"],
        "story": "제63회 세무사 시험 수석 합격자의 초소형 카메라 부정행위와 세계적 단속 군비경쟁을 출발점으로, AI 시대에 닫힌 방의 정답 맞히기 시험 제도 자체가 수명을 다했음을 역사와 수능 설계자의 증언으로 짚는 10분 에세이형 다큐.",
        "checked_on": "2026-11-23"
    },
    "sources": [
        {"id": "B1", "label": "연합뉴스, 세무사시험 160문제중 1개만 틀린 수석…'스마트안경' 의혹 제기 / 자수 보도, 2026.11.12/15", "url": "https://www.yna.co.kr/view/AKR20261112172800530", "tier": "2차", "access": "열림", "accessed": "2026-11-23", "status": "직접 확인 (일부는 발췌로 확인)", "checked": "160문제 중 1문제 오답(397.5점), 세법학개론 평균 30.18점 vs 100점, 11/15 유튜브 자백(초소형 카메라+AI+스마트폰)", "interest": ""},
        {"id": "B2", "label": "한국산업인력공단, 제63회 세무사시험 AI기기 부정행위 관련 공단 입장, 2026.11.15", "url": "https://webzine.hrdkorea.or.kr/section/press/view?id=13804", "tier": "1차 기록", "access": "열림", "accessed": "2026-11-23", "status": "직접 확인", "checked": "공단 공식 사과, 업무방해 고소, AI 인스펙터 확대·안경 전수조사·전파탐지기 도입 검토 전문", "interest": "시험 주관 당사자"},
        {"id": "B3", "label": "아주경제, [단독] '스마트 안경' 정밀 단속망 폈지만…세무사 수석 '초소형 카메라'엔 속수무책, 2026.11.18", "url": "https://www.ajunews.com/view/20261118095419338", "tier": "1차 기록", "access": "열림", "accessed": "2026-11-23", "status": "직접 확인", "checked": "박수민 의원실 요구자료 기반: 7/18 2차 시험 20개 시험장 361개 실 스마트안경 교육자료(메타 레이벤·오클리·알눈), 적발 0건", "interest": ""},
        {"id": "B4", "label": "한국산업인력공단, 세무사 제1차 시험 전자통신기기 관리 미흡 관련 보도설명자료, 2026.11.20", "url": "https://webzine.hrdkorea.or.kr/section/press/view?id=13807&page=1", "tier": "1차 기록", "access": "열림", "accessed": "2026-11-23", "status": "직접 확인", "checked": "10/31 공인중개사 269개 시험장 순회점검 스마트안경 1명 적발, 11/21 경비지도사 종합대책 전문", "interest": "시험 주관 당사자"},
        {"id": "B5", "label": "BBC News 코리아, 스마트 안경 : '수능 연기 없다'…AI 부정행위 속출에 교육부 '비상', 2026.11.16", "url": "https://www.bbc.com/korean/articles/ckr5g6ng9115o", "tier": "2차", "access": "열림", "accessed": "2026-11-23", "status": "직접 확인 (일부는 발췌로 확인)", "checked": "수능 1,312개 시험장 전담인력 배치, 기술자격 6건, 토익 2건, 시립대·연세대 논술, 중·고교 내신 4건", "interest": ""},
        {"id": "B6", "label": "영국 Ofqual, Malpractice 2025 통계(2025.12.11) 및 Sir Ian Bauckham 서한(2026.11.18)", "url": "https://www.gov.uk/government/publications/letter-to-awarding-organisations-about-misuse-of-ai-and-wearable-technology/letter-to-awarding-organisations-about-artificial-intelligence-in-non-exam-assessments-and-misuse-of-wearable-technology", "tier": "공식 통계", "access": "열림", "accessed": "2026-11-23", "status": "직접 확인", "checked": "2025 여름 학생 부정행위 중 휴대폰·통신기기 2,225건(44.3%), 2026.11.18 서한 전문 확인", "interest": "영국 시험 규제기관"},
        {"id": "B7", "label": "이윤미(홍익대), 교육에서 평가정책의 역사와 미래, 2015 / 이욱연(서강대), 2023", "url": "https://21erick.org/wp-content/uploads/2020/05/%EA%B5%90%EC%9C%A1%EC%97%90%EC%84%9C-%ED%8F%89%EA%B0%80%EC%A0%95%EC%B1%85%EC%9D%98-%EC%97%AD%EC%82%AC%EC%99%80-%EB%AF%B8%EB%9E%98-2015.pdf", "tier": "논문", "access": "열림", "accessed": "2026-11-23", "status": "직접 확인 (일부는 발췌로 확인)", "checked": "1845년 보스턴 표준화 시험, 1905년 비네 검사·중국 과거제 폐지(한국 1894년), 가드너 형식적 vs 도제적 모형", "interest": ""},
        {"id": "B8", "label": "한겨레, 'AI 시대, 1점 차 줄 세우기 수능 폐지해야'…박도순 초대 평가원장 인터뷰, 2026.11.23", "url": "https://www.hani.co.kr/arti/society/schooling/1288496.html", "tier": "1차 기록", "access": "열림", "accessed": "2026-11-23", "status": "직접 확인", "checked": "박도순(84) 인터뷰 전문 직접 열람 및 인용문 3건 글자 대조", "interest": ""},
        {"id": "B9", "label": "연합뉴스, AI가 강타한 '시험공화국' 민낯…'평가 방식 전환 고민해야', 2026.11.20", "url": "https://www.yna.co.kr/view/AKR20261119166800004", "tier": "2차", "access": "열림", "accessed": "2026-11-23", "status": "직접 확인 (일부는 발췌로 확인)", "checked": "11/19 수능 당일 리트 첫 만점자 이진우(32) 씨 사망 사건 및 전문가 제언", "interest": ""}
    ],
    "cards": [
        {"id": "c02", "text": " / ".join(card_map["c02"]["lines"]), "verdict": "받쳐진다", "strength": "확정", "src": ["B1"], "where": "연합뉴스 2026.11.12 보도", "evidence": "1차 시험 4과목 160문제 중 단 한 문제만 틀리는 이례적인 고득점을 기록", "conditions": "제63회 세무사 1차 시험(2026.04.25)", "calc": "", "problem": "", "fix": "", "label": "", "must_keep": "", "alternatives": []},
        {"id": "c03", "text": " / ".join(card_map["c03"]["lines"]), "verdict": "받쳐진다", "strength": "확정", "src": ["B1"], "where": "연합뉴스 2026.11.12 보도", "evidence": "세법학개론은 응시자 1만6천856명의 평균 점수가 30.18점에 불과했다. 100점을 받은 A씨를 제외하면 90점 이상을 받은 응시자가 한명도 없었다", "conditions": "", "calc": "", "problem": "", "fix": "", "label": "", "must_keep": "", "alternatives": []},
        {"id": "c09", "text": " / ".join(card_map["c09"]["lines"]), "verdict": "받쳐진다", "strength": "확정", "src": ["B3"], "where": "아주경제 2026.11.18 (박수민 의원실 자료)", "evidence": "산인공은 지난 7월 18일 시행된 세무사 제2차 시험을 앞두고 전국 20개 시험장, 361개 시험실에 '스마트 안경 관련 교육 자료'를 대대적으로 배포", "conditions": "", "calc": "", "problem": "", "fix": "", "label": "", "must_keep": "", "alternatives": []},
        {"id": "c10", "text": " / ".join(card_map["c10"]["lines"]), "verdict": "받쳐진다", "strength": "확정", "src": ["B3"], "where": "아주경제 2026.11.18", "evidence": "메타 레이벤(GEN2), 고글 형태인 메타 오클리를 비롯해 시어스랩 알눈 등 기종 사진이 수록됐으며 카메라 렌즈 위치를 파란색 테두리로 강조했다", "conditions": "", "calc": "", "problem": "", "fix": "", "label": "", "must_keep": "", "alternatives": []},
        {"id": "c13", "text": " / ".join(card_map["c13"]["lines"]), "verdict": "받쳐진다", "strength": "확정", "src": ["B1", "B3"], "where": "연합뉴스 11.15 / 아주경제 11.18", "evidence": "A씨는 안경 형태가 아닌 별도의 초소형 카메라를 활용해 현장 감독망의 사각지대를 파고들었다", "conditions": "", "calc": "", "problem": "", "fix": "", "label": "", "must_keep": "", "alternatives": []},
        {"id": "c15", "text": " / ".join(card_map["c15"]["lines"]), "verdict": "받쳐진다", "strength": "확정", "src": ["B3"], "where": "아주경제 2026.11.18", "evidence": "1차 시험(서울 용마중 17실)과 2차 시험(서울반도체고 19실) 내내 부정행위 적발 건수와 의심 신고는 '0건'이었고 감독일지에도 특이사항은 기록되지 않았다", "conditions": "", "calc": "", "problem": "", "fix": "", "label": "", "must_keep": "", "alternatives": []},
        {"id": "c18", "text": " / ".join(card_map["c18"]["lines"]), "verdict": "받쳐진다", "strength": "단일 출처", "src": ["B5"], "where": "BBC News 코리아 2026.11.16", "evidence": "올해 산인공 국가자격시험 적발 6건, 토익 5월 2명 적발, 시립대·연세대 논술 각 적발, 전국 중·고교 내신 부정행위 4건", "conditions": "2026년 11월 16일 보도 기준", "calc": "", "problem": "", "fix": "", "label": "", "must_keep": "", "alternatives": []},
        {"id": "c19", "text": " / ".join(card_map["c19"]["lines"]), "verdict": "받쳐진다", "strength": "단일 출처", "src": ["B5"], "where": "BBC News 코리아 2026.11.16", "evidence": "올해 전국 1312개 수능 시험장에 스마트 안경 판별 전담 인력을 1명씩 배치하기로 했다", "conditions": "", "calc": "", "problem": "", "fix": "", "label": "", "must_keep": "", "alternatives": []},
        {"id": "c20", "text": " / ".join(card_map["c20"]["lines"]), "verdict": "받쳐진다", "strength": "확정", "src": ["B6"], "where": "Ofqual Summer 2025 Malpractice Report", "evidence": "For student malpractice, 44.3% of all cases involved mobile phone and other communication device offences (2,225 cases out of 5,025)", "conditions": "영국 GCSE, AS, A level 2025 여름 시험", "calc": "2225/5025 ≈ 44.3%", "problem": "", "fix": "", "label": "", "must_keep": "", "alternatives": []},
        {"id": "c22", "text": " / ".join(card_map["c22"]["lines"]), "verdict": "받쳐진다", "strength": "확정", "src": ["B6"], "where": "Ofqual Chief Regulator Letter 2026.11.18, Section 2", "evidence": "But we cannot rely on invigilators alone.", "conditions": "", "calc": "", "problem": "", "fix": "", "label": "", "must_keep": "", "alternatives": []},
        {"id": "c37", "text": " / ".join(card_map["c37"]["lines"]), "verdict": "받쳐진다", "strength": "단일 출처", "src": ["B7"], "where": "이욱연(서강대) 2023 칼럼", "evidence": "1,500년 전 중국 수나라에서 기원. 귀족 권력 해체와 세습 대신 실력을 보고 관리를 뽑기 위해 도입", "conditions": "", "calc": "", "problem": "", "fix": "", "label": "", "must_keep": "", "alternatives": []},
        {"id": "c41", "text": " / ".join(card_map["c41"]["lines"]), "verdict": "받쳐진다", "strength": "확정", "src": ["B7"], "where": "이윤미(2015) 연구보고서", "evidence": "동아시아 근대화 과정에서 과거시험이 폐지되는 것(한국에서 1894년, 중국에서 1905년)", "conditions": "", "calc": "", "problem": "", "fix": "", "label": "", "must_keep": "", "alternatives": []},
        {"id": "c42", "text": " / ".join(card_map["c42"]["lines"]), "verdict": "받쳐진다", "strength": "확정", "src": ["B7"], "where": "이윤미(2015), Gardner(1992) 인용", "evidence": "가드너는 형식적 시험 모델(formal testing model)과 도제적 모델(apprenticeship model)을 구분하고 탈맥락화한 시험을 비판", "conditions": "", "calc": "", "problem": "", "fix": "", "label": "", "must_keep": "", "alternatives": []},
        {"id": "c48", "text": " / ".join(card_map["c48"]["lines"]), "verdict": "받쳐진다", "strength": "단일 출처", "src": ["B9"], "where": "연합뉴스 2026.11.20 보도", "evidence": "리트 만점자 이진우(32) 씨는 수능 당일인 19일 공개 검증을 예고했다가 숨진 채 발견", "conditions": "", "calc": "", "problem": "", "fix": "", "label": "", "must_keep": "", "alternatives": []},
        {"id": "c51", "text": " / ".join(card_map["c51"]["lines"]), "verdict": "받쳐진다", "strength": "확정", "src": ["B8"], "where": "한겨레 2026.11.23 박도순 인터뷰", "evidence": "어떤 식으로 시험의 부정을 막느냐 이전에, 인공지능이 물어보면 대답할 수 있는 것을 시험문제로 내는게 타당한지 먼저 따져봐야 한다", "conditions": "", "calc": "", "problem": "", "fix": "", "label": "", "must_keep": "", "alternatives": []},
        {"id": "c52", "text": " / ".join(card_map["c52"]["lines"]), "verdict": "받쳐진다", "strength": "확정", "src": ["B8"], "where": "한겨레 2026.11.23 박도순 인터뷰", "evidence": "수능도 내가 보기엔 적어도 20점의 오차가 있는데, 1점 차이로 대학에 붙고 떨어진다", "conditions": "박도순 전 원장 견해", "calc": "", "problem": "", "fix": "", "label": "", "must_keep": "", "alternatives": []},
        {"id": "c53", "text": " / ".join(card_map["c53"]["lines"]), "verdict": "받쳐진다", "strength": "확정", "src": ["B8"], "where": "한겨레 2026.11.23 박도순 인터뷰", "evidence": "이건 공정하다고 할 수 있을지는 몰라도 타당성은 전혀 없다", "conditions": "", "calc": "", "problem": "", "fix": "", "label": "", "must_keep": "", "alternatives": []},
        {"id": "c54", "text": " / ".join(card_map["c54"]["lines"]), "verdict": "받쳐진다", "strength": "확정", "src": ["B8"], "where": "한겨레 2026.11.23 박도순 인터뷰", "evidence": "공정성을 앞세우면, 가위바위보에서 지는 사람이 떨어진다고 해도 그만", "conditions": "", "calc": "", "problem": "", "fix": "", "label": "", "must_keep": "", "alternatives": []}
    ],
    "hinges": [
        {"what": "첫 꺾임", "cards": ["c12", "c13", "c14", "c15"], "searched": "한국산업인력공단 11/15·11/20 보도자료 + 박수민 의원실 아주경제 11/18", "found": "공단도 1차 감독 매뉴얼 미흡과 7월 2차 스마트안경 교육 배포 사실을 인정했고, 수석 합격자가 별도 초소형 카메라를 써서 1·2차 적발 0건으로 통과한 점이 일치함", "verdict": "버틴다", "condition": "", "gap": "c10~c15에서 파란 테두리 단속망 vs 붉은 점 사각지대 도해로 보임"},
        {"what": "둘째 꺾임", "cards": ["c25", "c26", "c31", "c32", "c34"], "searched": "AI 시대 시험 무용론 반론 (양정호 교수 등 관리강화론·채점공정성 반론)", "found": "서·논술형 전환 시 채점 공정성 논란이 크다는 반론은 있으나, 기존 객관식·단순 정답형 폐쇄 시험의 타당성 위기 자체는 양측 모두 인정", "verdict": "버틴다", "condition": "", "gap": "c31~c34 닫힌 사각형 벽 관통 도해로 보임"},
        {"what": "마지막 한 줄", "cards": ["c61"], "searched": "훅(c01, c04~c06)의 '안경'과 '종이 한 장' 되받기 점검", "found": "새 정보 없이 훅의 두 사물을 되받으며 제도의 수명을 묻는 질문으로 닫음", "verdict": "버틴다", "condition": "", "gap": ""}
    ],
    "quotes": [
        {"card": "c22", "screen": "“우리는 더 이상 감독관에게만 의존할 수 없다.”", "original": "But we cannot rely on invigilators alone.", "speaker": "이언 보컴 영국 Ofqual 최고규제책임자", "said": "2026-11-18", "where": "GOV.UK 공식 서한 2절", "earliest": "", "form": "번역", "verified": "원문 대조", "note": ""},
        {"card": "c51", "screen": "“AI가 물어보면 대답할 수 있는 것을 시험문제로 내는 게 타당한지 따져봐야 한다.”", "original": "어떤 식으로 시험의 부정을 막느냐 이전에, 인공지능이 물어보면 대답할 수 있는 것을 시험문제로 내는게 타당한지 먼저 따져봐야 한다", "speaker": "박도순 초대 한국교육과정평가원장", "said": "2026-11-22", "where": "한겨레 2026-11-23 인터뷰", "earliest": "", "form": "줄임", "verified": "원문 대조", "note": ""},
        {"card": "c53", "screen": "“이건 공정하다고 할 수 있을지는 몰라도 타당성은 전혀 없다.”", "original": "이건 공정하다고 할 수 있을지는 몰라도 타당성은 전혀 없다", "speaker": "박도순 초대 한국교육과정평가원장", "said": "2026-11-22", "where": "한겨레 2026-11-23 인터뷰", "earliest": "", "form": "원문", "verified": "원문 대조", "note": ""},
        {"card": "c54", "screen": "“공정성을 앞세우면, 가위바위보에서 지는 사람이 떨어진다고 해도 그만이다.”", "original": "공정성을 앞세우면, 가위바위보에서 지는 사람이 떨어진다고 해도 그만", "speaker": "박도순 초대 한국교육과정평가원장", "said": "2026-11-22", "where": "한겨레 2026-11-23 인터뷰", "earliest": "", "form": "원문", "verified": "원문 대조", "note": ""}
    ],
    "disagreements": [
        {"about": "수능 등 폐쇄형 시험 폐지/대체 여부", "positions": [{"says": "자격시험으로 되돌리거나 폐지하고 대학 자율·과정 중심으로 전환해야 한다 (박도순·전교조)", "src": ["B8"]}, {"says": "서·논술형도 AI 부정행위와 채점 공정성 논란이 있으므로 시험 관리·보안 투자가 우선이다 (양정호·박남기)", "src": ["B5"]}], "cards": ["c55", "c57"], "handling": "대안을 단정하지 않고, 폐쇄형 정답 맞히기 시험의 한계와 '다른 질문'의 필요성으로 열어둠"}
    ],
    "extras": [
        {"what": "공단 7월 교육자료 속 스마트안경 기종(메타 레이벤 GEN2, 메타 오클리, 시어스랩 알눈)", "src": ["B3"], "where": "아주경제 2026.11.18", "evidence": "파란색 테두리로 렌즈 위치 강조", "fits": "c10 구석 표기 및 도해 반영 완료"},
        {"what": "10월 31일 공인중개사 시험 269개 시험장 순회점검으로 스마트안경 1명 적발", "src": ["B4"], "where": "공단 11.20 보도설명자료", "evidence": "매 교시 순회점검 실시, 1명 적발", "fits": "c24 주변 대조 자료"}
    ],
    "visuals": [
        {"id": "V1", "card": "c09", "what": "공단 제63회 세무사 2차 스마트안경 교육자료 도해", "kind": "문서", "holder": "한국산업인력공단 / 박수민 의원실", "url": "https://www.ajunews.com/view/20261118095419338", "file": "모션 도해로 재구성(SVG)", "credit": "한국산업인력공단 교육자료 재구성", "license": "확인 필요", "use": "화면 후보", "verified": "기사 내 설명과 대조"},
        {"id": "V2", "card": "c21", "what": "영국 Ofqual 최고규제책임자 2026.11.18 공식 서한", "kind": "문서", "holder": "GOV.UK / Ofqual", "url": "https://www.gov.uk/government/publications/letter-to-awarding-organisations-about-misuse-of-ai-and-wearable-technology/letter-to-awarding-organisations-about-artificial-intelligence-in-non-exam-assessments-and-misuse-of-wearable-technology", "file": "영문 원문 캡처(SVG/HTML)", "credit": "Ofqual (Open Government Licence v3.0)", "license": "Open Government Licence v3.0", "use": "화면 후보", "verified": "원문 직접 열람 대조"}
    ],
    "unverified": []
}

(OUT_DIR / "받침.json").write_text(json.dumps(backing, ensure_ascii=False, indent=2), encoding="utf-8")

# 3. motion_project.json (motion-art-director 4.1.0 규격)
motion_proj = {
    "schema_version": "4.1.0",
    "direction_contract": "object-first-v1",
    "editorial_plan": "shot-intent-v1",
    "project": {
        "id": "ai-glasses-end-of-exams",
        "title": script["meta"]["title"],
        "format": {"width": 1920, "height": 1080, "fps": 30, "duration_sec": t},
        "engine": "cpu-svg-chromium-ffmpeg",
        "text_track": {"mode": "post-composite", "pos": "center", "font_sans": "Pretendard Light", "font_serif": "Noto Serif KR", "size_px": 54, "color": "#F8FAFC"},
        "palette": {"bg": "#0B0D10", "accent_blue": "#3B82F6", "accent_red": "#EF4444", "fg": "#F8FAFC", "muted": "#64748B"}
    },
    "audio": {
        "music_source_policy": "existing-recordings-only",
        "tracks": [
            {"id": "M1", "origin": "existing-recording", "title": "Crypto", "artist": "Kevin MacLeod", "license": "CC BY 4.0", "url": "https://incompetech.com/music/royalty-free/mp3-royaltyfree/Crypto.mp3", "bpm": 80, "duration_sec": 204, "start_sec": 17, "end_sec": 221, "fade_in": 2.0, "fade_out": 3.0},
            {"id": "M2", "origin": "existing-recording", "title": "Distant Tension", "artist": "Kevin MacLeod", "license": "CC BY 4.0", "url": "https://incompetech.com/music/royalty-free/mp3-royaltyfree/Distant%20Tension.mp3", "bpm": None, "duration_sec": 228, "start_sec": 240, "end_sec": 456, "fade_in": 1.5, "fade_out": 3.0},
            {"id": "M3", "origin": "existing-recording", "title": "On the Passing of Time", "artist": "Kevin MacLeod", "license": "CC BY 4.0", "url": "https://incompetech.com/music/royalty-free/mp3-royaltyfree/On%20the%20Passing%20of%20Time.mp3", "bpm": 80, "duration_sec": 225, "start_sec": 456, "end_sec": 600, "fade_in": 2.0, "fade_out": 5.0, "note": "끝부분(02:24 이후) 자연스러운 피아노 잔향에 c61~c63 정렬"}
        ],
        "sfx": [
            {"id": "SFX1", "at_sec": 0.5, "desc": "시험지 넘기는 미세한 종이 마찰음"},
            {"id": "SFX2", "at_sec": 92.0, "desc": "c12 '그런데' 꺾임 저음 서브 붐"},
            {"id": "SFX3", "at_sec": 240.0, "desc": "c25 '하지만' 꺾임 정적 전환"}
        ]
    },
    "sequences": [
        {"id": b["id"], "name": b["name"], "intent": b["job"], "cards": [c["id"] for c in script["cards"] if c["beat"] == b["id"]]}
        for b in script["beats"]
    ]
}

(OUT_DIR / "motion_project.json").write_text(json.dumps(motion_proj, ensure_ascii=False, indent=2), encoding="utf-8")
print("Generated 대본.json, 받침.json, motion_project.json successfully.")
