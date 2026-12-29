# 보험비밀노트 숏폼 자동 운영 플레이북

예약 작업(새 작업 공간)이 매번 이 문서를 처음부터 읽고 그대로 따른다. 본부장님(전성재)은 개발 초보이고, 결과물과 알림은 텔레그램(@Jerryblogbot)으로만 받는다.

계정 구분·브랜드 규칙·캐러셀 규칙·광고 현황은 `generator/INSTAGRAM.md` 에 모아 두었다. 이 문서보다 먼저 읽는다. 주제 선정 기준은 `generator/carousel/RESEARCH.md`, 후보 목록은 `generator/carousel/topic_pool.md` 다.

## 0. 작업 공간 준비 (모든 예약 작업 공통)
1. 저장소 `seongjerry/insu-photobank` 가 `/home/claude/insu-photobank` 에 없으면 add_repo(owner=seongjerry, repo=insu-photobank, access=push) 후 안내대로 clone. 있으면 `git pull`.
2. 영상 제작이 필요한 작업만: 비공개 폰트 저장소도 받는다. add_repo(owner=seongjerry, repo=insu-assets, access=read) 후 안내대로 `/home/claude/insu-assets` 에 clone. 그다음 `bash generator/kit/setup.sh` (작업 폴더 /home/claude/build). insu-assets 의 파일은 절대 이 공개 저장소에 복사·커밋하지 않는다.
   - **add_repo 도구가 없거나 clone 이 막힐 때 (2026-11-17 확인: 예약 작업 세션에는 add_repo 가 없다):** Google Drive 도구로 폰트를 받는다.
     - 오이냉체: Drive 검색 `title contains 'CUCUMBER SALAD'` (EARLYFONT_CUCUMBER SALAD.zip, 본부장님 드라이브에 공유된 파일) → download_file_content → 스크래치 폴더에 unzip → `EF_cucumbersalad(ttf).ttf` 를 `/home/claude/build/fonts/EF_cucumbersalad.ttf` 로 복사.
     - 차이 라이징체: Drive 검색 `title contains 'Rising'` → 있으면 `Rising_CHAI_Light.ttf`, `Rising_CHAI_Extra_Bold.ttf` 를 같은 폴더로. 없으면 Paperlogy 900 대체(자동).
     - 받은 폰트 파일은 스크래치·build 폴더에만 두고 저장소에는 절대 커밋하지 않는다.
3. 커밋은 `git -c user.name=Claude -c user.email=noreply@anthropic.com commit` 으로, 메시지 끝에 시스템이 안내한 Co-Authored-By 줄을 붙인다.
4. GitHub API는 `gh api` REST만 사용 (GraphQL 불가). 워크플로 실행: `gh api -X POST repos/seongjerry/insu-photobank/actions/workflows/<파일>/dispatches -f ref=main [-f 'inputs[x]=y']`.
5. 공개 저장소다. 개인정보·비밀값을 파일이나 로그에 남기지 않는다.

## 1. 운영 규칙
- **업로드:** 매일 2개, 13:00 / 18:00 (KST). 인스타 릴스 + 유튜브 쇼츠 동시.
- **흐름:** 오전 주제 제안(텔레그램) → 12:00 전 승인 → 제작 → 예약 게시. 12:00까지 답이 없으면 그날은 쉬고 텔레그램으로 알린다.
- **주제 5갈래 (하루 2개는 서로 다른 갈래, 한 주에 고르게):**
  1. 소비자가 궁금해할 보험정보 (청구·가입·해지·갱신)
  2. 보험비밀노트에서만 볼 수 있는 정보 ("보험회사 몰래 적어둔 노트 #N" 시리즈, 다크노트 우선)
  3. 속 시원한 팩폭 ("이건 좋다 / 이건 별로다"를 분명하게. 2026-11-12부터 보험사·상품명 노출 가능, 아래 "상품·보험사 노출" 규칙을 따른다)
  4. 저장·공유용 체크리스트 (부모님께 공유, 병원 갈 때 꺼내보기)
  5. 설계사가 알아둬야 할 꿀팁 (설계사 대상, 리크루팅 관심층 유입)
- **주제 선정 (캐러셀과 같은 기준, 2026-11-12 본부장님 지시):** 자세한 방법은 `generator/carousel/RESEARCH.md` 를 따른다.
  1. 먼저 `generator/carousel/topic_pool.md` 의 미사용 후보를 본다. 릴스로 쓴 후보는 줄 끝에 `→ epNN` 을 붙인다. 캐러셀로 이미 나온 주제(`→ cNN`)는 같은 주에 릴스로 다시 내지 않는다.
  2. 블로그·카페·지식iN·커뮤니티(맘카페, 보배드림, 더쿠, 네이트판, 블라인드, 클리앙, 뽐뿌)에서 지금 많이 묻는 보험 키워드를 WebSearch 로 먼저 잡는다. 최근 조회수 높았던 보험 쇼츠·릴스 주제도 함께 본다. 그대로 베끼지 않고 각색한다.
  3. 후보마다 다섯 질문으로 점수를 매긴다(각 0~2점, 7점 이상만): 모르면 돈을 잃거나 못 받는가 / 처음 듣거나 지금 많이 묻는 내용인가 / 보낼 사람이 바로 떠오르는가 / 공식 출처가 있는가 / 30~50초 안에 "이유 → 해결 → 지금 할 일"이 다 들어가는가.
  4. 우선순위: 최근 바뀐 제도 > 모르면 못 받는 돈 > 보험사와 부딪히는 순간의 대처 > 가입·해지 직전 확인 > 가족 단위 점검. 데이터상 "받는 법"보다 "못 받는 이유·반전"이 반응이 좋다(현장조사 약 1300뷰, 간병인 약 2000뷰).
  5. 발표만 있고 세부 조건이 확정되지 않은 제도는 만들지 않는다. "예상", "검토 중"인 숫자로 채우지 않는다.
  6. 커뮤니티 글은 주제 발굴용이다. 숫자·제도는 공식 출처(금감원·금융위·보험협회·법령) 또는 언론 2곳 이상으로 확인하고 출처를 plan 파일에 남긴다. 개인 사연은 그대로 옮기지 않고 상황만 각색한다.
  7. 아침 주제 제안 메시지에 "주제를 잡은 키워드"와 점수를 한 줄로 적는다.
- **후킹 (첫 2초):**
  - **강도 (2026-11-12 본부장님 지시: "더 자극적으로, 막 질러버리자"):** 첫 문장은 손실·경고·금지·반전 중 하나로 세게 시작한다. 정보 소개형 첫 문장("오늘은 ○○을 알아볼게요") 금지.
    - 금지형: "이 서류 서명하는 순간 보험금 끝입니다", "보험사 전화 오면 이 말 절대 하지 마세요"
    - 손실형: "이거 모르고 해지하면 수백만 원 그냥 버리는 겁니다", "보험료 20년 내고 한 푼도 못 받는 이유"
    - 폭로형: "보험사가 제일 싫어하는 영상입니다", "설계사가 절대 먼저 말 안 해주는 것"
    - 저격형: "○○보험 가입하신 분, 당장 증권 꺼내세요", "이 보험 들고 있으면 손해일 수 있습니다"
    - 반전형: "보험금 청구했더니 오히려 해지당했습니다"
  - **이탈 방지 구조 (2026-11-12 본부장님 지시, 기준 영상 ep18):** 모든 영상에 적용한다.
    1. 0초: 결과부터 말한다. 첫 화면에 가장 큰 숫자·반전을 크게 띄운다(예: "코 막혀서 병원 갔다가 1,000만원").
    2. 3초 안 오픈루프: 반대 결과나 궁금증을 던지고 "끝에서 공개"를 약속한다(예: "근데 똑같은 수술, 0원. 차이는 끝에서 공개").
    3. 중간 2차 후킹(전체의 40~50% 지점): "더 놀라운 건", "근데 진짜는 지금부터" + 더 큰 숫자나 반전.
    4. 3차 후킹(60~70% 지점): "대부분 여기서 놓쳐요" 같은 경고 한 줄 후 답 공개.
    5. 장면은 3~5초마다 바꾼다(8~10장면, 40~45초). 한 장면에 한 메시지.
    6. 마지막 CTA는 댓글 키워드: "궁금하면 댓글에 '○○' 한 글자만". 키워드는 주제 한 단어(코, 혈압, 유방, 부모님 등). 캡션 끝에도 같은 문장.
    7. 상품 노출이 없는 영상에선 "이 보장, 모든 보험에 있는 게 아니에요. 내 보험에 있는지 모르는 분이 대부분"으로 문의 동기를 만든다(사실일 때만).
  - 세게 말하되 **사실은 그대로**: 수백만 원·0원 같은 숫자는 실제로 그럴 수 있는 사례에서만 쓰고, 본문에서 조건을 바로 말한다. 없는 일을 지어내지 않는다.
  - 첫 장면 문장은 커뮤니티에서 잡은 사람들 말투 그대로 쓴다. 예: "현장조사 나와서 인증번호 불러달래요?", "보험료 다 냈는데 보험금은 0원?"
  - 훅 유형 네 가지를 돌려 쓴다(같은 유형 연속 2회까지): 비밀형("보험회사는 알고 ○○만 모르는"), 반전형("○○했는데 0원?"), 질문형("○○하면 누가 청구하죠?"), 숫자형("4명 중 3명이 안 해 둔").
  - 첫 화면에 제목 글자가 바로 떠 있어야 한다(빈 화면·로고·인사로 시작 금지). 나레이션 첫 문장은 8초 안에 "왜 내 일인지"까지 말한다.
  - 숫자 훅은 공식 출처가 있는 숫자만. 계산한 숫자는 원래 숫자를 화면에 함께 보여 준다.
  - 마지막 장면은 "누구에게 보내라"를 구체적으로 말한다(부모님, 형제 단톡방, 배우자). 다음 편 예고가 있으면 한 줄 넣는다.
- **대본 문장 기법 (2026-12-29 본부장님 공유):** 총괄 지침 5장의 "대본 문장 기법 10가지"를 대본마다 2가지 이상, 그중 1가지는 훅이나 마무리 문장에 쓴다. 같은 기법 3편 연속 금지, 쓴 번호는 experiments.csv memo 에 적는다. 문장 모양만 바꾸고 사실·숫자는 바꾸지 않는다. 편집 실험 후보(타이트 자막 박스, 빠른 음성과 BGM 빼기, 효과음·화면 효과 세트, ①②③ 단계 태그, 나쁜 예·좋은 예 대비)도 같은 곳에 있다.
- **비노(마스코트) 사용:** 스프링노트 캐릭터 비노를 릴스에도 쓴다. 파일은 `generator/kit/mascot/poses/bino-<포즈>.svg`, 포즈별 쓰임새는 `generator/kit/mascot/poses.json`.
  - 포즈 12종: base 기본 · shh 쉿 · wow 헉 · check 체크 · think 고민 · angry 버럭 · sad 시무룩 · cheer 만세 · search 돋보기 · money 돈 · point 콕 · stop 멈춰.
  - 모든 장면에 넣지 않는다. 로고처럼 구석에 계속 띄우지 않는다. 한 영상에 1~2장면만: 훅 장면(wow·stop·shh)이나 마무리 장면(check·point·cheer) 중 내용에 맞는 곳.
  - 내용과 포즈를 맞춘다: 경고는 stop, 놀라운 숫자는 wow, 비밀형은 shh, 확인 순서는 search, 돈 이야기는 money, 마무리 체크는 check.
  - 같은 포즈는 직전 7일 영상·캐러셀에서 쓴 것을 피한다(experiments.csv 비고에 사용 포즈를 적는다).
  - 넣는 법: 페이지 HTML 에 svg 파일 내용을 그대로 inline 으로 넣고 폭 260~420px, 자막·오른쪽 아이콘 자리와 겹치지 않게 둔다. 카톡형·잠금화면형은 실제 앱 화면 느낌이 깨지므로 마지막 정리 장면에만 쓴다.
- **실제 사연 캡처:** 커뮤니티 글 캡처가 저장소 `photos/capture/` 에 있으면 훅 다음 장면에 넣을 수 있다. 댓글·작성자 정보·보험사 이름이 보이는 부분은 넣지 않는다. 캡처는 클라우드에서 새로 찍을 수 없으니 없으면 사연을 글로 각색한다.
- **중복 금지:** `generator/shorts/experiments.csv` 의 지난 주제와 겹치지 않게.
- **포맷 로테이션 (같은 포맷은 연속 최대 3개):** note_light(흰 노트), note_dark(다크노트), kakao(카톡 대화), lock(잠금화면 알림). experiments.csv 최근 3개가 모두 같은 포맷이면 다음은 반드시 다른 포맷.
- **목소리 섞기 (남성만 연속 3개 이상 금지, 여성 비율 약 40%):**
  - 남: `ko-KR-HyunsuMultilingualNeural` rate +15% (2026-11-12부터 주력, 가장 사람 같은 목소리), `ko-KR-InJoonNeural` rate +15% (보조)
  - 여: `ko-KR-SunHiNeural` rate +10%, `de-DE-SeraphinaMultilingualNeural` rate +8% pitch +25Hz
  - 숫자는 대본에서 한글로 풀어 쓴다 ("일만 원", "이백팔십칠만 원"). "만 원대"는 "일만 원대"로.
- **편집:** 공백 제거 빠른 편집(`generator/kit/fast_build.py`), 30~50초, 배경음악 기본 bgm_04_upbeat_pluck(-34 LUFS), 카톡/잠금화면은 bgm_03_warm_piano 가능.
- **화면 규칙:** 1080x1920, 내용은 세로 중앙(장면 top 85px 이동이 템플릿에 반영됨), 자막은 1600px 위에서 끝, 오른쪽 아이콘 자리 비우기. 흰 노트는 검정 자막·박스 없음, 다크노트는 흰 자막. 상단 브랜드줄·작은 안내문구·심의필 넣지 않음.
- **폰트 (2026-11-09 본부장님 지정):** 템플릿이 `fonts/fonts.css` 를 불러온다.
  - 제목·큰 숫자·자막: **Paperlogy(페이퍼로지)** 800~900, 자막 700. Pretendard보다 글자가 넓으니 제목 글자 크기를 기존보다 약 8% 작게 잡고, 미리보기에서 줄넘김으로 아래 요소와 겹치지 않는지 꼭 확인한다.
  - 카톡형 말풍선 본문은 실제 앱처럼 Pretendard 유지, 카드 제목·자막만 Paperlogy.
  - 잠금화면형 카드 라벨·감성 문구: **오이냉체(Cucumber)** (`class="hand"` 또는 `.big .lb`). 가는 글씨라 44px 이상에서만 쓴다.
  - 숫자·금액·STEP 라벨·체크리스트 항목: **깍두기 도면체(Kkakdugi)** 400/700. 설계도 느낌이라 '비밀노트' 컨셉과 맞는다. 한 화면에 한두 군데만 포인트로 쓰고, 긴 문장에는 쓰지 않는다. (OFL, 저장소 포함)
  - 후킹 한 줄·강조 문구: **차이 라이징체(RisingCHAI)** 800. 비공개 저장소 insu-assets 에 있다. 받지 못했을 때를 대비해 Paperlogy 900으로 대체되도록 `font-family:RisingCHAI,Paperlogy` 로 지정한다.
  - 한 영상에 폰트는 최대 3종까지.
  - 노트형 손글씨(파란 펜·빨간 펜)는 나눔펜 유지.
  - 오이냉체 파일은 재배포 금지 라이선스라 저장소에 없다. 작업 폴더에 없으면 Pretendard로 대체되니 그대로 진행한다.
- **본문(캡션):** 첫 줄 = 훅, 한 줄 25자 안쪽, 문장 사이 대시(—) 금지, 해시태그 최대 5개(항상 #보험비밀노트 포함), 마지막에 "저장" 또는 "팔로우" 유도. 상담 유도가 필요한 주제만 "프로필 링크".
- **표현:** 훅은 세게, 본문은 정확하게. 보장 내용을 "무조건", "100% 보장", "최고 상품"처럼 단정하지 않는다(사실인 "낸 보험료 100% 환급" 같은 건 가능). 상품마다 다른 내용은 "~할 수 있어요", "~경우가 많아요".
- **상품·보험사 노출 (2026-11-12부터 허용):**
  - 보험사명·상품명·보험료·보장금액을 화면과 나레이션에 넣어도 된다. 근거는 소스 폴더에 올라온 상품자료나 보험사 공식 자료만 쓰고, 자료의 기준일(예: 2026년 11월 판매 기준)과 예시 조건(나이·성별·납입기간)을 화면 하단이나 본문에 적는다.
  - 다른 보험사·상품을 깎아내리는 비교는 하지 않는다(사실 비교표는 가능, "○○사는 별로" 같은 단정은 금지). 보장 축소·판매 중단 예정 같은 "곧 끝나요" 문구는 공식 공지가 있을 때만.
  - 상품명이 나오는 영상은 텔레그램 승인 메시지에 **"상품 노출 · 심의필 확인 후 승인"** 을 붙인다. 본부장님 승인이 있어야 게시하는 지금 흐름 그대로 간다(심의필 문구는 본부장님이 직접 넣는다).

## 2. 상태 파일
- `generator/shorts/plan/YYYY-MM-DD.json`
```json
{"date":"2026-11-10","status":"proposed|approved|partial|produced|skipped","proposed_at":"ISO",
 "slots":[{"slot":"13:00","ep":"ep09","category":2,"topic":"","hook":"","outline":["장면1",".."],"format":"note_dark","voice":"ko-KR-SunHiNeural","sources":["url"],"approved":null,"modify":""},
          {"slot":"18:00","ep":"ep10", "...":"..."}]}
```
- `generator/shorts/experiments.csv`: 제작할 때마다 한 줄 추가 (date,id,topic,format,voice,edit,hook,bgm,length_s,utm_content,...).
- 텔레그램 보내기: `publish/outbox/<YYYYMMDD-HHMM>-<이름>.json` 에 `{"text":"...", "video":"publish/media/epNN.mp4"(선택)}` 를 만들고 push → tg 워크플로가 자동 전송.
- 텔레그램 답장 읽기: tg 워크플로를 `inputs[mode]=poll` 로 실행 → 40초 후 `git pull` → `publish/inbox/latest.json` (messages: date(unix), text).

## 3. 아침 주제 제안 (매일)
1. 오늘 plan 파일이 이미 있으면 중단.
   - **소스 폴더부터 확인 (2026-11-12):** Google Drive 도구가 있으면 "보험비밀노트 소스" 폴더(id 1iCKMBz3-Ngs5NDedODLzXuWWywYU_aN8, 하위 상품자료·참고영상·캡처·사용완료)에서 사용완료가 아닌 새 파일을 읽는다. Drive 도구가 없으면 비공개 저장소 insu-assets 의 `sources/` 를 본다. 새 자료가 있으면 그날 슬롯 중 1개는 그 자료로 제안하고, 영상으로 만든 자료는 사용완료로 옮긴다. 자료에 고객 이름·연락처가 보이면 쓰지 말고 텔레그램으로 알린다. 자료에 "판매인 교육용", "모집인 교육용", "고객 제공·모집용 사용 불가" 문구가 있으면 이미지 자체(캡처·표·캐릭터)는 영상에 넣지 않고, 보장 구조·숫자만 참고해 직접 다시 그린다. 이때도 상품명·보험료가 나오면 "상품 노출 · 심의필 확인 후 승인" 을 붙인다.
   - `generator/shorts/requests.md` 의 본부장님 요청을 먼저 읽고 반영한다.
   - `publish/queue` 에 오늘 13:00 또는 18:00 으로 이미 approved 된 영상이 있으면 그 슬롯은 새로 제안하지 않는다(plan 의 해당 슬롯에 ep 와 "fixed": true 로 기록하고 보고에 "확정"으로 표시). 포맷·목소리 로테이션 계산에도 그 영상을 포함한다.
2. 리서치 → 2개 주제 확정 (규칙 1 전부 적용: 후보 풀 확인 → 커뮤니티 키워드 → 점수 7점 이상 → 훅 유형·비노 포즈 결정). plan 슬롯에 "hook_type", "bino"(쓸 포즈와 장면, 안 쓰면 ""), "keyword", "score" 를 함께 적는다. 다음 ep 번호는 experiments.csv 마지막 번호 +1.
3. plan 파일 저장(status=proposed, proposed_at) 후 텔레그램 전송. 형식:
```
📋 오늘 업로드 주제 (11/10 화)

1️⃣ 13:00 · 다크노트 · 여성 음성
"훅 문장"
· 핵심 내용 3줄 요약
· 참고: 최근 인기 영상 유형

2️⃣ 18:00 · 카톡형 · 남성 음성
...

✅ 둘 다 진행: "승인"
✅ 하나만: "1번 승인"
✏️ 수정: "2번 주제 ○○로 바꿔"
⏸ 쉬기: "보류"
(12시까지 답이 없으면 오늘은 쉬어요)
```

## 4. 승인 확인·제작 (09~12시 매시 실행)
1. 오늘 plan 이 없거나 status 가 produced/skipped 면 중단. (partial 이면 남은 슬롯만 확인. "fixed": true 슬롯은 제작하지 않는다)
2. tg poll 실행 → proposed_at 이후 메시지만 해석.
   - "승인/ㅇㅋ/오케이/좋아/진행/고고" → 두 슬롯 승인. "1번 승인" → 해당 슬롯만.
   - "N번 … 바꿔/수정" → 그 내용대로 주제·포맷을 고친 뒤 승인으로 처리.
   - "보류/취소/쉬자" → status=skipped, 텔레그램 "오늘은 쉴게요" 전송, 종료.
   - 해석이 애매하면 승인으로 보지 않고 텔레그램으로 한 줄 되묻는다.
3. 승인 메시지가 없고 지금이 12시 실행이면: status=skipped, 텔레그램 "승인이 없어 오늘은 쉬어요" 전송.
4. 승인된 슬롯 제작:
   1. 대본(장면별 나레이션) 작성 → `tts/requests/<날짜>_bsn_<ep>.json` push → tts 워크플로 완료까지 대기(`tts/out/<id>/done.json`, 15초 간격 최대 6분).
   2. 템플릿으로 페이지 작성: 노트형은 `/home/claude/build/note_head.html` + 장면들 + `note_tail.html` (번호 장면 체크리스트는 본문 앞 `<script>window.NOTE_ITEMS=[...]</script>`), 다크노트는 head 에 `<link rel="stylesheet" href="dark_note.css">` 추가. 예시: `generator/kit/examples/`. 카톡형 `kakao.html`, 잠금화면형 `lock.html` 을 고쳐서 사용.
   3. 미리보기(`python3 generator/kit/render_any.py page.html durs.json prev preview`)로 몇 장 확인: 글자 겹침·넘침·빈 화면 없을 것. 첫 화면에 훅 문장이 떠 있는지, 비노가 자막·아이콘 자리와 겹치지 않는지, 비노가 2장면을 넘지 않는지도 본다.
   4. `BUILD=/home/claude/build python3 /home/claude/insu-photobank/generator/kit/fast_build.py page.html <tts_out_dir> <접두어> /home/claude/insu-photobank/publish/media/<ep>.mp4 [bgm] /home/claude/insu-photobank/publish/media/<ep>.jpg`
   5. `publish/queue/<ep>.json`: video, cover, caption, publish_at(오늘 13:00 또는 18:00 +09:00), status=approved, yt_status=approved, yt_title(훅 + " #Shorts").
   6. experiments.csv 한 줄 추가, plan status 갱신(produced 또는 partial).
   7. 텔레그램: 영상 미리보기(video) + 본문 + "13:00 게시 예정" 전송.
5. 이미 게시 시각이 지났으면 즉시 게시되도록 publish_at 을 현재 시각으로.

## 5. 월요일 주간 리포트
1. insights 워크플로 실행(days=8) → 완료 후 pull → `publish/insights/<오늘>.json`.
2. experiments.csv 와 queue 파일을 합쳐 지난주 영상별로 포맷·목소리·주제갈래·훅 유형과 성과(좋아요·댓글·조회·저장·공유)를 표로 정리.
3. 반응 좋았던 영상 TOP 3는 왜 좋았는지(훅, 주제 대상 범위, 포맷, 길이, 업로드 시간) 분석, 하위 영상은 이유와 개선점.
4. 이번 주 방향 제안 3줄 (주제 갈래 비중, 포맷, 목소리).
5. 오류: queue 의 status=error / yt_status=error, 워크플로 실패, insights errors 를 모아 원인과 해결 방법을 쉬운 말로. 본부장님이 직접 해야 하는 일은 단계별로.
6. 텔레그램으로 전송 (길면 나눠서). 리포트 원문은 `generator/shorts/reports/<날짜>.md` 에도 저장.

## 6. 알려진 제한 (리포트에 반영)
- 인스타 조회·도달·저장·공유: 메타 앱에 instagram_manage_insights 권한이 없어 지금은 좋아요·댓글만 수집됨.
- 유튜브 통계: 업로드 토큰에 youtube.readonly 범위가 없어 수집 안 됨 (OAuth Playground에서 youtube.upload + youtube.readonly 로 토큰 재발급하면 해결).
- 유튜브 업로드 토큰 만료 (2026-11-16 17:20 KST부터 invalid_grant): 토큰을 받은 11/9 무렵부터 정확히 7일 만에 끊겼다. Google Cloud 의 OAuth 동의 화면이 "테스트" 상태면 refresh token 이 7일마다 만료된다. 해결은 본부장님만 가능: ① console.cloud.google.com → API 및 서비스 → OAuth 동의 화면(Google 인증 플랫폼 → 대상) → "앱 게시"로 "프로덕션" 전환(미인증 경고가 떠도 본인 계정은 "고급 → 이동"으로 진행 가능) ② 그다음 OAuth Playground 로 youtube.upload + youtube.readonly 토큰 재발급 ③ GitHub Secrets YT_REFRESH_TOKEN 교체. 프로덕션 전환 없이 재발급만 하면 7일 뒤 또 끊긴다. Claude 는 GitHub Secrets 와 Google 로그인에 접근할 수 없다. 토큰이 끊긴 동안 인스타는 정상 게시되고 유튜브만 실패한다.
  - **대체 경로 (2026-11-17 사용):** vidIQ 도구에 @보험비밀노트 채널이 연결돼 있다. vidiq_video_upload(url=raw.githubusercontent.com 의 publish/media/epNN.mp4) → vidiq_social_post_draft_create(YOUTUBE, title=yt_title, text=caption, privacyStatus=public, publishAt=게시 시각) → 본부장님 확인 후 vidiq_social_post_publish. 올린 뒤 queue 의 yt_status 를 posted 로 바꾸고 yt_id 를 적어 GitHub 워크플로가 다시 올리지 않게 한다.
- 유튜브 API 미심사: 업로드 영상이 비공개로 고정될 수 있음 → 스튜디오에서 공개 전환 필요.
- 게시 정시성: Supabase `bsn_publish_tick` 크론(publish/supabase_cron.sql)이 없으면 GitHub 예약 실행이 늦어질 수 있음.
