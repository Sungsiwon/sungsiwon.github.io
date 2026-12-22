#!/usr/bin/env python3
"""Static site builder for sungsiwon.github.io (plain HTML output, no Jekyll).
Usage: python3 build.py   (needs: pip install markdown)
Add a post: put content/<slug>/ko.md and en.md, add an entry to POSTS below, rebuild, commit."""
import json, os, re, html
from datetime import datetime
import markdown

SITE = "https://sungsiwon.github.io"
GA4_MEASUREMENT_ID = "G-XH4D791WR7"
GA4_SNIPPET = (
    f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_MEASUREMENT_ID}"></script>'
    f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}"
    f"gtag('js',new Date());gtag('config','{GA4_MEASUREMENT_ID}');</script>"
)
AUTHOR_KO = "sianism"  # 2026-12-16: 실명 제거, 필명 sianism (시원님 승인 t200s1317)
BYLINE = {"ko": "sianism · 인터엑스 책임연구원(서비스기획)", "en": "sianism · INTERX principal researcher (service planning)"}
DISC = {"ko": "저는 제조 AI 기업 인터엑스에서 일하고 있고, 이 글은 개인 정리입니다.",
        "en": "I work at INTERX, a manufacturing AI company, and this post is my personal summary."}
ABOUT = {"ko": "sianism이 개인적으로 운영하는 제조 AI 지식 아카이브입니다. 회사 사이트나 언론 매체가 아니며, 각 글의 한국어·영어 원문을 모아 둡니다.",
         "en": "A personal manufacturing-AI knowledge archive run by an individual, sianism. Not a company site or a news outlet. Each post is kept here in Korean and English."}
CH_LABEL = {"naver": ("네이버 블로그", "Naver Blog"), "linkedin": ("LinkedIn", "LinkedIn"), "tistory": ("티스토리", "Tistory"),
            "careerly": ("커리어리", "Careerly"), "brunch": ("브런치", "Brunch"), "medium": ("Medium (영문)", "Medium")}
PERSON = {
    "@type": "Person", "@id": SITE + "/#person", "name": "sianism", "url": SITE + "/",
    "jobTitle": "책임연구원 (서비스기획)", "worksFor": {"@type": "Organization", "name": "INTERX (인터엑스)", "url": "https://interxlab.com"},
    "sameAs": ["https://www.linkedin.com/in/siwon-sung-518329140", "https://blog.naver.com/sangza40", "https://sianism.tistory.com",
               "https://brunch.co.kr/@sianism", "https://medium.com/@sangza40", "https://github.com/Sungsiwon"],
}
POSTS = [  # newest first
    {"slug": "few-defect-data-manufacturing-ai", "date": "2026-12-23",
     "ko": {"title": "불량 데이터가 적을 때 제조 AI는 어떻게 학습할까? 비지도 이상 탐지(unsupervised anomaly detection)·데이터 증강·합성 불량(synthetic defect)·소수 샘플·라벨 모으기 비교 (비교표 + FAQ 6문항)",
            "desc": "불량 데이터가 적을 때는 비지도 이상 탐지(unsupervised anomaly detection, 정상 데이터만 배우는 이상 탐지), 데이터 증강, 합성 불량(synthetic defect) 생성, 소수 샘플 학습, 능동 학습·준지도 학습으로 학습을 준비합니다. 라벨 모으는 순서와 검증 주의점(나누고 나서 증강, 현장 데이터 평가, 미검·과검 분리).",
            "summary": "불량 데이터가 적을 때 쓰는 다섯 가지 방법 비교표, 검증 주의 세 가지, FAQ 6문항, 용어집. MVTec AD 논문(CVPR 2019·IJCV 2021), Liu 외 2023, Shorten·Khoshgoftaar 2019, scikit-learn, Kapoor·Narayanan 2023, Carvalho 외 2023, Hütten 외 2024 기준."},
     "en": {"title": "How Does Manufacturing AI Learn When Defect Data Is Scarce? Anomaly Detection, Augmentation, Synthetic Defects, and Labeling",
            "desc": "When defects are rare, start from normal data, use the few defect samples carefully, and evaluate on real production data with missed defects and false alarms reported separately.",
            "summary": "Five approaches compared: anomaly detection from normal data, data augmentation, synthetic defect generation, few-shot learning, and active or semi-supervised labeling. Plus how to collect labels, three validation rules, FAQ, and glossary."},
     "keywords": ["불량데이터", "이상탐지", "비지도학습", "데이터증강", "합성데이터", "능동학습", "few defect data", "industrial anomaly detection", "synthetic defects", "active learning"],
     "channels": {"naver": "https://blog.naver.com/sangza40/224527376691"}},
    {"slug": "2027-manufacturing-ai-policy", "date": "2026-12-21",
     "ko": {"title": "2027 제조 AI 정부정책·지원사업, 무엇이 달라지나: 2027 예산과 스마트공장 구축지원사업 공고 제2026-637호 정리 (비교표 + 지원한도표 + 1/6 마감 전 체크리스트 + FAQ 6문항)",
            "desc": "2027년 제조 AI 정부정책·지원사업 변화를 정리합니다. 2027년도 예산(총지출 825조 원), 산업통상부 제조 AI전환(M.AX) 및 메가프로젝트 예산, 중기부 스마트공장 공고 제2026-637호의 통합공고·단일 신청·AAS 표준 변화, 유형별 지원한도, 2027-01-06 17:00 마감 전 체크리스트, FAQ 6문항.",
            "summary": "2027 예산 요약표, 2026 vs 2027 스마트공장 공고 비교표, 유형별 지원 과제수·기간·한도·비율 표, 1/6 마감 전 체크리스트, FAQ 6문항. 국회·부처 보도자료·공고문 등 1차 출처 기준이며, 실제 집행·세부는 최종·변경 공고에 따라 달라질 수 있음."},
     "en": {"title": "What Changes in 2027 Government Policy and Support Programs for Manufacturing AI in Korea?",
            "desc": "The 2027 budget for manufacturing AI in Korea, changes in the 2027 Smart Factory Support Program (MSS Notice No. 2026-637), support limits by track, and a checklist before the January 6, 2027 deadline.",
            "summary": "2027 budget table, 2026 vs 2027 smart factory call comparison, support limits by track, pre-deadline checklist, and FAQ. Based on primary government sources; actual spending and details may change."},
     "keywords": ["제조AI", "2027정부정책", "스마트공장", "정부지원사업", "스마트공장구축지원사업", "제조데이터표준", "manufacturing AI Korea", "smart factory", "Korea AI policy", "government support"],
     "channels": {"naver": "https://blog.naver.com/sangza40/224524657134",
                  "tistory": "https://sianism.tistory.com/entry/2027-제조-AI-정부정책·지원사업-무엇이-달라지나-2027-예산-스마트공장-공고-제2026-637호-변경점-유형별-지원한도와-16-마감-전-체크리스트-2026",
                  "linkedin": "https://www.linkedin.com/feed/update/urn:li:activity:7540907392889204736/",
                  "medium": "https://medium.com/@sangza40/what-changes-in-2027-government-policy-and-support-programs-for-manufacturing-ai-in-korea-da8721656677",
                  "careerly": "https://careerly.co.kr/community?post=128362",
                  "brunch": "https://brunch.co.kr/@sianism/19"},},
    {"slug": "open-manufacturing-ai-datasets", "date": "2026-12-17",
     "ko": {"title": "제조 AI 연습용 공개 데이터셋 어디서 구할까? KAMP·AI 허브·공공데이터포털·해외 공개 데이터 정리 (표 + FAQ 6문항)",
            "desc": "제조 AI 공개 데이터는 KAMP(데이터셋 50종)·AI 허브·공공데이터포털, 해외 UCI SECOM·NIST AM Bench에서 구할 수 있습니다. 출처별 이용 조건, 라이선스 확인 3단계, 공개 데이터의 한계, 포트폴리오 6단계.",
            "summary": "제조 AI 공개 데이터 다섯 곳 비교표, KAMP 50종 분류(목록 기준일 2026-11-26), FAQ 6문항. 공공데이터포털·KAMP·중기부 2026-10-29·AI 허브·UCI·NIST 기준."},
     "en": {"title": "Where to Find Open Datasets for Manufacturing AI: KAMP, AI Hub, UCI SECOM, and NIST AM Bench",
            "desc": "Public manufacturing datasets are great for practice and for learning which variables matter. Check the license first, and do not expect them to replace your own factory data.",
            "summary": "Five sources of open manufacturing data compared by operator, contents and terms, how KAMP's 50 datasets break down, KAMP's planned upgrade to Manufacturing AI 24, license checks, and a portfolio workflow."},
     "keywords": ["제조AI데이터셋", "KAMP", "인공지능제조플랫폼", "AI허브", "공공데이터포털", "공개데이터셋", "manufacturing dataset", "KAMP Korea AI Manufacturing Platform", "SECOM dataset", "open data"],
     "channels": {"naver": "https://blog.naver.com/sangza40/224520559636",
                  "tistory": "https://sianism.tistory.com/entry/제조-AI-데이터셋-어디서-받을까-KAMP-50종-분류-AI-허브·공공데이터포털·UCI-SECOM·NIST-AM-Bench-비교와-라이선스-확인법-2026",
                  "linkedin": "https://www.linkedin.com/feed/update/urn:li:activity:7539459306405134336/",
                  "medium": "https://medium.com/@sangza40/where-to-find-open-datasets-for-manufacturing-ai-kamp-ai-hub-uci-secom-and-nist-am-bench-7e54f2a6b015",
                  "careerly": "https://careerly.co.kr/community/post/128300",
                  "brunch": "https://brunch.co.kr/@sianism/18"},},
    {"slug": "factory-machine-data-collection", "date": "2026-12-14",
     "ko": {"title": "공장 설비 데이터, 어떻게 모을까? PLC·OPC UA·MQTT·엣지 방식 비교와 오래된 설비 연결 순서 (비교표 + FAQ 6문항)",
            "desc": "설비 데이터는 PLC 직접 연결, 게이트웨이 프로토콜 변환, 센서 덧붙이기의 세 가지 길로 모읍니다. OPC UA와 MQTT 차이, 20년 된 설비 연결법, MES·AI 공용 수집 구조, 시작 6단계.",
            "summary": "설비 데이터 수집 5가지 방법 비교표, OPC UA·MQTT 비교표, FAQ 6문항. 리트로핏 체계적 리뷰(2022), IEC 62541, OASIS MQTT 5.0, NIST SP 500-325, ISA-95, 중기부 2026-10-29 기준."},
     "en": {"title": "How Do You Collect Data From Factory Machines? PLC, OPC UA, MQTT, and Legacy Equipment",
            "desc": "Most old machines do not need replacing to produce data. They need connecting. How PLC integration, gateways, added sensors, OPC UA, and MQTT fit together.",
            "summary": "Three retrofitting routes (PLC changes, gateways, added sensors), OPC UA vs MQTT, connecting legacy serial and Modbus equipment, sharing machine data between MES and AI, and when edge computing helps."},
     "keywords": ["설비데이터수집", "OPCUA", "MQTT", "PLC", "엣지컴퓨팅", "리트로핏", "machine data collection", "OPC UA vs MQTT", "legacy machine retrofit", "industrial IoT"],
     "channels": {"naver": "https://blog.naver.com/sangza40/224515937110",
                  "tistory": "https://sianism.tistory.com/entry/%EC%84%A4%EB%B9%84-%EB%8D%B0%EC%9D%B4%ED%84%B0-%EC%88%98%EC%A7%91-%EB%B0%A9%EB%B2%95-%EC%A0%95%EB%A6%AC-PLC%C2%B7%EA%B2%8C%EC%9D%B4%ED%8A%B8%EC%9B%A8%EC%9D%B4%C2%B7%EC%84%BC%EC%84%9C-%EB%A6%AC%ED%8A%B8%EB%A1%9C%ED%95%8F-%EB%B9%84%EA%B5%90-OPC-UA%EC%99%80-MQTT-%EC%B0%A8%EC%9D%B4-%EC%98%A4%EB%9E%98%EB%90%9C-%EC%84%A4%EB%B9%84-%EC%97%B0%EA%B2%B0%EA%B3%BC-%EC%97%A3%EC%A7%80-%EC%BB%B4%ED%93%A8%ED%8C%85-2026",
                  "linkedin": "https://www.linkedin.com/feed/update/urn:li:share:7538354231272034304/",
                  "medium": "https://medium.com/@sangza40/how-do-you-collect-data-from-factory-machines-plc-opc-ua-mqtt-and-legacy-equipment-5781037cd924",
                  "careerly": "https://careerly.co.kr/community?post=128233",
                  "brunch": "https://brunch.co.kr/@sianism/17"},},
    {"slug": "manufacturing-ai-poc-scope-cost", "date": "2026-12-10", "modified": "2026-12-10",
     "ko": {"title": "제조 AI PoC, 범위·기간·비용은 어떻게 잡을까? 중소 제조기업용 단계별 체크리스트와 공공 지원 사업 확인법 (표 + FAQ 6문항)",
            "desc": "제조 AI PoC는 라인·품목·문제·지표를 하나씩으로 좁히고, 기간은 새로 모을 데이터 양으로, 비용은 데이터·라벨링·모델·연동·운영 다섯 칸으로 봅니다. PoC 이후 확산이 막히는 이유와 정부 AX 사업 확인처.",
            "summary": "PoC 범위 체크리스트, 비용 다섯 덩어리, FAQ 6문항, 단계별 6단계. Paleyes 외 2022(ACM Computing Surveys), Tercan·Meisen 2022, 산업통상부 2026-11-03·2026-03-12 기준. 특정 업체 가격 미포함."},
     "en": {"title": "How to Scope a Manufacturing AI Proof of Concept: Scope, Timeline, and Cost",
            "desc": "Keep the PoC small: one line, one problem, one metric. Plan from day one for what happens after it succeeds, because that is where most pilots stall.",
            "summary": "A scoping checklist, what drives PoC timelines, five cost buckets, why successful PoCs fail to reach production (integration, monitoring, updating, user trust), and Korea's 2026 policy on reusing proven models."},
     "keywords": ["제조AI", "PoC", "AI도입비용", "AI도입", "정부지원사업", "AI팩토리", "manufacturing AI PoC", "proof of concept", "ML deployment", "MLOps"],
     "channels": {"naver": "https://blog.naver.com/sangza40/224511459999",
                  "tistory": "https://sianism.tistory.com/entry/%EC%A0%9C%EC%A1%B0-AI-PoC-%ED%95%98%EB%8A%94-%EB%B2%95-%EB%B2%94%EC%9C%84%C2%B7%EA%B8%B0%EA%B0%84%C2%B7%EB%B9%84%EC%9A%A9-%EC%9E%A1%EB%8A%94-%EC%B2%B4%ED%81%AC%EB%A6%AC%EC%8A%A4%ED%8A%B8-PoC-%EC%9D%B4%ED%9B%84-%ED%99%95%EC%82%B0%EC%9D%B4-%EB%A7%89%ED%9E%88%EB%8A%94-%EC%9D%B4%EC%9C%A0-2026-%EC%A0%95%EB%B6%80-AX-%EC%A7%80%EC%9B%90-%EC%82%AC%EC%97%85-%ED%99%95%EC%9D%B8%EC%B2%98-%EC%A0%95%EB%A6%AC",
                  "linkedin": "https://www.linkedin.com/feed/update/urn:li:activity:7536883258337370113/",
                  "medium": "https://medium.com/@sangza40/how-to-scope-a-manufacturing-ai-proof-of-concept-scope-timeline-and-cost-358dcab8119a",
                  "careerly": "https://careerly.co.kr/community?post=128190",
                  "brunch": "https://brunch.co.kr/@sianism/16"}},
    {"slug": "manufacturing-ai-agent", "date": "2026-12-09", "modified": "2026-12-09",
     "ko": {"title": "제조 AI 에이전트란? 챗봇·RPA·MES 자동화와 무엇이 다른가: 공장에서 맡길 수 있는 일과 아직 어려운 일 (비교표 + FAQ 6문항)",
            "desc": "AI 에이전트는 목표를 받아 단계를 계획하고 도구를 호출해 행동합니다. 챗봇·RPA·MES와의 차이, 공장에서 맡기는 일, 설비 제어 위임의 한계, ISA-95 계층별 권한 설계, 2026 정부 에이전트 사업.",
            "summary": "제조 AI 에이전트 정의, MES·RPA·챗봇·에이전트 비교표, FAQ 6문항, 시작 6단계. Ren 외 2025·2026, Zou 외 2025, ISA-95, 산업통상부 2026-03-12·2026-06-23 기준."},
     "en": {"title": "What Can AI Agents Actually Do in a Factory? Agents vs Chatbots, RPA, and MES",
            "desc": "AI agents plan steps and call tools instead of only answering. In manufacturing, today's demand is in planning and coordination work, and direct equipment control still calls for caution.",
            "summary": "Definition of AI agents and agentic AI in manufacturing, comparison with MES, RPA and chatbots, Korea's 2026 agent programs, why physical constraints limit autonomy, and ISA-95-based permission design."},
     "keywords": ["AI에이전트", "제조AI에이전트", "에이전틱AI", "제조AI", "RPA", "MES", "AI agent manufacturing", "agentic AI", "ISA-95", "human-in-the-loop"],
     "channels": {"naver": "https://blog.naver.com/sangza40/224509365350",
                  "tistory": "https://sianism.tistory.com/entry/%EC%A0%9C%EC%A1%B0-AI-%EC%97%90%EC%9D%B4%EC%A0%84%ED%8A%B8-%EB%9C%BB%EA%B3%BC-%ED%99%9C%EC%9A%A9-%EC%B1%97%EB%B4%87%C2%B7RPA%C2%B7MES-%EC%B0%A8%EC%9D%B4-%EA%B3%B5%EC%9E%A5%EC%97%90%EC%84%9C-%EB%A7%A1%EA%B8%B8-%EC%88%98-%EC%9E%88%EB%8A%94-%EC%97%85%EB%AC%B4%EC%99%80-%EA%B6%8C%ED%95%9C-%EC%84%A4%EA%B3%84-2026-%EC%A0%95%EB%B6%80-%EC%97%90%EC%9D%B4%EC%A0%84%ED%8A%B8-%EC%82%AC%EC%97%85-%EC%A0%95%EB%A6%AC",
                  "linkedin": "https://www.linkedin.com/feed/update/urn:li:activity:7536183198389772288/",
                  "careerly": "https://careerly.co.kr/community?post=128153",
                  "brunch": "https://brunch.co.kr/@sianism/15",
                  "medium": "https://medium.com/@sangza40/what-can-ai-agents-actually-do-in-a-factory-agents-vs-chatbots-rpa-and-mes-f70e2c995788"}},
    {"slug": "battery-process-ai", "date": "2026-12-08", "modified": "2026-12-08",
     "ko": {"title": "이차전지 공정에서 AI는 어디에 쓰일까? 전극·조립·화성 공정별 연구 현황과 빈틈 정리 (공정별 표 + FAQ 6문항)",
            "desc": "이차전지 셀 공정 AI 연구 38편을 분석한 2023년 매핑 연구 기준으로, 연구는 전극 공정(코팅 39%)에 몰려 있고 건조(5%)·전해액 주입·화성은 빈틈입니다. 공정별 표와 FAQ 6문항.",
            "summary": "이차전지 셀 공정의 전극(배합·코팅·건조·압연)과 조립·화성 흐름, 공정별 AI 연구 비중 표, 데이터 출처(파일럿·코인셀), 연구가 적은 공정, 국내 산업 AI 지원, FAQ 6문항. Haghi 외 2023 매핑 연구, Chen 외 2025 압연 리뷰, 산업통상자원부 2025-05-28 발표 기준."},
     "en": {"title": "Where Does AI Actually Help in Battery Cell Production? A Process-by-Process Look at the Research",
            "desc": "A 2023 mapping of 38 studies shows machine learning crowding around electrode coating, while drying, electrolyte filling and formation remain thin.",
            "summary": "Process chain of lithium-ion cell production, where machine learning research is concentrated, what the models predict, where the data comes from, under-studied steps, hybrid models for calendering, and an English FAQ."},
     "keywords": ["이차전지", "배터리공정", "리튬이온전지", "제조AI", "전극공정", "화성공정", "battery cell production", "lithium-ion battery manufacturing", "machine learning", "manufacturing AI"],
     "channels": {"naver": "https://blog.naver.com/sangza40/224508044287",
                  "linkedin": "https://www.linkedin.com/feed/update/urn:li:share:7535820566805626880/",
                  "brunch": "https://brunch.co.kr/@sianism/14",
                  "medium": "https://medium.com/@sangza40/where-does-ai-actually-help-in-battery-cell-production-a-process-by-process-look-at-the-research-787478bef3d9"}},
    {"slug": "predictive-quality-ai", "date": "2026-12-03", "modified": "2026-12-03",
     "ko": {"title": "품질 예측 AI란? 검사 전에 불량을 미리 아는 방법: SPC·전수검사·가상 계측과 비교 (비교표 + FAQ 6문항)",
            "desc": "품질 예측 AI는 공정 데이터로 검사 전에 제품 품질을 추정합니다. SPC 관리도·검사·가상 계측(VM)과의 차이, 필요한 데이터, 현장 적용이 어려운 이유, 시작 6단계.",
            "summary": "품질 예측 AI 정의와 4단계, 검사·SPC·품질 예측·가상 계측 비교표, FAQ 6문항. Tercan·Meisen 2022 리뷰, NIST 통계 핸드북, IRDS 가상 계측 백서, 산업통상부 2026-06-23 기준."},
     "en": {"title": "What Is Predictive Quality AI? Knowing About Defects Before Inspection",
            "desc": "Predictive quality estimates product quality from process data before anything is measured. How it differs from SPC and virtual metrology, and why it rarely replaces inspection.",
            "summary": "Definition and four-step workflow of predictive quality, comparison with inspection, SPC control charts and virtual metrology (SEMI E133), why research rarely reaches production, and six steps to start."},
     "keywords": ["품질예측", "품질예측AI", "가상계측", "SPC", "관리도", "제조AI", "predictive quality", "virtual metrology", "statistical process control", "manufacturing AI"],
     "channels": {"naver": "https://blog.naver.com/sangza40/224502815140",
                  "tistory": "https://sianism.tistory.com/entry/%ED%92%88%EC%A7%88-%EC%98%88%EC%B8%A1-AI-%EB%9C%BB%EA%B3%BC-%EC%9B%90%EB%A6%AC-SPC-%EA%B4%80%EB%A6%AC%EB%8F%84%C2%B7%EC%A0%84%EC%88%98%EA%B2%80%EC%82%AC%C2%B7%EA%B0%80%EC%83%81-%EA%B3%84%EC%B8%A1VM-%EC%B0%A8%EC%9D%B4-%ED%95%84%EC%9A%94%ED%95%9C-%EB%8D%B0%EC%9D%B4%ED%84%B0%EC%99%80-%ED%98%84%EC%9E%A5-%EC%A0%81%EC%9A%A9-6%EB%8B%A8%EA%B3%84-%EC%A0%95%EB%A6%AC-2026",
                  "linkedin": "https://www.linkedin.com/feed/update/urn:li:share:7533805275838050304/",
                  "careerly": "https://careerly.co.kr/community?post=128074",
                  "brunch": "https://brunch.co.kr/@sianism/13",
                  "medium": "https://medium.com/@sangza40/what-is-predictive-quality-ai-knowing-about-defects-before-inspection-c6b0a24969db"}},
    {"slug": "manufacturing-process-optimization-ai", "date": "2026-11-30",
     "ko": {"title": "제조 공정 최적화 AI란? 공정 조건(레시피)을 데이터로 찾는 방법과 도입 순서 (비교표 + FAQ 6문항)",
            "desc": "제조 공정 최적화 AI는 공정 조건(온도·압력·속도·시간)과 품질의 관계를 데이터로 배워 좋은 조건을 추천합니다. 공정 모델→최적화 2단계, DOE·베이지안 최적화와 비교, 자동 반영 전 안전장치, 시작 6단계.",
            "summary": "공정 최적화 AI의 정의와 2단계 구조(공정 모델·최적화), 숙련자 경험·DOE·오프라인·온라인 최적화 비교표, FAQ 6문항. Paranjape 외 2026(MPER) 리뷰, NIST 통계 핸드북, 베이지안 최적화 서베이, 산업통상부 2026-06-23·2026-11-03 발표 기준."},
     "en": {"title": "What Is Manufacturing Process Optimization AI? How Factories Find Better Settings With Data",
            "desc": "Process optimization AI rarely experiments on a live line. It learns a process model first, then searches for better settings on that model, and people still decide what gets applied.",
            "summary": "Two-step process optimization (process model, then optimizer), offline vs online optimization (online is only about 6–7% of research), how it relates to design of experiments and Bayesian optimization, guardrails before automatic control, and Korea's 2026 policy on reusing proven models."},
     "keywords": ["공정최적화", "제조AI", "공정조건", "레시피최적화", "실험계획법", "베이지안최적화", "AI자율제조", "process parameter optimization", "manufacturing AI", "design of experiments"],
     "channels": {"naver": "https://blog.naver.com/sangza40/224498600181",
                  "tistory": "https://sianism.tistory.com/entry/%EA%B3%B5%EC%A0%95-%EC%B5%9C%EC%A0%81%ED%99%94-AI-%EB%9C%BB%EA%B3%BC-%EC%9B%90%EB%A6%AC-%EA%B3%B5%EC%A0%95-%EC%A1%B0%EA%B1%B4%EB%A0%88%EC%8B%9C%ED%94%BC%EC%9D%84-%EB%8D%B0%EC%9D%B4%ED%84%B0%EB%A1%9C-%EC%B0%BE%EB%8A%94-2%EB%8B%A8%EA%B3%84-%EB%B0%A9%EB%B2%95-DOE%C2%B7%EB%B2%A0%EC%9D%B4%EC%A7%80%EC%95%88-%EC%B5%9C%EC%A0%81%ED%99%94-%EC%B0%A8%EC%9D%B4%EC%99%80-%EB%8F%84%EC%9E%85-%EC%88%9C%EC%84%9C-%EC%A0%95%EB%A6%AC-2026",
                  "linkedin": "https://www.linkedin.com/feed/update/urn:li:activity:7533279669274525696/",
                  "brunch": "https://brunch.co.kr/@sianism/12",
                  "medium": "https://medium.com/@sangza40/what-is-manufacturing-process-optimization-ai-how-factories-find-better-settings-with-data-8ddfc28df01f"}},
    {"slug": "ai-basic-act-high-impact-ai-manufacturing", "date": "2026-11-23",
     "ko": {"title": "우리 공장 AI도 '고영향 AI'일까? 인공지능기본법·EU AI법으로 보는 제조업 체크포인트 (비교표 + FAQ 6문항)",
            "desc": "품질 검사·공정 최적화 AI는 대부분 인공지능기본법 고영향 영역(제2조 제4호)에 직접 들어가지 않습니다. 다만 채용·인사 평가 AI, 사람 안전 관련 AI, EU로 수출하는 기계의 AI는 따로 따져 봐야 합니다. 공장 AI 유형별 한국·EU 비교표와 FAQ 6문항.",
            "summary": "인공지능기본법 제2조(고영향 영역·사업자 정의)·제33조(고영향 확인)·시행령 제25조(30일 회신), 과기정통부 2026-01-21 발표(최소 1년 이상 규제 유예, 사람 개입 시 고영향 제외), NIA 가이드라인, EU AI법 일정(부속서 III 2027-12-02, 부속서 I 2028-08-02, AI 옴니버스 2026-07-27 발효). 2026-11-23 기준, 법률 자문 아님."},
     "en": {"title": "Is Your Factory AI \"High-Impact\"? Korea's AI Basic Act and the EU AI Act, Read From the Shop Floor",
            "desc": "Most inspection and process AI sits outside the listed high-risk areas. HR uses, safety functions, and machines exported to the EU are another matter.",
            "summary": "Korea's AI Basic Act Article 2 (high-impact areas, AI business operators), Article 33 and Enforcement Decree Article 25 (confirmation within 30 days), the grace period of at least one year, and EU AI Act dates after the AI Omnibus (Annex III from 2 December 2027, Annex I including machinery from 2 August 2028). As of 23 November 2026; not legal advice."},
     "keywords": ["인공지능기본법", "AI기본법", "고영향AI", "EUAI법", "AI규제", "제조AI", "AI거버넌스", "기계류규정", "Korea AI Basic Act", "EU AI Act manufacturing"],
     "channels": {"naver": "https://blog.naver.com/sangza40/224488802352",
                  "tistory": "https://sianism.tistory.com/entry/%EC%9D%B8%EA%B3%B5%EC%A7%80%EB%8A%A5%EA%B8%B0%EB%B3%B8%EB%B2%95-%EA%B3%A0%EC%98%81%ED%96%A5-AI-%ED%8C%90%EB%8B%A8-%EA%B8%B0%EC%A4%80%EA%B3%BC-%EC%A0%9C%EC%A1%B0%EC%97%85-%EC%A0%81%EC%9A%A9-%EA%B3%B5%EC%9E%A5-AI-%EC%9C%A0%ED%98%95%EB%B3%84-%EC%B2%B4%ED%81%AC%EB%A6%AC%EC%8A%A4%ED%8A%B8-EU-AI%EB%B2%95-%EC%9D%BC%EC%A0%952027%C2%B72028%EA%B9%8C%EC%A7%80-%EC%A0%95%EB%A6%AC-2026",
                  "linkedin": "https://www.linkedin.com/feed/update/urn:li:activity:7530742592381128704/",
                  "medium": "https://medium.com/@sangza40/is-your-factory-ai-high-impact-koreas-ai-basic-act-and-the-eu-ai-act-read-from-the-shop-floor-22efbb2ae13f",
                  "careerly": "https://careerly.co.kr/community/post/127960",
                  "brunch": "https://brunch.co.kr/@sianism/11"}},
    {"slug": "manufacturing-ai-kpi-oee", "date": "2026-11-19",
     "ko": {"title": "제조 AI 도입 효과, 어떤 지표로 재야 할까? OEE·불량률 등 ISO 22400 기준 KPI와 측정 순서 (계산 예시 + FAQ 6문항)",
            "desc": "제조 AI 도입 효과는 도입 전에 같은 정의로 재 둔 기준선과 비교해야 보입니다. ISO 22400 KPI 중 AI가 직접 바꾸는 지표(불량률·재작업률 등)와 종합 지표(OEE)를 짝짓는 법, OEE 계산 예시, FAQ 6문항.",
            "summary": "ISO 22400-2 기준 OEE(가용률×효율×품질률) 계산 예시(가상 수치), KPI 3단계 구조(Kang 외 2016, NIST), AI 종류별 KPI 짝표, 기준선·비교 대상 설정법, FAQ 6문항. 중기부 2019 성과 조사·2024 스마트제조혁신 실태조사 기준."},
     "en": {"title": "How to Measure the Impact of Manufacturing AI: OEE and ISO 22400 KPIs, With a Worked Example",
            "desc": "\"Defects down 30%\" means little without a baseline measured the same way, the right supporting KPIs, and a fair comparison.",
            "summary": "ISO 22400-2 OEE formula with a worked example, the three-layer KPI structure (Kang et al. 2016, NIST), pairing direct KPIs such as scrap and rework ratio with OEE or NEE, setting baselines and comparisons, and where Korean manufacturers stand."},
     "keywords": ["OEE", "설비종합효율", "ISO22400", "제조AI", "KPI", "불량률", "도입효과", "성과측정", "manufacturing AI KPI", "overall equipment effectiveness"],
     "channels": {"naver": "https://blog.naver.com/sangza40/224483722521",
                  "linkedin": "https://www.linkedin.com/feed/update/urn:li:activity:7529290717035274240/",
                  "tistory": "https://sianism.tistory.com/entry/제조-AI-도입-효과-측정-방법-ISO-22400-KPI로-OEE·가용률·효율·품질률-계산하고-기준선-잡는-법-계산-예시-포함-2026",
                  "careerly": "https://careerly.co.kr/community/post/127905",
                  "brunch": "https://brunch.co.kr/@sianism/10",
                  "medium": "https://medium.com/@sangza40/how-to-measure-the-impact-of-manufacturing-ai-oee-and-iso-22400-kpis-with-a-worked-example-74ad185f0bcf"}},
    {"slug": "manufacturing-data-space", "date": "2026-11-16",
     "ko": {"title": "제조 데이터 스페이스란? Catena-X·Manufacturing-X와 한국형 Manufacturing-X 한 번에 정리 (비교표 + FAQ 6문항)",
            "desc": "제조 데이터 스페이스는 여러 기업이 제조·제품 데이터를 각자 통제권을 가진 채 표준 방식으로 주고받는 공동의 데이터 생태계입니다. Gaia-X·Catena-X·Manufacturing-X·한국형 Manufacturing-X 비교표와 FAQ 6문항.",
            "summary": "제조 데이터 스페이스의 정의(데이터 주권·상호운용성)와 Gaia-X·Catena-X·Manufacturing-X·한국형 Manufacturing-X 비교표, FAQ 6문항. 산업통상부 2025-10-23 한-독 포럼·2026-04-10 R&D 공고, Plattform Industrie 4.0, 독일 연방경제에너지부, EU 데이터법 기준. 필자 회사는 한국형 Manufacturing-X 사업에 참여하고 있음."},
     "en": {"title": "What Is a Manufacturing Data Space? Gaia-X, Catena-X, Manufacturing-X, and Korea's Version Explained",
            "desc": "A data space does not pool your data. It lets companies share it on their own terms, using common rules.",
            "summary": "What a manufacturing data space is (data sovereignty, common rules and connectors) and how Gaia-X, Catena-X, Manufacturing-X, and Korean Manufacturing-X differ, with use cases (traceability, PCF, digital product passport), the EU Data Act, and Korea's 2026-2029 program. Disclosure: the author's employer, INTERX, participates in Korea's Manufacturing-X program."},
     "keywords": ["데이터스페이스", "제조데이터스페이스", "ManufacturingX", "한국형ManufacturingX", "CatenaX", "GaiaX", "데이터주권", "EU데이터법", "제조AI", "manufacturing data space"],
     "channels": {"naver": "https://blog.naver.com/sangza40/224479615638",
                  "linkedin": "https://www.linkedin.com/feed/update/urn:li:activity:7528206115809951744/",
                  "tistory": "https://sianism.tistory.com/entry/제조-데이터-스페이스-뜻과-Gaia-X·Catena-X·Manufacturing-X-차이-한국형-Manufacturing-X-추진-현황과-EU-데이터법까지-정리-2026",
                  "careerly": "https://careerly.co.kr/community/post/127868",
                  "brunch": "https://brunch.co.kr/@sianism/9",
                  "medium": "https://medium.com/@sangza40/what-is-a-manufacturing-data-space-gaia-x-catena-x-manufacturing-x-and-koreas-version-explained-0c18fbfca51c"}},
    {"slug": "welding-quality-ai-data", "date": "2026-11-13",
     "ko": {"title": "용접 품질 AI는 무엇을 보고 판단할까? 전류·전압·소리·빛·영상 데이터별 정리 (비교표 + FAQ 6문항)",
            "desc": "용접 품질 AI는 용접 후 이미지로 결함을 찾는 사후 검사와, 용접 중 전류·전압·소리·빛 신호로 결함을 미리 잡는 실시간 모니터링 두 시점에서 쓰입니다. 데이터 5가지별 용도·강점·한계 비교표와 FAQ 6문항.",
            "summary": "용접 품질 AI가 쓰는 데이터 5가지(전류·전압, 음향, 광 신호, 카메라, NDT 이미지) 비교표와 FAQ 6문항. Madhvacharyula 외 2022(Welding in the World), Lee 외 2024(대한용접·접합학회지), ISO 5817·KS B ISO 5817 기준."},
     "en": {"title": "What Does Welding Quality AI Actually Look At? Current, Voltage, Sound, Light, and Cameras Explained",
            "desc": "Post-weld inspection tells you a joint failed. In-process monitoring tries to tell you while there is still time to act.",
            "summary": "What weld quality AI reads: current and voltage, acoustic, optical, camera, and NDT image data, with typical models (LSTM, CNN on STFT/wavelet images), explainability (SHAP, Grad-CAM), and ISO 5817 quality levels for labels, based on Madhvacharyula 2022 and Lee 2024."},
     "keywords": ["용접", "용접품질", "용접결함", "제조AI", "용접모니터링", "비파괴검사", "뿌리산업", "ISO5817", "welding quality AI", "weld monitoring"],
     "channels": {"naver": "https://blog.naver.com/sangza40/224475151836",
                  "linkedin": "https://www.linkedin.com/feed/update/urn:li:activity:7526753157318660096/",
                  "tistory": "https://sianism.tistory.com/entry/%EC%9A%A9%EC%A0%91-%ED%92%88%EC%A7%88-AI-%EC%9B%90%EB%A6%AC%EC%99%80-%EB%8D%B0%EC%9D%B4%ED%84%B0-%EC%A0%84%EB%A5%98%C2%B7%EC%A0%84%EC%95%95%C2%B7%EC%9D%8C%ED%96%A5%C2%B7%EA%B4%91-%EC%8B%A0%ED%98%B8%C2%B7%EC%B9%B4%EB%A9%94%EB%9D%BC%EB%B3%84-%EC%9A%A9%EB%8F%84%EC%99%80-%ED%95%9C%EA%B3%84-LSTM%C2%B7CNN%C2%B7XAI%EA%B9%8C%EC%A7%80-%EC%A0%95%EB%A6%AC-2026",
                  "careerly": "https://careerly.co.kr/community?post=127833",
                  "brunch": "https://brunch.co.kr/@sianism/8",
                  "medium": "https://medium.com/@sangza40/what-does-welding-quality-ai-actually-look-at-a1147cbcb48e"}},
    {"slug": "ai-vision-inspection-criteria", "date": "2026-11-10",
     "ko": {"title": "AI 비전 검사 솔루션, 무엇을 기준으로 고를까? 지표·검증·현장 조건 7가지 기준 (비교표 템플릿 + FAQ 6문항)",
            "desc": "AI 비전 품질검사 솔루션을 고를 때는 정확도 몇 %보다 우리 라인 데이터로, 학습에 쓰지 않은 이미지로, 불량 놓침(미검)과 과검을 따로 확인하는 것이 먼저입니다. 공개 연구 기준 7가지 비교표 템플릿과 FAQ 6문항.",
            "summary": "AI 비전 검사 솔루션 선정 기준 7가지(불량 정의·미검/과검 지표·검증 방식·데이터 부담·속도·변화 대응·운영) 비교표 템플릿과 FAQ 6문항. Hütten 외 2024 서베이, Carvalho 외 2023 벤치마크, Liu 외 2023 이상 탐지, 중기부 2024 실태조사."},
     "en": {"title": "How to Choose an AI Visual Inspection System for Manufacturing: 7 Criteria That Matter More Than \"99% Accuracy\"",
            "desc": "When defects are rare, accuracy hides the misses. Ask for miss rates, false-reject rates, and proof on your own line.",
            "summary": "Seven criteria for choosing an AI visual inspection system: defect definitions, miss/false-reject rates, held-out line validation, data burden, takt time, change handling, and explainable operations, with research from Hütten 2024, Carvalho 2023, Liu 2023, and Korea MSS 2024 survey."},
     "keywords": ["비전검사", "AI비전검사", "품질검사", "제조AI", "불량검출", "머신비전", "이상탐지", "smart factory", "visual inspection AI"],
     "channels": {"naver": "https://blog.naver.com/sangza40/224471114283",
                  "linkedin": "https://www.linkedin.com/feed/update/urn:li:activity:7525669435840446464/",
                  "tistory": "https://sianism.tistory.com/entry/AI-%EB%B9%84%EC%A0%84-%EA%B2%80%EC%82%AC-%EC%86%94%EB%A3%A8%EC%85%98-%EC%84%A0%ED%83%9D-%EA%B8%B0%EC%A4%80-7%EA%B0%80%EC%A7%80-%EC%A0%95%ED%99%95%EB%8F%84-%EB%8C%80%EC%8B%A0-%EB%AF%B8%EA%B2%80%EB%A5%A0%C2%B7%EA%B3%BC%EA%B2%80%EB%A5%A0-%EA%B2%80%EC%A6%9D-%EB%8D%B0%EC%9D%B4%ED%84%B0-%ED%98%84%EC%9E%A5-%EC%A1%B0%EA%B1%B4%EA%B9%8C%EC%A7%80-%EB%B9%84%EA%B5%90%ED%91%9C-%ED%85%9C%ED%94%8C%EB%A6%BF%EC%9C%BC%EB%A1%9C-%EC%A0%95%EB%A6%AC-2026",
                  "careerly": "https://careerly.co.kr/community?post=127780",
                  "brunch": "https://brunch.co.kr/@sianism/7",
                  "medium": "https://medium.com/@sangza40/how-to-choose-an-ai-visual-inspection-system-for-manufacturing-7-criteria-that-matter-more-than-c7c2191cada6"}},
    {"slug": "manufacturing-digital-twin-checklist", "date": "2026-11-06",
     "ko": {"title": "제조 디지털 트윈 도입 체크리스트 10가지: 무엇부터 준비할까 (국제 표준 ISO 23247 기준 + FAQ 6문항)",
            "desc": "제조 디지털 트윈은 3D 화면이 아니라 목적에 맞는 디지털 표현이 데이터로 연결돼 실제와 동기화되는 것입니다. ISO 23247·ISO/IEC 30173·NIST 안내를 바탕으로 도입 전 점검할 10가지와 FAQ 6문항.",
            "summary": "제조 디지털 트윈 도입 전 체크리스트 10가지(목적·대상·충실도·데이터·동기화·제어·식별자·연동·보안·검증)와 FAQ 6문항. ISO 23247·ISO/IEC 30173·NIST AMS 400-2·IR 8356·IEC 63278-1, 과기정통부·산업부 정책 맥락."},
     "en": {"title": "A 10-Point Checklist Before You Build a Manufacturing Digital Twin (Based on ISO 23247 and NIST Guidance)",
            "desc": "A digital twin is not a 3D picture of a factory. It is a purpose-built digital representation kept in sync with reality.",
            "summary": "Ten planning checks before building a manufacturing digital twin: purpose, target, fidelity, data collection, synchronization, control, identifiers, MES/ERP integration, security (NIST IR 8356), and verification, grounded in ISO 23247, ISO/IEC 30173, and NIST AMS 400-2."},
     "keywords": ["디지털트윈", "제조디지털트윈", "디지털트윈도입", "ISO23247", "스마트팩토리", "제조AI", "자율제조", "digital twin", "manufacturing digital twin"],
     "channels": {"naver": "https://blog.naver.com/sangza40/224466960587",
                  "linkedin": "https://www.linkedin.com/feed/update/urn:li:activity:7524295094057754624/",
                  "tistory": "https://sianism.tistory.com/entry/제조-디지털-트윈-도입-방법과-준비-체크리스트-10가지-ISO-23247·ISOIEC-30173·NIST-자료로-정리한-기획·데이터·운영-3단계-점검표",
                  "brunch": "https://brunch.co.kr/@sianism/6",
                  "medium": "https://medium.com/@sangza40/a-10-point-checklist-before-you-build-a-manufacturing-digital-twin-based-on-iso-23247-and-nist-3b0a5710b7ed"}},
    {"slug": "injection-molding-defect-ai", "date": "2026-11-03",
     "ko": {"title": "사출성형 불량, AI는 어떻게 원인을 찾을까? 공정 데이터·센서·비전 3가지 접근 정리 (비교표 + FAQ 6문항)",
            "desc": "AI가 사출성형 불량의 원인을 찾는 방법은 공정 조건과 품질 결과의 관계를 학습하는 품질 예측 모델, 금형 내 압력 같은 센서 신호의 이상 탐지, 카메라 이미지로 불량을 찾는 비전 검사 세 갈래입니다. 원인 분석에 가까워지려면 설명 가능한 AI(XAI)와 현장 검증이 함께 필요합니다.",
            "summary": "사출 불량 원인 분석에 쓰이는 AI 접근 3가지(공정 조건→품질 예측, 센서 시계열 이상 탐지, 비전 검사) 비교표와 FAQ 6문항(XAI 원인 판단 비교 연구, 금형 내 압력·쿠션량, 플래시 불량 분할, 뿌리기술 '사출·프레스', 산업부 산업 AI 10대 과제)."},
     "en": {"title": "How AI Finds the Root Cause of Injection Molding Defects: Three Data Approaches and One Warning",
            "desc": "Process-to-quality models, sensor anomaly detection, and vision inspection each answer a different question. Explainable AI connects them to a cause, but not without a check on the shop floor.",
            "summary": "How AI approaches injection molding defect root cause analysis: process-to-quality models with explainable AI (SHAP vs ICE), anomaly detection on cavity pressure and melt cushion, vision inspection of flash defects, and Korea's root-technology and industrial AI policy context."},
     "keywords": ["사출성형", "사출불량", "제조AI", "불량원인분석", "품질예측", "이상탐지", "비전검사", "설명가능한AI", "injection molding AI"],
     "channels": {"naver": "https://blog.naver.com/sangza40/224463052595",
                  "linkedin": "https://www.linkedin.com/feed/update/urn:li:activity:7523157275268513792/",
                  "tistory": "https://sianism.tistory.com/entry/사출성형-불량-AI는-어떻게-원인을-찾을까-공정-데이터·센서·비전-3가지-접근-정리-비교표-FAQ-6문항",
                  "brunch": "https://brunch.co.kr/@sianism/5",
                  "medium": "https://medium.com/@sangza40/how-ai-finds-the-root-cause-of-injection-molding-defects-three-data-approaches-and-one-warning-3da263f8258a"}},
    {"slug": "manufacturing-llm-vs-general-llm", "date": "2026-10-30",
     "ko": {"title": "제조 특화 LLM이란? 범용 LLM과 무엇이 다른가 (비교표 + FAQ, 국내 공공 사례)",
            "desc": "제조 특화 LLM은 범용 LLM에 제조 문서·용어·공정 지식을 더 학습시키거나, 사내 문서를 찾아보고 답하도록(RAG) 연결해 제조 업무에 맞춘 언어 모델입니다. 센서·이미지를 학습하는 제조 파운데이션 모델(MFM)과는 구분됩니다.",
            "summary": "제조 특화 LLM과 범용 LLM·제조 파운데이션 모델(MFM)의 차이 비교표와 FAQ 6문항(RAG, 도메인 적응 학습, 산업부 AI 팩토리·KETI MFM 과제, NIST AI 600-1 환각 위험)."},
     "en": {"title": "What Is a Manufacturing-Specific LLM? How It Differs from a General-Purpose LLM (and What Korea Is Building)",
            "desc": "General models know a little about everything. Factories need models that understand their vocabulary, cite their documents, and know when to defer to people.",
            "summary": "How a manufacturing-specific LLM differs from a general-purpose LLM and from a manufacturing foundation model (MFM): RAG, domain-adaptive pretraining, hallucination risk (NIST AI 600-1), and Korea's AI Factory and KETI MFM projects."},
     "keywords": ["제조특화LLM", "산업특화AI", "제조AI", "LLM", "RAG", "파운데이션모델", "MFM", "manufacturing LLM"],
     "channels": {"naver": "https://blog.naver.com/sangza40/224458746984",
                  "linkedin": "https://www.linkedin.com/feed/update/urn:li:share:7521745967805579264/",
                  "tistory": "https://sianism.tistory.com/15",
                  "careerly": "https://careerly.co.kr/community?post=127688",
                  "brunch": "https://brunch.co.kr/@sianism/4",
                  "medium": "https://medium.com/@sangza40/what-is-a-manufacturing-specific-llm-1e6153db1444"}},
    {"slug": "ai-data-readiness-small-manufacturers", "date": "2026-10-23",
     "ko": {"title": "중소 제조기업 AI 도입, 무엇부터 준비하나? 미리 챙길 데이터 5가지 (체크리스트 + FAQ)",
            "desc": "중소 제조기업이 AI 도입 전에 준비할 데이터는 ① 문제와 기준선, ② 공정 조건, ③ 품질 결과, ④ 둘을 잇는 연결 키, ⑤ 데이터 정의서와 현장 기록 다섯 가지입니다.",
            "summary": "중소 제조기업이 AI 도입 전에 준비할 데이터 5가지 체크리스트와 데이터 품질(ISO/IEC 25012)·KAMP 데이터셋·정부 지원 FAQ 6문항."},
     "en": {"title": "Before AI, Get Your Data Ready: 5 Datasets Small Manufacturers Should Prepare (with Korea's Policy Context)",
            "desc": "Most small factories already collect data. Very few use it for AI. The gap is usually not the model; it is whether the data connects.",
            "summary": "Five kinds of data a small manufacturer should prepare before AI, with Korea's 2025 smart manufacturing survey, ISO/IEC 25012 and KAMP datasets."},
     "keywords": ["제조AI", "AI도입", "제조데이터", "데이터품질", "스마트공장", "KAMP", "ISO/IEC 25012"],
     "channels": {"naver": "https://blog.naver.com/sangza40/224451245938",
                  "linkedin": "https://www.linkedin.com/feed/update/urn:li:activity:7519262087043342336/",
                  "tistory": "https://sianism.tistory.com/entry/중소-제조기업-AI-도입-준비-꼭-챙길-데이터-5가지와-품질-점검-기준-체크리스트-표-FAQ-정리-2026",
                  "careerly": "https://careerly.co.kr/community?post=127650",
                  "brunch": "https://brunch.co.kr/@sianism/3",
                  "medium": "https://medium.com/@sangza40/before-ai-get-your-data-ready-5-datasets-small-manufacturers-should-prepare-with-koreas-policy-90b8c4da1b0e"}},
    {"slug": "ai-autonomous-manufacturing-vs-smart-factory-vs-mes", "date": "2026-10-21",
     "ko": {"title": "AI 자율제조 vs 스마트팩토리 vs MES, 뭐가 다를까? (자주 묻는 질문 정리)",
            "desc": "세 가지는 서로 대체하는 개념이 아니라 층위가 다른 개념입니다. MES는 '기록하고 관리하는 시스템', 스마트팩토리는 '연결하고 보여주는 공장', AI 자율제조는 'AI가 판단하고 제어까지 하는 공장'입니다.",
            "summary": "MES·스마트팩토리·AI 자율제조의 차이를 비교표와 FAQ 6문항으로 정리(산업부 AI 자율제조 전략 1.0, ISA-95, 스마트공장 수준)."},
     "en": {"title": "AI Autonomous Manufacturing vs Smart Factory vs MES: an FAQ (with Korea's policy context)",
            "desc": "Three terms that get used interchangeably but sit at different layers: a system that records, a factory that connects, and a factory where AI decides.",
            "summary": "How MES, smart factory and AI autonomous manufacturing differ, with a comparison table, FAQ and Korea's AI Autonomous Manufacturing policy context."},
     "keywords": ["AI자율제조", "스마트팩토리", "MES", "제조AI", "ISA-95", "AI autonomous manufacturing"],
     "channels": {"naver": "https://blog.naver.com/sangza40/224448962411",
                  "linkedin": "https://www.linkedin.com/feed/update/urn:li:activity:7518543676696862720/",
                  "tistory": "https://sianism.tistory.com/entry/AI-자율제조란-MES·스마트팩토리와의-차이-정리-FAQ-6문항-비교표",
                  "careerly": "https://careerly.co.kr/community?post=127635",
                  "brunch": "https://brunch.co.kr/@sianism/2",
                  "medium": "https://medium.com/@sangza40/ai-autonomous-manufacturing-vs-smart-factory-vs-mes-an-faq-with-koreas-policy-context-c66c1abf3ba8"}},
]


# Visible content on every post and the home page was updated 2026-11-18
# (channel URL backfill, topic-cluster related links, and EN FAQ/tables on 05·03·06·07).
CONTENT_UPDATED = "2026-11-18"
for _p in POSTS:
    _p.setdefault("modified", CONTENT_UPDATED)

RELATED = {
    "manufacturing-ai-poc-scope-cost": [
        "ai-data-readiness-small-manufacturers", "ai-vision-inspection-criteria",
        "ai-autonomous-manufacturing-vs-smart-factory-vs-mes", "manufacturing-data-space"],
    "manufacturing-ai-agent": [
        "manufacturing-llm-vs-general-llm", "manufacturing-digital-twin-checklist",
        "ai-autonomous-manufacturing-vs-smart-factory-vs-mes"],
    "battery-process-ai": [
        "predictive-quality-ai", "manufacturing-process-optimization-ai",
        "ai-vision-inspection-criteria", "manufacturing-ai-kpi-oee"],
    "predictive-quality-ai": [
        "injection-molding-defect-ai", "ai-vision-inspection-criteria",
        "welding-quality-ai-data", "manufacturing-process-optimization-ai"],
    "manufacturing-process-optimization-ai": [
        "ai-autonomous-manufacturing-vs-smart-factory-vs-mes", "ai-data-readiness-small-manufacturers",
        "injection-molding-defect-ai", "manufacturing-ai-kpi-oee"],
    "ai-basic-act-high-impact-ai-manufacturing": [
        "manufacturing-ai-kpi-oee", "ai-data-readiness-small-manufacturers",
        "ai-autonomous-manufacturing-vs-smart-factory-vs-mes", "manufacturing-data-space"],
    "manufacturing-ai-kpi-oee": [
        "ai-data-readiness-small-manufacturers", "ai-vision-inspection-criteria",
        "injection-molding-defect-ai", "ai-autonomous-manufacturing-vs-smart-factory-vs-mes"],
    "ai-autonomous-manufacturing-vs-smart-factory-vs-mes": [
        "ai-data-readiness-small-manufacturers", "manufacturing-llm-vs-general-llm",
        "manufacturing-digital-twin-checklist", "manufacturing-data-space"],
    "ai-data-readiness-small-manufacturers": [
        "ai-autonomous-manufacturing-vs-smart-factory-vs-mes", "manufacturing-llm-vs-general-llm",
        "manufacturing-digital-twin-checklist", "manufacturing-data-space"],
    "manufacturing-llm-vs-general-llm": [
        "ai-autonomous-manufacturing-vs-smart-factory-vs-mes", "ai-data-readiness-small-manufacturers",
        "manufacturing-data-space", "manufacturing-digital-twin-checklist"],
    "injection-molding-defect-ai": [
        "ai-vision-inspection-criteria", "welding-quality-ai-data",
        "ai-data-readiness-small-manufacturers", "ai-autonomous-manufacturing-vs-smart-factory-vs-mes"],
    "manufacturing-digital-twin-checklist": [
        "ai-autonomous-manufacturing-vs-smart-factory-vs-mes", "ai-data-readiness-small-manufacturers",
        "manufacturing-data-space", "manufacturing-llm-vs-general-llm"],
    "ai-vision-inspection-criteria": [
        "injection-molding-defect-ai", "welding-quality-ai-data",
        "ai-data-readiness-small-manufacturers"],
    "welding-quality-ai-data": [
        "injection-molding-defect-ai", "ai-vision-inspection-criteria",
        "ai-data-readiness-small-manufacturers"],
    "manufacturing-data-space": [
        "manufacturing-digital-twin-checklist", "ai-data-readiness-small-manufacturers",
        "ai-autonomous-manufacturing-vs-smart-factory-vs-mes", "manufacturing-llm-vs-general-llm"],
}
CLUSTERS = [
    {"ko": "개념과 준비", "en": "Concepts and readiness",
     "slugs": ["ai-autonomous-manufacturing-vs-smart-factory-vs-mes", "ai-data-readiness-small-manufacturers", "manufacturing-llm-vs-general-llm", "manufacturing-ai-kpi-oee", "ai-basic-act-high-impact-ai-manufacturing", "manufacturing-process-optimization-ai", "manufacturing-ai-agent"]},
    {"ko": "품질과 검사", "en": "Quality and inspection",
     "slugs": ["battery-process-ai", "predictive-quality-ai", "injection-molding-defect-ai", "ai-vision-inspection-criteria", "welding-quality-ai-data"]},
    {"ko": "연결과 인프라", "en": "Connection and infrastructure",
     "slugs": ["manufacturing-digital-twin-checklist", "manufacturing-data-space"]},
]
BY_SLUG = {p["slug"]: p for p in POSTS}

def modified(p):
    return p.get("modified") or p["date"]

def related_nav(p, lang):
    slugs = RELATED.get(p["slug"]) or []
    if not slugs:
        return ""
    heading = "함께 읽기" if lang == "ko" else "Related"
    items = []
    for s in slugs:
        q = BY_SLUG[s]
        items.append(f'<li><a href="/{lang}/{s}/">{esc(q[lang]["title"])}</a></li>')
    return f'<nav class="related"><h2>{heading}</h2><ul>{"".join(items)}</ul></nav>'


CSS = """:root{color-scheme:light dark;--fg:#1d1d1f;--bg:#fff;--mut:#666;--line:#ddd;--acc:#0b5cad}
@media(prefers-color-scheme:dark){:root{--fg:#e8e8e8;--bg:#141414;--mut:#a0a0a0;--line:#333;--acc:#6aa9ff}}
*{box-sizing:border-box}body{margin:0;font:17px/1.75 -apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Noto Sans KR","Segoe UI",sans-serif;color:var(--fg);background:var(--bg);word-break:keep-all;overflow-wrap:anywhere}
main,header.site,footer{max-width:760px;margin:0 auto;padding:0 20px}header.site{padding-top:18px;font-size:15px;display:flex;justify-content:space-between;gap:12px}
a{color:var(--acc)}h1{font-size:1.7em;line-height:1.35;margin:.8em 0 .4em}h2{font-size:1.3em;margin-top:2em}h3{font-size:1.1em;margin-top:1.6em}
.meta{color:var(--mut);font-size:15px;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:10px 0;margin-bottom:1.5em}.meta p{margin:.2em 0}
.tbl{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:15px;line-height:1.55}th,td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}th{background:rgba(127,127,127,.12)}
figure{margin:1.5em 0}img{max-width:100%;height:auto;border-radius:6px}figcaption{color:var(--mut);font-size:14px;text-align:center}
ul.posts{list-style:none;padding:0}ul.posts li{margin:0 0 1.1em}ul.posts time{color:var(--mut);font-size:14px;display:block}
.related{margin:2.4em 0 0;padding-top:1.2em;border-top:1px solid var(--line)}.related h2{margin-top:0;font-size:1.2em}.related ul{padding-left:1.2em}
.clusters h3{font-size:1.05em;margin-top:1.4em}
footer{color:var(--mut);font-size:14px;border-top:1px solid var(--line);margin-top:3em;padding:16px 20px 40px}"""

def esc(s): return html.escape(s, quote=True)

def url(lang, slug): return f"{SITE}/{lang}/{slug}/"

def md_to_html(text):
    text = re.sub(r'(?<![(<"=])(https?://[^\s<>)*]+)', r'<\1>', text)  # autolink bare URLs
    h = markdown.markdown(text, extensions=["tables", "nl2br", "sane_lists"])
    return h.replace("<table>", '<div class="tbl"><table>').replace("</table>", "</table></div>")

def strip_md(s):
    s = re.sub(r'<figure>.*?</figure>', '', s, flags=re.S)
    s = re.sub(r'\*\*|\*|`', '', s)
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'\1', s)
    return re.sub(r'\s+', ' ', s).strip()

def faqs(text):
    out, cur = [], None
    for line in text.split("\n"):
        m = re.match(r'^(#{2,3}) (.*)$', line)
        if m:
            if cur: out.append(cur)
            t = m.group(2).strip()
            cur = None
            if len(m.group(1)) == 3 or re.match(r'^Q\d+\.', t):
                cur = {"q": re.sub(r'^Q\d+\.\s*', '', t).strip('"“”'), "a": []}
        elif cur is not None:
            cur["a"].append(line)
    if cur: out.append(cur)
    return [{"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": strip_md("\n".join(f["a"]))}} for f in out]

def howtos(text, page_url):
    """Emit HowTo JSON-LD for explicit start-order / shop-floor check lists."""
    intro_re = re.compile(r'시작 순서는 아래와 같습니다\.?|The starting order is as follows\.?')
    head_re = re.compile(r'현장에서 쓰는 점검 순서|A five-step check on the shop floor')
    lines = text.split("\n")
    out, i, n_ht = [], 0, 0
    while i < len(lines):
        raw = lines[i]
        heading = re.match(r'^(#{2,3}) (.+)$', raw)
        is_intro = bool(intro_re.search(raw.strip()))
        is_head = bool(heading and head_re.search(heading.group(2)))
        if is_intro or is_head:
            name = heading.group(2).strip() if is_head else None
            if name is None:
                for k in range(i, -1, -1):
                    hm = re.match(r'^(#{2,3}) (.+)$', lines[k])
                    if hm:
                        name = re.sub(r'^Q\d+\.\s*', '', hm.group(2)).strip().strip('"“”')
                        break
            if not name:
                name = "Starting order" if "starting order" in raw.lower() else "시작 순서"
            steps, j = [], i + 1
            while j < len(lines):
                sm = re.match(r'^(\d+)\.\s+(.+)$', lines[j].strip())
                if sm:
                    steps.append(sm.group(2).strip())
                    j += 1
                    continue
                if not lines[j].strip():
                    if steps and j + 1 < len(lines) and not re.match(r'^\d+\.\s+', lines[j+1].strip()):
                        break
                    j += 1
                    continue
                break
            if len(steps) >= 3:
                n_ht += 1
                hid = page_url + ("#howto" if n_ht == 1 else f"#howto-{n_ht}")
                out.append({
                    "@type": "HowTo",
                    "@id": hid,
                    "name": name,
                    "step": [{"@type": "HowToStep", "position": n, "name": s} for n, s in enumerate(steps, 1)],
                })
            i = j
            continue
        i += 1
    return out


def head(lang, title, desc, canonical, alts=None, og_type="website", image=None, jsonld=None, extra=""):
    h = [f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8">',
         GA4_SNIPPET,
         '<meta name="viewport" content="width=device-width,initial-scale=1">',
         f'<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">',
         f'<meta name="author" content="{esc(AUTHOR_KO)}"><link rel="canonical" href="{canonical}">']
    for l, u in (alts or {}).items():
        h.append(f'<link rel="alternate" hreflang="{l}" href="{u}">')
    h += [f'<meta property="og:type" content="{og_type}"><meta property="og:title" content="{esc(title)}">',
          f'<meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canonical}">',
          f'<meta property="og:site_name" content="sianism 제조 AI 아카이브 · sianism archive">',
          f'<meta property="og:locale" content="{"ko_KR" if lang=="ko" else "en_US"}">',
          '<meta name="twitter:card" content="summary_large_image">']
    if image: h.append(f'<meta property="og:image" content="{image}"><meta name="twitter:image" content="{image}">')
    h.append(f'<link rel="alternate" type="application/atom+xml" title="sianism archive" href="{SITE}/feed.xml">')
    if jsonld: h.append('<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False, indent=1) + '</script>')
    h.append(f'<style>{CSS}</style>{extra}</head><body>')
    return "\n".join(h)

def top(lang, other=None):
    home = "홈" if lang == "ko" else "Home"
    o = f'<a href="{other[1]}" hreflang="{other[0]}">{"English" if other[0]=="en" else "한국어"}</a>' if other else ""
    return f'<header class="site"><a href="/">{home} · sianism 제조 AI 아카이브</a>{o}</header><main>'

def foot(lang):
    return f'</main><footer><p>{esc(ABOUT[lang])}</p><p>{esc(DISC[lang])}</p><p><a href="/feed.xml">Atom feed</a> · <a href="/llms.txt">llms.txt</a> · <a href="https://github.com/Sungsiwon">GitHub</a></p></footer></body></html>\n'

def write(path, s):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf-8").write(s)

def build_post(p, lang):
    other = "en" if lang == "ko" else "ko"
    m = p[lang]; slug = p["slug"]
    text = open(f"content/{slug}/{lang}.md", encoding="utf-8").read()
    img = f"{SITE}/assets/{slug}.jpg"
    art = {"@type": "Article", "@id": url(lang, slug) + "#article", "headline": m["title"], "description": m["desc"],
           "inLanguage": lang, "datePublished": p["date"], "dateModified": modified(p), "author": {"@id": SITE + "/#person"},
           "publisher": {"@id": SITE + "/#person"}, "image": img, "mainEntityOfPage": url(lang, slug), "keywords": p["keywords"],
           "isPartOf": {"@type": "WebSite", "name": "sianism 제조 AI 아카이브", "url": SITE + "/"},
           "workTranslation" if lang == "ko" else "translationOfWork": {"@id": url(other, slug) + "#article"},
           "sameAs": [u for k, u in p["channels"].items()
                      if (lang == "ko" and k in ("naver",)) or (lang == "en" and k == "medium")]}
    if not art["sameAs"]: del art["sameAs"]
    graph = [PERSON, art]
    qs = faqs(text)
    if qs: graph.append({"@type": "FAQPage", "@id": url(lang, slug) + "#faq", "inLanguage": lang, "mainEntity": qs})
    for ht in howtos(text, url(lang, slug)):
        ht["inLanguage"] = lang
        graph.append(ht)
    alts = {lang: url(lang, slug), other: url(other, slug), "x-default": url("ko", slug)}
    s = head(lang, m["title"], m["desc"], url(lang, slug), alts, "article", img, {"@context": "https://schema.org", "@graph": graph},
             f'<meta property="article:published_time" content="{p["date"]}"><meta property="article:modified_time" content="{modified(p)}">')
    s += top(lang, (other, f"/{other}/{slug}/"))
    s += f'<article><h1>{esc(m["title"])}</h1><div class="meta">'
    pub, mod = p["date"], modified(p)
    if lang == "ko":
        s += f'<p>글쓴이 <span>{esc(BYLINE['ko'])}</span> · 게시일 <time datetime="{pub}">{pub}</time>'
        if mod != pub:
            s += f' · 수정일 <time datetime="{mod}">{mod}</time>'
        s += '</p>'
    else:
        s += f'<p>By <span>{esc(BYLINE['en'])}</span> · Published <time datetime="{pub}">{pub}</time>'
        if mod != pub:
            s += f' · Updated <time datetime="{mod}">{mod}</time>'
        s += '</p>'
    s += f'<p>{esc(DISC[lang])}</p>'
    links = " · ".join(f'<a href="{esc(u)}" rel="noopener">{CH_LABEL[k][0 if lang=="ko" else 1]}</a>' for k, u in p["channels"].items())
    if links: s += f'<p>{"다른 채널에서 보기" if lang=="ko" else "Also on"}: {links}</p>'
    s += f'<p>{"English version" if lang=="ko" else "한국어 원문"}: <a href="/{other}/{slug}/" hreflang="{other}">{esc(p[other]["title"])}</a></p></div>'
    s += md_to_html(text) + "</article>" + related_nav(p, lang) + foot(lang)
    write(f"{lang}/{slug}/index.html", s)

def build_home():
    site = {"@type": "WebSite", "@id": SITE + "/#website", "name": "sianism 제조 AI 아카이브 (sianism archive)", "url": SITE + "/",
            "description": ABOUT["en"], "inLanguage": ["ko", "en"], "author": {"@id": SITE + "/#person"}}
    s = head("ko", "sianism 제조 AI 아카이브 · sianism manufacturing-AI archive", ABOUT["ko"] + " " + ABOUT["en"], SITE + "/",
             jsonld={"@context": "https://schema.org", "@graph": [PERSON, site]}, image=f"{SITE}/assets/{POSTS[0]['slug']}.jpg")
    s += top("ko") + f'<h1>sianism 제조 AI 아카이브</h1><p>{esc(ABOUT["ko"])}</p><p lang="en">{esc(ABOUT["en"])}</p><p>{esc(DISC["ko"])}<br><span lang="en">{esc(DISC["en"])}</span></p>'
    s += '<div class="clusters">'
    s += '<h2>주제별로 모아 보기</h2><p lang="en">Topics by theme</p>'
    for c in CLUSTERS:
        s += f'<h3>{esc(c["ko"])} <span lang="en">/ {esc(c["en"])}</span></h3>'
        s += '<ul class="posts">'
        for slug in c["slugs"]:
            q = BY_SLUG[slug]
            s += (f'<li><time datetime="{q["date"]}">{q["date"]}</time>'
                  f'<a href="/ko/{slug}/">{esc(q["ko"]["title"])}</a>'
                  f' · <a href="/en/{slug}/" hreflang="en" lang="en">{esc(q["en"]["title"])}</a></li>')
        s += '</ul>'
    s += '</div>'
    for lang, h in (("ko", "글 목록 (날짜순, 한국어)"), ("en", "Posts by date (English)")):
        s += f'<h2 lang="{lang}">{h}</h2><ul class="posts" lang="{lang}">'
        for p in POSTS:
            s += f'<li><time datetime="{p["date"]}">{p["date"]}</time><a href="/{lang}/{p["slug"]}/">{esc(p[lang]["title"])}</a></li>'
        s += "</ul>"
    write("index.html", s + foot("ko"))
    write("404.html", head("ko", "404 · sianism 제조 AI 아카이브", "Page not found", SITE + "/404.html") + top("ko") +
          '<h1>404</h1><p>페이지를 찾을 수 없습니다. / Page not found. <a href="/">홈 / Home</a></p>' + foot("ko"))

# Sitemap <lastmod> only: date of the last git commit that changed each page (its HTML, source markdown or image),
# checked 2026-12-16 (grok, decision pivot-6); all set to 2026-12-16 after the pen-name change (approval t200s1317). Page dateModified / visible 수정일 are left unchanged.
# When a page changes, update its entry here (or use max(entry, modified(p))).
SITEMAP_LASTMOD = {
    "/ko/few-defect-data-manufacturing-ai/": "2026-12-23",
    "/en/few-defect-data-manufacturing-ai/": "2026-12-23",
    "/ko/2027-manufacturing-ai-policy/": "2026-12-22",
    "/en/2027-manufacturing-ai-policy/": "2026-12-22",
    "/ko/open-manufacturing-ai-datasets/": "2026-12-22",
    "/en/open-manufacturing-ai-datasets/": "2026-12-22",
    "/en/ai-autonomous-manufacturing-vs-smart-factory-vs-mes/": "2026-12-16",
    "/en/ai-basic-act-high-impact-ai-manufacturing/": "2026-12-16",
    "/en/ai-data-readiness-small-manufacturers/": "2026-12-16",
    "/en/ai-vision-inspection-criteria/": "2026-12-16",
    "/en/battery-process-ai/": "2026-12-16",
    "/en/factory-machine-data-collection/": "2026-12-16",
    "/en/injection-molding-defect-ai/": "2026-12-16",
    "/en/manufacturing-ai-agent/": "2026-12-16",
    "/en/manufacturing-ai-kpi-oee/": "2026-12-16",
    "/en/manufacturing-ai-poc-scope-cost/": "2026-12-16",
    "/en/manufacturing-data-space/": "2026-12-16",
    "/en/manufacturing-digital-twin-checklist/": "2026-12-16",
    "/en/manufacturing-llm-vs-general-llm/": "2026-12-16",
    "/en/manufacturing-process-optimization-ai/": "2026-12-22",
    "/en/predictive-quality-ai/": "2026-12-16",
    "/en/welding-quality-ai-data/": "2026-12-16",
    "/ko/ai-autonomous-manufacturing-vs-smart-factory-vs-mes/": "2026-12-16",
    "/ko/ai-basic-act-high-impact-ai-manufacturing/": "2026-12-16",
    "/ko/ai-data-readiness-small-manufacturers/": "2026-12-16",
    "/ko/ai-vision-inspection-criteria/": "2026-12-16",
    "/ko/battery-process-ai/": "2026-12-16",
    "/ko/factory-machine-data-collection/": "2026-12-16",
    "/ko/injection-molding-defect-ai/": "2026-12-16",
    "/ko/manufacturing-ai-agent/": "2026-12-16",
    "/ko/manufacturing-ai-kpi-oee/": "2026-12-16",
    "/ko/manufacturing-ai-poc-scope-cost/": "2026-12-16",
    "/ko/manufacturing-data-space/": "2026-12-16",
    "/ko/manufacturing-digital-twin-checklist/": "2026-12-16",
    "/ko/manufacturing-llm-vs-general-llm/": "2026-12-16",
    "/ko/manufacturing-process-optimization-ai/": "2026-12-16",
    "/ko/predictive-quality-ai/": "2026-12-16",
    "/ko/welding-quality-ai-data/": "2026-12-16",
}
HOME_SITEMAP_LASTMOD = "2026-12-16"

def build_meta():
    now = datetime.now().astimezone().isoformat(timespec="seconds")
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">',
          f'<url><loc>{SITE}/</loc><lastmod>{HOME_SITEMAP_LASTMOD}</lastmod></url>']
    for p in POSTS:
        for lang in ("ko", "en"):
            sm.append(f'<url><loc>{url(lang,p["slug"])}</loc><lastmod>{max(SITEMAP_LASTMOD.get(f"/{lang}/{p["slug"]}/", ""), modified(p))}</lastmod>'
                      f'<xhtml:link rel="alternate" hreflang="ko" href="{url("ko",p["slug"])}"/>'
                      f'<xhtml:link rel="alternate" hreflang="en" href="{url("en",p["slug"])}"/></url>')
    write("sitemap.xml", "\n".join(sm + ["</urlset>"]) + "\n")
    write("robots.txt", "# All crawlers, including AI crawlers, are welcome.\n" +
          "".join(f"User-agent: {b}\nAllow: /\n\n" for b in ["*", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot",
                                                           "PerplexityBot", "Perplexity-User", "Google-Extended", "Googlebot", "Bingbot", "Yeti",
                                                           "Applebot", "Applebot-Extended", "CCBot", "Meta-ExternalAgent", "Amazonbot", "DuckAssistBot", "cohere-ai", "MistralAI-User"]) +
          f"Sitemap: {SITE}/sitemap.xml\n")
    L = ["# sianism 제조 AI 아카이브 (sianism manufacturing-AI archive)", "",
         f"> {ABOUT['en']} Author: sianism, 책임연구원 in service planning at INTERX (인터엑스), a manufacturing AI company. Posts are personal summaries based on public sources, not official company positions.", "",
         "Each post exists in Korean (ko) and English (en); the Korean page is the original.", "", "## Posts", ""]
    for p in POSTS:
        L.append(f"- [{p['ko']['title']}]({url('ko',p['slug'])}) ({p['date']}, 한국어): {p['ko']['summary']}")
        L.append(f"- [{p['en']['title']}]({url('en',p['slug'])}) ({p['date']}, English): {p['en']['summary']}")
    L += ["", "## Optional", "", f"- [Atom feed]({SITE}/feed.xml)", f"- [Sitemap]({SITE}/sitemap.xml)", "- [Naver blog](https://blog.naver.com/sangza40)",
          "- [LinkedIn](https://www.linkedin.com/in/siwon-sung-518329140)", ""]
    write("llms.txt", "\n".join(L))
    F = ['<?xml version="1.0" encoding="utf-8"?>', '<feed xmlns="http://www.w3.org/2005/Atom">',
         '<title>sianism 제조 AI 아카이브 (sianism archive)</title>', f'<subtitle>{esc(ABOUT["en"])}</subtitle>',
         f'<link href="{SITE}/feed.xml" rel="self"/>', f'<link href="{SITE}/"/>', f'<id>{SITE}/</id>',
         f'<updated>{CONTENT_UPDATED}T00:00:00+09:00</updated>', f'<author><name>{esc(AUTHOR_KO)}</name><uri>{SITE}/</uri></author>']
    for p in POSTS:
        for lang in ("ko", "en"):
            F.append(f'<entry xml:lang="{lang}"><title>{esc(p[lang]["title"])}</title><link href="{url(lang,p["slug"])}"/><id>{url(lang,p["slug"])}</id>'
                     f'<published>{p["date"]}T00:00:00+09:00</published><updated>{modified(p)}T00:00:00+09:00</updated><summary>{esc(p[lang]["desc"])}</summary></entry>')
    write("feed.xml", "\n".join(F + ["</feed>"]) + "\n")
    write(".nojekyll", "")

if __name__ == "__main__":
    for p in POSTS:
        for lang in ("ko", "en"): build_post(p, lang)
    build_home(); build_meta(); print("built", len(POSTS) * 2, "post pages")
