# 캐러셀 c27 · 실손 갱신 노트 ① "내년 실손 9.2% 인상, 내 안내장 숫자는 왜 다르죠?" 갱신 안내장 읽는 법
# 배정: week-2026-12-28 plan 캐러셀 1번(자동 선택, carousel_days 2026-12-30). 릴스 ep62(12/28)와 같은 주제를 캐러셀로 깊게 확장
# 커뮤니티 키워드: "실손 갱신 폭탄"(카페·기사 제목 반복), "40대 됐더니 실손보험료 3만원→10만원 폭등…왜 이러죠?"(머니투데이 제목, 질문형 말투),
#   블라인드 "만 36세 3세대 실손 보험료가…", 클리앙 실손 갱신 글. 사람들 질문은 "평균 9.2%라는데 내 건 왜 더 올라요?"
# 구조 실험: 직전 3편(c24 적발 숫자·카드·달력, c25 계산 세 줄·금액표·영수증, c26 통지서·세 관문·두 칸·막대)과 다르게
#   '세대별 전년 대비 화살표 표 → 가입 시기 타임라인 → 갱신 주기별 누적 막대(움직이는 장) → 같은 9.2%가 갈리는 다섯 가지 →
#    4세대 할인·할증 다섯 칸 → 안내장 형광펜 세 줄 → 옛 실손 두 갈래(전환 할인·할인특약) → 체크'
#   문장 기법(총괄 지침 5장): 3번 역설(4장 "아무 일 없던 3년이 한 번에"), 6번 물리 단위(누적 막대), 8번 사물 시점(9장)
# 공식·교차 출처:
#  - 생명·손해보험협회 2026.12.23 발표(한국보험신문·헤럴드경제·톱스타뉴스·비즈워치·SBS Biz 같은 날 보도):
#      2027 평균 약 9.2%(2026 7.8%, +1.4%p), 1세대 8%대·2~4세대 9%대 / 2026 1세대 3%대·2세대 5%대·3세대 16%대·4세대 20%대
#      연도별 2022 14.2·2023 8.9·2024 1.5·2025 7.5·2026 7.8(헤럴드경제·톱스타뉴스), 갱신 주기 1세대 3~5년·2세대 1~3년·3·4세대 1년
#      평균이라 일률 적용 아님: 갱신 주기·종류, 연령·성별, 보험사별 손해율. 실제 수준은 갱신 안내장으로 확인
#  - 비즈워치 2026.12.24: 주기 긴 상품은 반영 안 된 인상분이 갱신 때 한꺼번에, 연령 증가분 추가, 4세대 할증 기준 보험료도 매년 갱신
#      (8% 가정 3년 26.0%·5년 46.9%는 직접 계산 1.08^3, 1.08^5)
#  - 세대 판매 기간: 톱스타뉴스 2026.12.23, KB Think 실손 가이드(1세대 ~2009.9, 2세대 2009.10~2017.3, 3세대 2017.4~2021.6, 4세대 2021.7~2026.5.5, 5세대 2026.5.6~)
#  - SBS Biz 2026.12.23: 60대 여성 1세대 월 17만6,982원(보험연구원, 6개 손보사 평균)에 단순 대입하면 19만원 넘음, 1·2세대는 이번에 안 오를 수도
#  - 4세대 할인·할증: 정책브리핑(금융위 2024.6.7), KB Think 4세대 안내(0원 5% 할인, 100만원 미만 없음, 100~150만원 100%, 150~300만원 200%, 300만원 이상 300%, 산정특례·장기요양 1·2등급 제외)
#  - 5세대 전환 할인·선택형 할인특약: 정책브리핑(금융위 2026.11.23), 머니투데이 2026.12.27(2013년 3월 이전 재가입 조건 없는 1·2세대, 3년 50%, 2027.5.22까지, 심사 없음,
#      60대 여성 1세대 17만6,982원 → 할인 2만1,620원 / 할인 없는 5세대 4만3,241원, 특약 옵션 1~3 모두 1세대 37%·2세대 27% 경감 기대, 철회·해지 1회)
# 넣지 않은 것: 3세대 5년 104%·4세대 3년 48% 또는 60%(매체마다 숫자 다름), 갱신 안내 발송 기한(공식 확인 못함), 11월 전환 건수(한 곳만)
from kit import bino
from covers import cover, layout_for

SERIES = "보험회사 몰래 적어둔 노트"
LABEL = "실손 갱신 노트 ①"
TOPIC = "2027년 실손보험료 평균 9.2% 인상과 갱신 안내장 읽는 법: 세대별 2026→2027(1세대 3%대→8%대·2세대 5%대→9%대·3세대 16%대→9%대·4세대 20%대→9%대)·연도별 추이·가입 시기로 세대 확인·갱신 주기별 누적(8% 가정 3년 26.0%·5년 46.9%)·같은 9.2%가 갈리는 다섯 가지·4세대 비급여 할인·할증·안내장 세 줄·1·2세대 5세대 전환 3년 50% 할인(2027.5.22까지)과 선택형 할인특약(37%·27%)"
SOURCES = ["https://www.insnews.co.kr/news/articleView.html?idxno=94621 (한국보험신문 2026.12.23 생명·손해보험협회 발표, 세대별·2026 비교·갱신 주기)",
           "https://biz.heraldcorp.com/article/10978674 (헤럴드경제 2026.12.23 연도별 인상률 추이·갱신 안내장 확인)",
           "https://www.topstarnews.net/news/articleView.html?idxno=16307889 (톱스타뉴스 2026.12.23 세대별 판매 기간·갱신 주기)",
           "https://news.bizwatch.co.kr/article/finance/2026/12/24/0019 (비즈워치 2026.12.24 갱신 주기 긴 상품 누적 반영·연령 증가분·할증 기준 보험료)",
           "https://biz.sbs.co.kr/amp/article/20000354673 (SBS Biz 2026.12.23 60대 1세대 19만원)",
           "https://kbthink.com/insurance-guide/actual-loss.html (KB Think 실손 1~5세대 판매 기간)",
           "https://www.korea.kr/news/policyNewsView.do?newsId=148930029 (정책브리핑 금융위 2024.6.7 4세대 비급여 할인·할증)",
           "https://kbthink.com/insurance/basics/4th-generation.html (KB Think 4세대 할인·할증 단계)",
           "https://www.korea.kr/multi/visualNewsView.do?newsId=148976288 (정책브리핑 금융위 2026.11.23 5세대 전환 할인·선택형 할인특약)",
           "https://www.mt.co.kr/finance/2026/12/27/2026122713381781746 (머니투데이 2026.12.27 전환 할인 대상·기한)",
           "https://www.mt.co.kr/finance/2024/09/14/2024091209425840086 (머니투데이 '40대 됐더니 실손보험료…왜 이러죠?', 주제 발굴용)"]

STY = """<style>
.gen{width:100%;border-collapse:separate;border-spacing:0 12px;margin-top:22px}
.gen td{background:#1C1C1C;border:none;padding:14px 22px;vertical-align:middle;font-size:30px}
.gen td:first-child{border-radius:18px 0 0 18px;width:170px;font-weight:900;color:#fff;font-size:33px}
.gen td:last-child{border-radius:0 18px 18px 0}
.gen .old{font-family:Kkakdugi,Paperlogy;font-size:46px;color:#8C8C8C;text-align:right;width:190px}
.gen .ar{font-size:40px;text-align:center;width:70px;font-weight:900}
.gen .nw{font-family:Kkakdugi,Paperlogy;font-size:58px;font-weight:700;width:200px}
.gen .tx{font-size:25px;color:#BDBDBD;line-height:1.35}
.gen th{font-size:24px;color:#8C8C8C;font-weight:700;padding:0 22px;border:none;text-align:right}
.trend{display:flex;align-items:flex-end;gap:14px;height:200px;margin-top:14px;padding:0 6px}
.trend .c{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%}
.trend .v{font-family:Kkakdugi,Paperlogy;font-size:34px;font-weight:700;color:#E0E0E0}
.trend .bar{width:70%;background:#3A3A3A;border-radius:10px 10px 0 0;margin-top:6px}
.trend .y{font-size:24px;color:#9E9E9E;font-weight:700;margin-top:8px}
.tl{position:relative;margin-top:40px}
.tl .it{display:flex;gap:24px;align-items:stretch;margin-bottom:16px}
.tl .dt{flex:none;width:250px;font-size:27px;font-weight:800;color:#BDBDBD;line-height:1.3;text-align:right;padding-top:16px}
.tl .card{flex:1;background:#1C1C1C;border:2px solid #2E2E2E;border-left:10px solid #FFE45C;border-radius:18px;padding:16px 26px}
.tl .card h3{font-size:36px;font-weight:900;color:#fff;line-height:1.25}
.tl .card p{font-size:27px;color:#BDBDBD;line-height:1.4;margin-top:4px}
.tl .card p b{color:#FFE45C;font-weight:800}
.stk{display:flex;flex-direction:column;gap:26px;margin-top:30px}
.stk .r{display:flex;align-items:center;gap:18px}
.stk .lb{flex:none;width:190px;font-size:30px;font-weight:900;color:#fff;line-height:1.25}
.stk .lb small{display:block;font-size:23px;color:#9E9E9E;font-weight:700}
.stk .tr{position:relative;flex:1;height:84px;display:flex;gap:6px}
.stk .seg{height:100%;border-radius:12px;background:#2A2A2A;border:2px dashed #3A3A3A;flex:1;position:relative}
.stk .seg.on{background:#7FB2FF;border:none}
.stk .seg.big{background:#FF6B6B;border:none}
.stk .seg span{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:Kkakdugi,Paperlogy;font-size:32px;font-weight:700;color:#121212}
.stk .ym{display:flex;gap:6px;margin-left:208px;margin-top:-14px}
.stk .ym span{flex:1;text-align:center;font-size:23px;color:#8C8C8C;font-weight:700}
.lv5{display:flex;gap:10px;margin-top:30px}
.lv5 .l{flex:1;border-radius:18px;padding:22px 8px 20px;text-align:center}
.lv5 .k{font-size:23px;font-weight:700;line-height:1.3;color:#BDBDBD}
.lv5 .v{font-family:Kkakdugi,Paperlogy;font-size:50px;font-weight:700;margin-top:10px;line-height:1}
.lv5 .d{font-size:22px;font-weight:800;margin-top:6px}
.paper{margin-top:34px;background:#F4F1E8;color:#222;border-radius:4px;padding:34px 40px 30px;box-shadow:0 16px 36px rgba(0,0,0,.65);transform:rotate(1deg);position:relative}
.paper .ttl{font-size:36px;font-weight:900;text-align:center;border-bottom:3px double #555;padding-bottom:12px}
.paper .ex{position:absolute;left:26px;top:-18px;background:#FF6B6B;color:#fff;font-size:22px;font-weight:900;border-radius:8px;padding:4px 12px;transform:rotate(-4deg)}
.paper .ln{display:flex;justify-content:space-between;align-items:center;font-size:29px;padding:13px 4px;border-bottom:2px solid #D3CEC0}
.paper .ln span:first-child{color:#666;font-weight:700}
.paper .ln b{font-weight:900}
.paper .hl{background:linear-gradient(transparent 38%,#FFE45C 38%,#FFE45C 88%,transparent 88%)}
.paper .tg{display:inline-flex;width:40px;height:40px;border-radius:50%;background:#1E5BD8;color:#fff;font-size:24px;font-weight:900;align-items:center;justify-content:center;margin-right:10px}
.three{display:flex;flex-direction:column;gap:14px;margin-top:34px}
.three .t{display:flex;gap:18px;align-items:flex-start}
.three .tg{flex:none;width:48px;height:48px;border-radius:50%;background:#1E5BD8;color:#fff;font-size:27px;font-weight:900;display:flex;align-items:center;justify-content:center}
.three p{font-size:28px;line-height:1.42;color:#D6D6D6}
.three p b{color:#fff;font-weight:800}
.two{display:flex;flex-direction:column;gap:20px;margin-top:30px}
.two .box{padding:26px 32px}
.two .hd{font-size:33px;font-weight:900;color:#FFE45C;line-height:1.3}
.two .hd small{font-size:25px;color:#9E9E9E;font-weight:700;margin-left:8px}
.two p{font-size:27px;line-height:1.45;color:#C8C8C8;margin-top:8px}
.two p b{color:#fff}
.cmp{display:flex;gap:12px;margin-top:14px}
.cmp div{flex:1;background:#121212;border-radius:14px;padding:12px 10px;text-align:center}
.cmp .k{font-size:22px;color:#9E9E9E;font-weight:700;line-height:1.3}
.cmp .v{font-family:Kkakdugi,Paperlogy;font-size:44px;font-weight:700;margin-top:4px;line-height:1.05}
</style>"""

S = []
# 1 표지 (A2 사진 위 + 제목 아래, 질문형)
S.append(cover(layout_for(27),
               "내년 실손 <span class=\"y\">9.2%</span> 인상<br>내 안내장 숫자는<br>왜 다르죠?",
               chip="실손 갱신 안내장 받기 전에",
               sub="평균은 평균일 뿐이에요. 갱신 주기와 나이가 숫자를 바꿔요",
               photo="photos/documents/pixabay_428338.jpg", accent="y"))

# 2 세대별 올해와 내년 (화살표 표) + 연도별 추이
S.append(STY + """
 <h2 style="margin-top:22px">올해와 <span class="y">반대로 움직인</span><br>세대가 있어요</h2>
 <table class="gen">
  <tr><th></th><th>2026년</th><th></th><th style="text-align:left">2027년</th><th></th></tr>
  <tr><td>1세대</td><td class="old">3%대</td><td class="ar r">↗</td><td class="nw r">8%대</td><td class="tx">올해보다 크게</td></tr>
  <tr><td>2세대</td><td class="old">5%대</td><td class="ar r">↗</td><td class="nw r">9%대</td><td class="tx">인상 폭 커짐</td></tr>
  <tr><td>3세대</td><td class="old">16%대</td><td class="ar b">↘</td><td class="nw b">9%대</td><td class="tx">두 자릿수에서 내려옴</td></tr>
  <tr><td>4세대</td><td class="old">20%대</td><td class="ar b">↘</td><td class="nw b">9%대</td><td class="tx">그래도 9%대</td></tr>
 </table>
 <p style="font-size:28px;color:#9E9E9E;font-weight:700;margin-top:18px">전체 평균 인상률, 2027년은 2022년 이후 가장 커요</p>
 <div class="trend">
  <div class="c"><span class="v">14.2</span><div class="bar" style="height:120px"></div><span class="y">2022</span></div>
  <div class="c"><span class="v">8.9</span><div class="bar" style="height:75px"></div><span class="y">2023</span></div>
  <div class="c"><span class="v">1.5</span><div class="bar" style="height:13px"></div><span class="y">2024</span></div>
  <div class="c"><span class="v">7.5</span><div class="bar" style="height:63px"></div><span class="y">2025</span></div>
  <div class="c"><span class="v">7.8</span><div class="bar" style="height:66px"></div><span class="y">2026</span></div>
  <div class="c"><span class="v" style="color:#FFE45C">9.2</span><div class="bar" style="height:78px;background:#FFE45C"></div><span class="y" style="color:#FFE45C">2027</span></div>
 </div>
 <div class="src">출처: 생명·손해보험협회 2026.12.23 발표(한국보험신문·헤럴드경제·톱스타뉴스 2026.12.23). 단위 %, 보험사 평균이라 모든 가입자에게 똑같이 적용되지 않아요.</div>""")

# 3 내 실손은 몇 세대 (가입 시기 타임라인)
S.append(STY + """
 <h2 style="margin-top:22px">내 실손은 몇 세대?<br><span class="y">처음 가입한 날</span>로 찾아요</h2>
 <div class="tl">
  <div class="it"><div class="dt">2009년 9월까지</div><div class="card"><h3>1세대</h3><p>보험료 바뀌는 주기 <b>3~5년</b></p></div></div>
  <div class="it"><div class="dt">2009년 10월<br>~2017년 3월</div><div class="card"><h3>2세대</h3><p>보험료 바뀌는 주기 <b>1~3년</b></p></div></div>
  <div class="it"><div class="dt">2017년 4월<br>~2021년 6월</div><div class="card"><h3>3세대</h3><p>보험료 바뀌는 주기 <b>매년</b></p></div></div>
  <div class="it"><div class="dt">2021년 7월<br>~2026년 5월 5일</div><div class="card"><h3>4세대</h3><p>보험료 바뀌는 주기 <b>매년</b>, 비급여 할인·할증 있음</p></div></div>
  <div class="it"><div class="dt">2026년 5월 6일부터</div><div class="card" style="border-left-color:#7FB2FF"><h3>5세대</h3><p>내년 평균 인상률은 따로 발표되지 않았어요</p></div></div>
 </div>
 <div class="box" style="margin-top:16px;font-size:27px;line-height:1.5;color:#D6D6D6;padding:24px 30px">1·2세대 주기는 상품과 가입 시기마다 달라요. 중간에 재가입한 계약은 지금 세대가 다를 수 있으니 <b style="color:#fff">증권이나 안내장의 상품명</b>으로 한 번 더 확인하세요.</div>
 <div class="src">출처: 톱스타뉴스(2026.12.23), KB Think 실손 1~5세대 안내, 한국보험신문(2026.12.23, 갱신 주기).</div>""")

# 4 갱신 주기별 누적 (움직이는 장)
S.append(STY + """
 <h2 style="margin-top:22px">아무 일 없던 3년이<br><span class="r">한 번에</span> 찍히는 집</h2>
 <p class="lead">매년 바뀌는 실손은 그해 몫만 오르지만, 3년·5년마다 바뀌는 실손은 <b>그동안 안 오른 몫이 갱신 때 한꺼번에</b> 반영될 수 있어요</p>
 <p style="font-size:26px;color:#9E9E9E;margin-top:20px;font-weight:700">매년 8%씩 오른다고 가정한 월 10만원 보험료</p>
 <div class="stk" id="stk">
  <div class="r"><span class="lb">매년 갱신<small>해마다 조금씩</small></span><div class="tr"><div class="seg on"><span>+8%</span></div><div class="seg on"><span>+8%</span></div><div class="seg on"><span>+8%</span></div></div></div>
  <div class="r"><span class="lb">3년 갱신<small>3년째에 몰아서</small></span><div class="tr"><div class="seg"></div><div class="seg"></div><div class="seg big"><span>+26.0%</span></div></div></div>
  <div class="ym"><span>1년차</span><span>2년차</span><span>3년차</span></div>
 </div>
 <div class="stat" style="margin-top:30px">
  <div class="box"><div class="k">3년 갱신 첫 안내장</div><div class="v r" id="n3">12만 5,971원</div><div class="d">+26.0%</div></div>
  <div class="box"><div class="k">5년 갱신 첫 안내장</div><div class="v r" id="n5">14만 6,933원</div><div class="d">+46.9%</div></div>
 </div>
 <div class="box" style="margin-top:24px;font-size:27px;line-height:1.5;color:#D6D6D6;padding:22px 30px">여기에 <b style="color:#fff">나이가 든 만큼</b> 오르는 몫이 더해져요. 그래서 1·2세대는 이번엔 그대로였다가 다음 갱신에 크게 찍힐 수 있어요.</div>
 <div class="src">출처: 비즈워치(2026.12.24), SBS Biz(2026.12.23). 금액은 1.08³, 1.08⁵로 직접 계산한 예시이고 실제 인상률은 해마다 달라요.</div>""")

# 5 같은 9.2%가 갈리는 다섯 가지
S.append(STY + """
 <h2 style="margin-top:22px">월 5만원이면 5만 4,600원?<br><span class="y">꼭 그렇지 않은</span> 다섯 가지</h2>
 <div class="rows" style="gap:14px;margin-top:26px">
  <div class="row"><div class="num">1</div><div><h3>갱신 주기</h3><p>3·4세대는 내년 갱신일에 바로, 1·2세대는 주기가 돌아오는 해에 몰아서</p></div></div>
  <div class="row"><div class="num">2</div><div><h3>나이</h3><p>병원 갈 일이 늘어나는 나이만큼 갱신 때 오르는 몫이 따로 붙어요</p></div></div>
  <div class="row"><div class="num">3</div><div><h3>성별</h3><p>같은 나이라도 성별에 따라 보험료와 인상 폭이 달라요</p></div></div>
  <div class="row"><div class="num">4</div><div><h3>보험사</h3><p>9.2%는 회사 평균이에요. 회사마다 실손 손해율이 달라요</p></div></div>
  <div class="row"><div class="num">5</div><div><h3>4세대 비급여 청구</h3><p>직전 1년 비급여 보험금에 따라 특약 보험료가 깎이거나 올라요</p></div></div>
 </div>
 <div class="note" style="margin-top:30px;font-size:29px;line-height:1.45;font-weight:700;padding:24px 34px">60대 여성 1세대 월 평균 17만 6,982원에 내년 평균을 단순 대입하면 19만원을 넘어요</div>
 <div class="src">출처: 한국보험신문·헤럴드경제(2026.12.23), 비즈워치(2026.12.24), SBS Biz(2026.12.23, 보험연구원 6개 손보사 평균). 보험사·상품에 따라 다를 수 있어요.</div>""")

# 6 4세대 비급여 할인·할증
S.append(STY + """
 <h2 style="margin-top:22px">4세대는 작년 병원 기록이<br><span class="r">비급여 보험료</span>를 바꿔요</h2>
 <p class="lead">갱신 전 1년 동안 받은 <b>비급여 보험금</b>으로 다섯 칸 중 하나가 정해져요</p>
 <div class="lv5">
  <div class="l" style="background:#1F3A28"><div class="k">0원</div><div class="v" style="color:#9BE3A8">5%</div><div class="d" style="color:#9BE3A8">할인</div></div>
  <div class="l" style="background:#262626"><div class="k">100만원<br>미만</div><div class="v" style="color:#E0E0E0">0</div><div class="d" style="color:#BDBDBD">그대로</div></div>
  <div class="l" style="background:#3E2A20"><div class="k">100만~<br>150만원</div><div class="v" style="color:#FFB07A">100%</div><div class="d" style="color:#FFB07A">할증</div></div>
  <div class="l" style="background:#4A2424"><div class="k">150만~<br>300만원</div><div class="v" style="color:#FF9C9C">200%</div><div class="d" style="color:#FF9C9C">할증</div></div>
  <div class="l" style="background:#5A1E1E"><div class="k">300만원<br>이상</div><div class="v" style="color:#FF6B6B">300%</div><div class="d" style="color:#FF6B6B">할증</div></div>
 </div>
 <div class="rows" style="gap:18px;margin-top:36px">
  <div class="row"><div class="num" style="background:#7FB2FF">!</div><div><h3>비급여 특약에만 붙어요</h3><p>급여 부분 보험료에는 할인·할증이 없어요</p></div></div>
  <div class="row"><div class="num" style="background:#7FB2FF">!</div><div><h3>쌓이지 않고 매년 다시 정해요</h3><p>올해 할증이어도 내년 1년 청구가 적으면 다시 내려가요</p></div></div>
  <div class="row"><div class="num" style="background:#7FB2FF">!</div><div><h3>빼고 계산하는 병원비</h3><p>산정특례 대상 질환, 장기요양 1·2등급 판정자의 의료비</p></div></div>
 </div>
 <div class="box" style="margin-top:28px;font-size:27px;line-height:1.5;color:#D6D6D6;padding:22px 30px">할인 칸이어도 <b style="color:#fff">기준 보험료 자체가 매년 갱신</b>돼서 내는 돈은 늘 수 있어요.</div>
 <div class="src">출처: 정책브리핑(금융위원회 2024.6.7), KB Think 4세대 실손 안내, 비즈워치(2026.12.24).</div>""")

# 7 안내장에서 볼 세 줄 (비노 돋보기)
S.append(STY + f"""
 {bino('search', 170, 'position:absolute;right:52px;top:118px;transform:rotate(6deg)')}
 <h2 style="margin-top:22px;margin-right:180px">안내장이 오면<br><span class="y">이 세 줄</span>에 형광펜</h2>
 <div class="paper">
  <span class="ex">예시</span>
  <div class="ttl">실손의료보험 갱신 안내</div>
  <div class="ln"><span><span class="tg">1</span>상품명</span><b class="hl">○○실손의료비보험(2012년 가입)</b></div>
  <div class="ln"><span><span class="tg">2</span>갱신일</span><b class="hl">2027년 ○월 ○일</b></div>
  <div class="ln"><span>보험기간</span><b>갱신일부터 3년</b></div>
  <div class="ln"><span><span class="tg">3</span>보험료</span><b class="hl">갱신 전 ○○원 → 갱신 후 ○○원</b></div>
  <div class="ln" style="border-bottom:none"><span>비급여 할인·할증</span><b>4세대만 표시</b></div>
 </div>
 <div class="three">
  <div class="t"><div class="tg">1</div><p><b>상품명과 가입 시기</b>로 몇 세대인지 확인해요. 1·2세대면 다음 장 두 갈래가 해당될 수 있어요</p></div>
  <div class="t"><div class="tg">2</div><p><b>갱신일</b>이 새 보험료가 처음 빠져나가는 날이에요. 주기가 몇 년인지도 같이 봐요</p></div>
  <div class="t"><div class="tg">3</div><p><b>갱신 전과 후 보험료</b>를 나란히 놓고 몇 %인지 계산해 봐요. 9.2%보다 크면 주기와 나이 몫이 함께 들어간 거예요</p></div>
 </div>
 <div class="src">보험사마다 안내장 양식이 달라요. 헤럴드경제·한국보험신문(2026.12.23): 실제 조정 수준은 갱신 안내장으로 확인.</div>""")

# 8 옛 실손이면 두 갈래
S.append(STY + """
 <h2 style="margin-top:22px">옛날 실손이라면<br><span class="y">따져 볼 두 갈래</span></h2>
 <div class="two">
  <div class="box"><div class="hd">① 5세대로 바꾸고 3년 반값<small>2027년 5월 22일까지</small></div>
   <p>2013년 3월 이전에 가입했고 <b>재가입 조건이 없는 1·2세대</b>가 대상이에요. 별도 심사 없이 바꾸고, 바꾼 뒤 3년간 5세대 보험료의 50%를 깎아 줘요</p>
   <div class="cmp"><div><div class="k">지금 1세대</div><div class="v">17만 6,982</div></div><div><div class="k">전환 할인 3년</div><div class="v b">2만 1,620</div></div><div><div class="k">할인 없는 5세대</div><div class="v">4만 3,241</div></div></div>
   <p style="font-size:24px;color:#9E9E9E">60대 여성 예시, 원/월. 도수치료 같은 비중증 비급여는 자기부담이 늘 수 있어요</p></div>
  <div class="box"><div class="hd">② 그대로 두고 일부 보장만 빼기<small>선택형 할인특약</small></div>
   <p>도수치료·체외충격파·비급여 주사제, 비급여 MRI, 자기부담률 20% 중에서 골라요. 셋 다 고르면 <b>1세대 약 37%, 2세대 약 27%</b> 보험료가 줄 것으로 기대돼요</p>
   <p style="font-size:24px;color:#9E9E9E">철회·해지는 한 번만 되고, 해지한 뒤 다시 넣을 수 없어요</p></div>
 </div>
 <div class="box" style="margin-top:20px;font-size:26px;line-height:1.5;color:#D6D6D6;padding:20px 30px">바꾸기 전에 물어볼 것: 내가 대상인지(내보험찾아줌), 최근 몇 년 무슨 치료로 청구했는지, 4년째 보험료, 청약철회 기간(최대 6개월)</div>
 <div class="src">출처: 정책브리핑(금융위원회 2026.11.23), 머니투데이(2026.12.27). 특정 상품을 권하는 내용이 아니에요.</div>""")

# 9 마무리 체크 (비노 멈춰)
S.append(f"""
 {bino('stop', 180, 'position:absolute;right:50px;top:120px;transform:rotate(6deg)')}
 <h2 style="margin-top:36px;margin-right:220px">자동이체가 먼저 알기 전에<br><span class="y">확인할 다섯 가지</span></h2>
 <div class="note" style="margin-top:34px;padding:34px 40px 38px;margin-right:60px">
  <div style="font-size:32px;margin-bottom:10px">우리 집 실손 전부</div>
  <div class="ck" style="font-size:44px"><span>처음 가입한 날로 세대 찾기</span><span>갱신 주기 몇 년인지</span><span>다음 갱신일 달력에 적기</span><span>갱신 전후 보험료 몇 %</span><span>1·2세대면 5월 22일 기한</span></div>
 </div>
 <p style="font-size:30px;margin-top:34px;color:#BDBDBD">옛날 실손 갖고 계신 부모님께 보내 주세요</p>
 <p style="font-size:30px;margin-top:14px;color:#BDBDBD">주제별 보험·돈 노트 더 보기 <b class="y" style="font-size:38px;font-weight:900">insusecretnote.com</b></p>
 <div class="src">일반 정보예요. 실제 보험료는 보험사가 보내는 갱신 안내장으로 확인하세요.</div>""")

SLIDES = S

MOTION = {
    "4": {"dur": 5, "still_t": 4.8, "js": """
window.setT=function(t){
 const rows=document.querySelectorAll('#stk .r');
 rows[0].querySelectorAll('.seg').forEach((s,k)=>{const a=c((t-0.3-k*0.5)/0.4);s.style.opacity=0.15+0.85*a;s.style.transform='scaleY('+(0.6+0.4*eb(a))+')';});
 rows[1].querySelectorAll('.seg').forEach((s,k)=>{
  if(k<2){s.style.opacity=c((t-0.3-k*0.5)/0.4)*0.9+0.1;}
  else{const a=c((t-1.6)/0.6);s.style.opacity=0.1+0.9*a;s.style.transform='scaleY('+(0.4+0.6*eb(a))+')';}
 });
 const f=(id,v,st)=>{const a=eo(c((t-st)/1.2));const n=Math.round(100000+(v-100000)*a);const man=Math.floor(n/10000),won=n%10000;$(id).textContent=man+'만 '+won.toLocaleString('ko-KR')+'원';};
 f('#n3',125971,2.0);f('#n5',146933,2.6);
};"""},
}

CAPTION = """평균 9.2% 오른다는데
내 안내장은 왜
숫자가 다를까요

3·4세대는 매년
1·2세대는 몇 년 치를
갱신 때 몰아서 반영해요

여기에 나이 몫과
보험사 차이가 더해져요

안내장에서는 세 줄만
상품명, 갱신일,
갱신 전후 보험료

옛날 실손 갖고 계신
부모님께 보내 주세요

#실손보험 #실손보험료인상
#실비보험 #갱신안내장
#보험비밀노트"""
