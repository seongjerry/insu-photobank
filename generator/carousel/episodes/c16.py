# 캐러셀 c16 · 돈 지키는 노트 ② "생활비라고 적으면 된대" 국세청이 직접 판정한 상속·증여 속설 10가지
# 배정: 주간 plan week-2026-11-30 캐러셀 1번(9점), 금요일(12/4) 배정. 수요일 릴스 ep36(엄카·생활비 메모)의 캐러셀 확장판
# 커뮤니티 키워드: "생활비라고 적어 보냈어요, 증여일까요", "엄카 쓰면 증여세 걸리나요"
#   (블라인드 '부모님 증여 관련해서 질문드립니다', 월부 커뮤니티 가족 간 이체 글, 세무 상담 게시판 생활비 메모 질문, 2026.12 조사)
# 점수: 상속·증여 속설 판정표 9점 (모르면 가산세까지 2, 커뮤니티 반복 2, 부모님·자녀에게 보낼 내용 2, 국세청 자료 2, 깊이 1)
# 디자인 실험(이번 주): 표지에 빨간 띠 경고 한 줄. 문장 흐름: 마무리를 표지 질문의 답 한 문장으로
# 공식·교차 출처:
#  - 국세청 「상속·증여세 오해 그리고 진실」(2026.5.31 배포, 조세일보 게시 PDF): 10개 이슈 판정
#      생활비 비과세는 자력으로 생활할 수 없는 피부양자, 소득 있는 자녀가 저축하고 부모 돈으로 생활하면 과세
#      부모 카드: 소득 없는 학생의 식비·교통비·학원비는 비과세, 명품 가방·귀금속·고가 시계는 소득과 관계없이 과세 가능
#      차용: 적정이자율 4.6%, 이자 차액 연 1천만원 이상이면 과세, 2억원 무이자 920만원 과세 안 됨, 3억원 무이자 1,380만원 과세
#      10억원 이하(일괄공제 5억 + 배우자공제 최소 5억) 상속세 없음, 10년 내 상속인 사전증여 합산, 상속인 외 5년
#      사망 전 인출 1년 2억원·2년 5억원 재산 종류별, 병원비 영수증은 사용처로 인정
#      축의금은 누구의 하객인지로 주인 결정, 혼인·출산 공제 1억원, 신랑·신부 각각 5천만원 + 1억원
#      부모가 낸 생명보험료: 실제 납부자 기준으로 상속재산 포함, 상속인이 냈으면 제외, 조부모 등이 냈으면 증여세
#      부담부증여: 증여세는 줄 수 있지만 부모에게 양도소득세
#  - 뉴시스 2026.6.1, SBS Biz 2026.5.31·6.3, 조세금융신문 2026.5.31(10개 이슈 목록), 경북매일 2026.6.1: 위 내용 교차 확인
#  - 혼인 공제 양가 합계 최대 3억원: 머니투데이 2023.7.27, KB Think 2024 세무 칼럼
#  - 정책브리핑 2026.11.19 국세청 영상 '부모님이 주신 생활비와 용돈, 저축해도 괜찮을까?'
from kit import bino
from covers import cover, layout_for

SERIES = "보험회사 몰래 적어둔 노트"
LABEL = "돈 지키는 노트 ②"
TOPIC = "국세청 상속·증여 속설 판정표 10가지: 생활비 메모·엄카·차용증 4.6%·축의금과 혼인공제 1억·10억 이하 신고·사망 전 인출 1년 2억·2년 5억·10년 합산·부모가 낸 생명보험료"
SOURCES = ["https://www.taxnet.co.kr/upload-file-domain/20266/d326d7cd-b86e-469e-9d3d-e2abdd8d9c8d.pdf (국세청 상속·증여세 오해 그리고 진실 2026.5.31)",
           "https://mobile.newsis.com/view/NISX20260601_0003651132 (뉴시스 2026.6.1)",
           "https://biz.sbs.co.kr/amp/article/20000313591 (SBS Biz 2026.5.31)",
           "https://biz.sbs.co.kr/amp/article/20000314185 (SBS Biz 2026.6.3)",
           "https://tfmedia.co.kr/news/article.html?no=204865 (조세금융신문 2026.5.31)",
           "https://www.kbmaeil.com/article/20260601500758 (경북매일 2026.6.1)",
           "https://www.mt.co.kr/economy/2023/07/27/2023072715481686358 (머니투데이 2023.7.27 혼인공제 양가 3억)",
           "https://kbthink.com/main/asset-management/asset-management-expert-column/wm_content/wm_tax/wm_2024_tax_content2.html (KB Think 혼인공제)",
           "https://www.korea.kr/multi/mediaNewsView.do?newsId=148976047 (정책브리핑 2026.11.19 국세청 영상)",
           "https://www.teamblind.com/kr/post/부모님-증여-관련해서-질문드립니다-2u16qhr5 (블라인드, 커뮤니티 말투 참고)"]

X = '<span class="vx">X</span>'
T = '<span class="vt">△</span>'
STY = """<style>
.vx,.vt{display:inline-flex;align-items:center;justify-content:center;width:54px;height:54px;border-radius:50%;font-weight:900;font-size:32px;flex:none}
.vx{background:#FF6B6B;color:#121212}.vt{background:#FFE45C;color:#121212}
.vrow{display:flex;align-items:center;gap:20px;padding:13px 0;border-bottom:2px solid #2A2A2A}
.vrow .t{flex:1;font-size:31px;line-height:1.3;color:#E8E8E8}
.vrow .n{flex:none;width:44px;font-family:Kkakdugi,Paperlogy;font-size:30px;color:#7A7A7A}
.case{display:flex;gap:20px;align-items:flex-start;padding:24px 28px}
.case .mk{flex:none;width:104px;text-align:center;font-weight:900;font-size:28px;border-radius:12px;padding:6px 0}
.mk.ok{background:#7FB2FF;color:#121212}.mk.no{background:#FF6B6B;color:#121212}
.case h3{font-size:35px;font-weight:800;color:#fff;line-height:1.3}
.case p{font-size:29px;color:#BDBDBD;line-height:1.45;margin-top:4px}
.myth{font-size:30px;color:#9E9E9E;font-weight:700;margin-top:30px}
.verdict{display:flex;align-items:center;gap:20px;margin-top:10px}
.verdict h2{margin-top:0}
</style>"""

S = []
# 1 표지 (B2: 큰 숫자 + 비노 옆) + 이번 주 실험: 빨간 띠 경고 한 줄
S.append(cover(layout_for(16),
               "\"생활비라고<br>적으면 된대\"<br>판정은 <span class=\"r\">X</span>",
               big="10개", big_label="국세청이 직접 판정한 상속·증여 속설",
               pose="stop", accent="r",
               source="유튜브 절세 팁, 국세청 자료로 하나씩 맞춰 봤어요")
         + """
<div style="position:absolute;left:0;right:0;top:1178px;height:84px;background:#E53935;display:flex;align-items:center;justify-content:center">
 <p style="font-size:40px;font-weight:900;color:#fff;letter-spacing:-.04em">메모보다 돈이 어디에 쓰였는지를 봐요</p>
</div>""")

# 2 판정표 한눈에 (움직이는 장)
S.append(STY + f"""
 <h2>국세청이 판정한<br><span class="y">10가지 속설</span> 한눈에</h2>
 <p class="lead" style="margin-top:12px;font-size:33px">국민참여단 설문으로 고른 속설이에요. 기준은 하나, <b>형식보다 실질</b>이에요.</p>
 <div style="margin-top:18px">
  <div class="vrow" id="v1"><span class="n">01</span><span class="t">'생활비' 메모하고 매달 보내면 괜찮다</span>{X}</div>
  <div class="vrow" id="v2"><span class="n">02</span><span class="t">차용증 양식만 맞추면 빌린 돈이다</span>{X}</div>
  <div class="vrow" id="v3"><span class="n">03</span><span class="t">자녀가 엄카로 쓴 건 안 들여다본다</span>{X}</div>
  <div class="vrow" id="v4"><span class="n">04</span><span class="t">물려받는 게 10억원 이하면 신경 안 써도 된다</span>{X}</div>
  <div class="vrow" id="v5"><span class="n">05</span><span class="t">자금조달계획서는 그럴듯하게만 쓰면 된다</span>{X}</div>
  <div class="vrow" id="v6"><span class="n">06</span><span class="t">전세 낀 집을 주면 세금이 줄기만 한다</span>{T}</div>
  <div class="vrow" id="v7"><span class="n">07</span><span class="t">돌아가시기 전에 미리 주면 상속세가 준다</span>{X}</div>
  <div class="vrow" id="v8"><span class="n">08</span><span class="t">축의금은 어디에 써도 세금이 없다</span>{T}</div>
  <div class="vrow" id="v9"><span class="n">09</span><span class="t">미리 찾아 둔 현금은 행방을 모른다</span>{X}</div>
  <div class="vrow" id="v10" style="border-bottom:none"><span class="n">10</span><span class="t">보험 계약자를 자녀로 하면 상속세가 없다</span>{X}</div>
 </div>
 <div class="src">출처: 국세청 「상속·증여세 오해 그리고 진실」(2026.5.31), 조세금융신문·SBS Biz(2026.5.31). △는 일부만 맞는 말이에요.</div>""")

# 3 속설 01 생활비 메모
S.append(STY + f"""
 <p class="myth" style="margin-top:20px">속설 01 · "매달 '생활비'라고 적어 보내면 괜찮대"</p>
 <div class="verdict">{X}<h2>메모는 <span class="r">이름표</span>일 뿐이에요</h2></div>
 <p class="lead" style="margin-top:16px">세금이 안 붙는 생활비는 받는 사람이 <b>자기 힘으로 생활하기 어려울 때</b>로 한정돼요. 국세청은 메모가 아니라 실제로 어디에 썼는지, 받는 사람이 돈을 버는지를 봐요.</p>
 <div style="display:flex;flex-direction:column;gap:14px;margin-top:26px">
  <div class="box case"><span class="mk no">과세</span><div><h3>월급은 저축하고 생활은 부모님 돈으로</h3><p>소득 있는 자녀가 받은 돈을 예적금·주식·집에 쓰면 증여세가 붙을 수 있어요</p></div></div>
  <div class="box case"><span class="mk no">과세</span><div><h3>부모가 있는데 조부모가 손주 생활비를</h3><p>부양할 능력이 있는 부모를 건너뛰면 증여로 볼 수 있어요</p></div></div>
  <div class="box case"><span class="mk ok">괜찮음</span><div><h3>형편 어려운 부모님께 병원비·생활비</h3><p>자녀가 보내 드린 필수 생활비는 증여세 대상이 아니에요</p></div></div>
 </div>
 <div class="box" style="margin-top:22px;padding:24px 30px;border-color:#FFE45C">
  <p style="font-size:32px;color:#fff;font-weight:800">이것도 같이 따져 봐요</p>
  <p style="font-size:29px;color:#C8C8C8;line-height:1.5;margin-top:8px">자녀 명의 청약통장, 보험료, 예적금을 부모가 대신 넣어 주는 경우도 국세청이 확인할 세금 문제로 꼽았어요.</p>
 </div>
 <div class="src">출처: 국세청(2026.5.31), 뉴시스(2026.6.1), SBS Biz(2026.5.31), 정책브리핑 국세청 영상(2026.11.19). 예시 금액 매달 100만~200만원.</div>""")

# 4 속설 03 엄카
S.append(STY + f"""
 <p class="myth" style="margin-top:20px">속설 03 · "엄카로 산 건 안 들여다본대"</p>
 <div class="verdict">{X}<h2>카드로 쓴 돈도 <span class="r">현금</span>처럼 봐요</h2></div>
 <p class="lead" style="margin-top:16px">돈을 버는 자녀가 부모 카드로 쓴 금액은 현금을 받은 것과 같게 볼 수 있어요. 버는 것보다 쓰는 게 많거나 큰 빚을 갚으면 돈의 출처를 확인해요.</p>
 <div style="display:flex;flex-direction:column;gap:14px;margin-top:24px">
  <div class="box case"><span class="mk ok">괜찮음</span><div><h3>소득 없는 학생의 식비·교통비·학원비</h3><p>미성년자·대학생의 생활에 드는 돈이에요</p></div></div>
  <div class="box case"><span class="mk no">과세</span><div><h3>수백만원대 가방·귀금속·고가 시계</h3><p>소득이 있든 없든 증여세가 붙을 수 있어요</p></div></div>
  <div class="box case"><span class="mk no">과세</span><div><h3>내 월급은 모으고 생활은 엄카로</h3><p>카드값을 부모가 냈다면 생활비로 인정받기 어려워요</p></div></div>
 </div>
 <div class="note" style="margin-top:30px;font-size:34px;margin-right:60px">드러나면 증여세에 가산세까지 붙을 수 있어요.</div>
 <div class="src">출처: 국세청(2026.5.31), SBS Biz(2026.6.3), 뉴시스(2026.6.1)</div>""")

# 5 속설 02 차용증
S.append(STY + f"""
 <p class="myth" style="margin-top:20px">속설 02 · "차용증만 쓰면 2억 넘게 빌려도 된대"</p>
 <div class="verdict">{X}<h2>쓰는 것보다 <span class="y">갚는 기록</span>이에요</h2></div>
 <p class="lead" style="margin-top:16px">가족에게 빌린 돈은 증여로 볼 수 있어요. 빌린 걸로 인정받으려면 <b>갚을 능력, 제대로 쓴 차용증, 실제로 갚은 내역</b>이 있어야 해요.</p>
 <table style="margin-top:30px;font-size:33px;line-height:1.55">
  <thead><tr><th style="width:40%">무이자로 빌리면</th><th class="new">이자만큼을 증여로 계산</th></tr></thead>
  <tbody>
   <tr><th style="color:#fff;font-weight:800">2억원</th><td>2억 × 4.6% = 920만원<br><b style="color:#7FB2FF">연 1천만원 아래라 과세 안 됨</b></td></tr>
   <tr><th style="color:#fff;font-weight:800">3억원</th><td>3억 × 4.6% = 1,380만원<br><b style="color:#FF6B6B">1,380만원 전부 과세 대상</b></td></tr>
  </tbody>
 </table>
 <div class="box" style="margin-top:28px;padding:26px 30px">
  <p style="font-size:30px;color:#E0E0E0;line-height:1.55">4.6%는 세법이 정한 적정이자율이에요. 차용증은 확정일자를 받아 두면 언제 썼는지 증명하기 쉬워요. 국세청은 갚고 있는지도 나중에 확인해요.</p>
 </div>
 <div class="box" style="margin-top:26px;padding:28px 30px;border-color:#FFE45C">
  <p style="font-size:33px;color:#fff;font-weight:800">차용증에 적어 둘 것</p>
  <p style="font-size:29px;color:#C8C8C8;line-height:1.55;margin-top:8px">이자율, 갚는 시기, 갚는 방법을 구체적으로<br>원금과 이자는 현금 말고 계좌이체로</p>
 </div>
 <div class="src">출처: 국세청(2026.5.31), 뉴시스(2026.6.1). 이자를 일부 냈다면 낸 이자를 빼고 계산해요.</div>""")

# 6 속설 08 축의금 + 혼인 공제
S.append(STY + f"""
 <p class="myth" style="margin-top:20px">속설 08 · "축의금은 어디에 써도 비과세래"</p>
 <div class="verdict" style="margin-top:16px">{T}<h2>축의금의 주인은<br><span class="y">누구 하객이냐</span>로 정해요</h2></div>
 <div style="display:flex;gap:18px;margin-top:26px">
  <div class="box" style="flex:1;padding:30px 28px;border-color:#7FB2FF"><p style="font-size:29px;color:#7FB2FF;font-weight:800">신랑·신부 지인이 낸 돈</p><p style="font-size:30px;color:#fff;font-weight:800;line-height:1.35;margin-top:8px">부부의 돈</p><p style="font-size:26px;color:#BDBDBD;line-height:1.45;margin-top:8px">통상 수준이면 과세 안 돼요</p></div>
  <div class="box" style="flex:1;padding:30px 28px;border-color:#FF6B6B"><p style="font-size:29px;color:#FF6B6B;font-weight:800">부모님 지인이 낸 돈</p><p style="font-size:30px;color:#fff;font-weight:800;line-height:1.35;margin-top:8px">부모님 돈</p><p style="font-size:26px;color:#BDBDBD;line-height:1.45;margin-top:8px">자녀 집값·대출 상환에 쓰면 증여세 대상이 될 수 있어요</p></div>
 </div>
 <div class="box" style="margin-top:22px;padding:26px 30px;border-color:#FFE45C">
  <p style="font-size:32px;color:#fff;font-weight:800">결혼 때 세금 없이 받을 수 있는 선</p>
  <table style="margin-top:12px;font-size:31px;line-height:1.6">
   <tbody>
    <tr><th style="color:#E0E0E0;width:58%;font-weight:700">기본 공제 (10년에 한 번)</th><td style="color:#fff;font-weight:800">한 사람 5천만원</td></tr>
    <tr><th style="color:#E0E0E0;font-weight:700">혼인·출산 공제 (평생)</th><td style="color:#fff;font-weight:800">한 사람 1억원</td></tr>
    <tr><th style="color:#E0E0E0;font-weight:700;border-bottom:none">신랑·신부 양가 합계</th><td style="color:#FFE45C;font-weight:900;border-bottom:none">최대 3억원</td></tr>
   </tbody>
  </table>
 </div>
 <div class="src">출처: 국세청(2026.5.31), SBS Biz(2026.6.3), 머니투데이(2023.7.27), KB Think. 혼인 전후 2년 안 증여, 10년 안 다른 증여가 없을 때 기준이에요.</div>""")

# 7 돌아가시기 전후 (속설 04·07·09)
S.append(STY + f"""
 <h2 style="margin-top:28px">부모님이 <span class="r">돌아가시기 전후</span><br>세 가지 속설</h2>
 <div style="display:flex;flex-direction:column;gap:14px;margin-top:26px">
  <div class="box" style="padding:22px 28px"><div style="display:flex;gap:16px;align-items:center">{X}<p style="font-size:31px;color:#fff;font-weight:800;line-height:1.3">"10억원 이하면 상속세 신경 안 써도 돼"</p></div>
   <p style="font-size:27px;color:#C8C8C8;line-height:1.5;margin-top:12px">배우자와 자녀가 있으면 공제(5억원 + 최소 5억원)로 세금이 없는 경우가 많아요. 다만 <b style="color:#fff">10년 안에 자녀에게 준 돈</b>은 더해서 계산해요. 집을 시가로 신고해 두면 나중에 팔 때 양도세에서 유리할 수 있어요.</p></div>
  <div class="box" style="padding:22px 28px"><div style="display:flex;gap:16px;align-items:center">{X}<p style="font-size:31px;color:#fff;font-weight:800;line-height:1.3">"돌아가시기 전에 미리 주면 줄어"</p></div>
   <p style="font-size:27px;color:#C8C8C8;line-height:1.5;margin-top:12px">자녀 등 상속인에게 준 재산은 <b style="color:#fff">10년</b>, 사위·며느리·손주처럼 상속인이 아닌 사람은 <b style="color:#fff">5년</b> 안의 것을 상속재산에 합쳐요.</p></div>
  <div class="box" style="padding:22px 28px;border-color:#FF6B6B"><div style="display:flex;gap:16px;align-items:center">{X}<p style="font-size:31px;color:#fff;font-weight:800;line-height:1.3">"현금으로 찾아 두면 행방을 몰라"</p></div>
   <p style="font-size:27px;color:#C8C8C8;line-height:1.5;margin-top:12px">돌아가시기 전 <b style="color:#FF6B6B">1년 안 2억원</b>, <b style="color:#FF6B6B">2년 안 5억원</b> 이상을 찾거나 처분했는데 쓴 곳을 못 밝히면 상속받은 것으로 추정해요. 병원비·수술비 영수증은 쓴 곳으로 인정돼요.</p></div>
 </div>
 <div class="src">출처: 국세청(2026.5.31), SBS Biz(2026.5.31·6.3), 뉴시스(2026.6.1). 2억·5억 기준은 예금, 부동산 등 재산 종류마다 따로 봐요.</div>""")

# 8 속설 10 부모가 낸 생명보험료 (비노 고민)
S.append(STY + f"""
 <p class="myth" style="margin-top:20px">속설 10 · "계약자·수익자를 자녀로 해 두면 상속세 없대"</p>
 {bino('think', 170, 'position:absolute;right:56px;top:140px;transform:rotate(6deg)')}
 <div class="verdict" style="margin-right:160px">{X}<h2>보험료를 <span class="y">누가 냈는지</span>를 봐요</h2></div>
 <p class="lead" style="margin-top:16px">서류에 자녀가 계약자로 적혀 있어도, 실제 보험료를 부모가 냈다면 부모를 계약자로 보고 사망보험금을 상속재산에 넣어요.</p>
 <table style="margin-top:22px;font-size:31px">
  <thead><tr><th style="width:44%">보험료를 실제로 낸 사람</th><th class="new">사망보험금은</th></tr></thead>
  <tbody>
   <tr><th style="color:#fff;font-weight:800">돌아가신 부모님</th><td><b style="color:#FF6B6B">상속재산</b>에 들어가요</td></tr>
   <tr><th style="color:#fff;font-weight:800">받는 자녀 본인</th><td>상속재산으로 보지 않아요</td></tr>
   <tr><th style="color:#fff;font-weight:800">조부모 등 다른 사람</th><td>낸 사람이 준 것으로 보고 <b style="color:#FFE45C">증여세</b></td></tr>
  </tbody>
 </table>
 <div class="box" style="margin-top:22px;padding:22px 30px">
  <p style="font-size:29px;color:#E0E0E0;line-height:1.5">중간에 계약자 명의를 바꿨다면 바꾸기 전과 후에 실제로 낸 사람을 각각 따져 비율을 나눠요. 상속을 포기해도 사망보험금을 받으면 상속세를 낼 수 있어요.</p>
 </div>
 <div class="box" style="margin-top:18px;padding:24px 30px;border-color:#FFE45C">
  <p style="font-size:32px;color:#fff;font-weight:800">부모님 증권에서 볼 곳</p>
  <p style="font-size:29px;color:#C8C8C8;line-height:1.55;margin-top:8px">계약자, 피보험자, 수익자 세 칸<br>보험료가 빠져나가는 통장의 주인</p>
 </div>
 <div class="src">출처: 국세청(2026.5.31), 경북매일(2026.6.1). 보험사·상품에 따라 증권 표기는 다를 수 있어요.</div>""")

# 9 마무리 (표지 질문의 답을 한 문장으로)
S.append(STY + f"""
 <h2 style="margin-top:36px">'생활비'라고 적어도<br><span class="r">쓴 곳</span>이 저축이면 증여예요</h2>
 <p class="lead" style="margin-top:16px">국세청은 메모가 아니라 <b>돈이 어디로 갔는지</b>를 봐요.</p>
 <div class="note" style="margin-top:40px;padding:36px 40px 40px;margin-right:60px">
  <div style="font-size:32px;margin-bottom:10px">가족끼리 돈 오갈 때 남겨 둘 것</div>
  <div class="ck" style="font-size:50px"><span>부모님 병원비 영수증</span><span>빌린 돈 차용증과 갚은 이체 내역</span><span>축의금 누구 하객 몫인지 메모</span><span>보험료 자동이체 통장 주인</span><span>10년 안에 준 돈 날짜·금액</span></div>
 </div>
 <p style="font-size:32px;margin-top:44px;color:#BDBDBD">주제별 보험·돈 노트 더 보기<br><b class="y" style="font-size:42px;font-weight:900">insusecretnote.com</b></p>
 <div class="src">일반 정보이며, 실제 과세 여부와 세액은 사안마다 달라요. 신고 전에는 국세청 홈택스나 세무 전문가에게 확인하세요.</div>""")

SLIDES = S

MOTION = {
    "2": {"dur": 5, "still_t": 4.8, "js": """
window.setT=function(t){
 for(let i=1;i<=10;i++){
  const e=$('#v'+i), m=e.querySelector('.vx,.vt'), a=c((t-0.2-i*0.22)/0.35), s=c((t-0.35-i*0.22)/0.3);
  e.style.opacity=0.25+0.75*eo(a);
  m.style.transform='scale('+(s<=0?0:(0.4+0.6*eb(s))*(1+0.3*(1-s)))+')';
 }
};"""},
}

CAPTION = """"생활비라고 적어 보내면
괜찮대" 들어 보셨죠

국세청이 유튜브에 도는
상속·증여 속설 10개를
직접 판정했어요

메모는 이름표일 뿐
돈이 어디에 쓰였는지를 봐요

엄카로 산 명품 가방
부모님이 낸 생명보험료
돌아가시기 전 찾은 현금
하나씩 정리했어요

부모님, 결혼 앞둔 형제에게
보내 주세요

#증여세 #상속세 #엄카
#가족간이체 #보험비밀노트"""
