# 캐러셀 c25 · 가족 돈 노트 ① "1억 받으면 485만원, 2억이면 4배" 부모님께 받은 돈 금액별 증여세
# 배정: week-2026-12-21 plan 캐러셀 2번(본부장님 무응답 자동 선택, 12/25 금요일 배정)
# 커뮤니티 키워드: "부모님께 1억 받으면 증여세 얼마"(세무 가이드 글 제목·지식iN형 질문), "부모님한테 증여 얼마나 받았어"(블라인드),
#   금액별 증여세 계산 9초 쇼츠 2주 100만 회(plan 근거)
# precheck: plan 의 "5억원 8,730만원"은 누진공제 1천만원을 빼지 않은 계산이라 틀림. 국세청 세율로 다시 계산해 7,760만원으로 고침
# c16(12/4 상속·증여 속설 판정표)과 겹치지 않게 속설·생활비·차용증은 빼고 '금액별 세금 계산'만 다룸
# 구조 실험: 직전 3편(c22 판정표 → 사건 카드, c23 달력 → 두 열 표 → 비교 → 타임라인, c24 적발 숫자 → 카드 → 두 열 표 → 달력 → 두 갈래)과 다르게
#   '계산 세 줄 → 금액 계단 두 열 표(이번 주 디자인 실험) → 세율 계단 풀이 → 두 사람 비교(10년) → 전후 비교(혼인·출산) → 영수증 두 장(기한)'
# 공식·교차 출처:
#  - 국세청 상속증여세 세율·증여재산공제 안내(cntntsId=7960): 세율 10·20·30·40·50%, 누진공제 1천만·6천만·1억6천만·4억6천만원,
#      직계존속에게 받을 때 5천만원(미성년 2천만원), 배우자 6억원, 10년 합산 한도, 신고세액공제 2019년 이후 3%
#  - 국세청 가산세 안내(cntntsId=7729): 무신고 20%(부정 40%), 과소신고 10%, 납부지연 하루 10만분의 22
#  - 정책브리핑 2025.4.9: 받은 날이 속하는 달의 말일부터 3개월 안에 신고·납부, 홈택스 증여세 자동계산
#  - 세무가이드(guide.taxmedicenter.com 2026.11.23): 1억 485만원, 2억 1,940만원, 3억 3,880만원(같은 계산 교차 확인)
#  - 한국세정신문 2024.6.4 · 토스피드: 혼인·출산 증여재산공제 1억원(기본공제와 별도, 합쳐 1억5천만원, 혼인신고 전후 2년, 출생일부터 2년, 2024.1.1 이후)
#  - 2026년 세법개정에서 증여세 세율·공제 변경 없음: 충청일보 2026.12.21(국회 통과 2027년 세법), 안택스 칼럼 2026.12.23
# 넣지 않은 것: 세대생략 할증, 분납 조건, 기한 후 신고 감면율(이번에 원문 확인 못 함)
from kit import bino
from covers import cover, layout_for

SERIES = "보험회사 몰래 적어둔 노트"
LABEL = "가족 돈 노트 ①"
TOPIC = "부모님께 받은 돈 금액별 증여세(성인 자녀·10년 안 다른 증여 없음·기한 내 신고): 5천만 0원·7천만 194만·1억 485만·1.5억 970만·2억 1,940만·3억 3,880만·5억 7,760만·10억 2억1,825만원, 계산 세 줄(5천만원 공제·세율 5구간·3% 신고공제), 2억이 4배인 이유, 10년 합산(엄마 아빠는 한 사람), 혼인·출산 1억 추가, 기한 3개월과 늦으면 약 640만원"
SOURCES = ["https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7960 (국세청 증여세 세율·증여재산공제·신고세액공제)",
           "https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7729 (국세청 증여세 가산세)",
           "https://m.korea.kr/multi/visualNewsView.do?newsId=148941405 (정책브리핑 2025.4.9 신고기한 3개월)",
           "https://guide.taxmedicenter.com/parents-gift-tax-amount/ (세무가이드 2026.11.23 1억 485만원 등, 교차 확인)",
           "https://www.taxtimes.co.kr/news/article.html?no=264867 (한국세정신문 2024.6.4 혼인·출산 공제 1억원)",
           "https://toss.im/tossfeed/article/inheritance-and-gift-tax-01 (토스피드 혼인·출산 공제·10년 합산)",
           "https://www.ccdailynews.com/news/articleView.html?idxno=2457770 (충청일보 2026.12.21 국회 통과 세법, 증여세율 변경 없음)",
           "https://dasolahntax.com/columns/inheritance-tax-reform-2026-what-changed (안택스 2026.12.23 세율 변경 없음)",
           "https://www.teamblind.com/kr/post/부모님-한테-증여-얼마나-받았어-1x1zf60a (블라인드, 주제 발굴용)"]

STY = """<style>
.f3{display:flex;flex-direction:column;gap:22px;margin-top:46px}
.f3 .st{display:flex;align-items:center;gap:22px;background:#1C1C1C;border:2px solid #2E2E2E;border-radius:24px;padding:26px 30px}
.f3 .k{flex:none;width:70px;height:70px;border-radius:20px;background:#FFE45C;color:#121212;font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:38px;display:flex;align-items:center;justify-content:center}
.f3 b{display:block;font-size:37px;color:#fff;font-weight:800;line-height:1.3}
.f3 span{display:block;font-size:28px;color:#BDBDBD;line-height:1.42;margin-top:4px}
.ex{margin-top:48px;background:#FFF27A;color:#222;border-radius:6px;padding:30px 36px;transform:rotate(-1.2deg);box-shadow:0 14px 34px rgba(0,0,0,.6)}
.ex .h{font-size:30px;font-weight:900}
.ex .l{display:flex;justify-content:space-between;font-size:33px;font-weight:700;line-height:1.55}
.ex .l.t{border-top:3px solid #222;margin-top:8px;padding-top:8px;font-size:40px;font-weight:900}
.amt{width:100%;border-collapse:separate;border-spacing:0;margin-top:22px}
.amt th{text-align:left;padding:17px 0;border-bottom:2px solid #2E2E2E;vertical-align:middle;font-size:40px;color:#fff;font-weight:800;white-space:nowrap}
.amt th small{font-size:24px;color:#8C8C8C;font-weight:600;margin-left:10px}
.amt td{text-align:right;padding:17px 0;border-bottom:2px solid #2E2E2E;vertical-align:middle;white-space:nowrap}
.amt td .v{font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:66px;line-height:1;color:#FFE45C;letter-spacing:-.03em}
.amt td .u{font-size:28px;color:#FFE45C;font-weight:800;margin-left:6px}
.amt td .z{color:#8C8C8C}
.amt td .bar{display:inline-block;height:14px;border-radius:7px;background:#3A3A3A;margin-right:18px;vertical-align:middle}
.amt tr.hot th{color:#FF6B6B}.amt tr.hot td .v,.amt tr.hot td .u{color:#FF6B6B}
.stair{position:relative;height:430px;margin-top:40px}
.stair .s1{position:absolute;bottom:0;border-radius:14px 14px 0 0;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;padding-top:18px}
.stair .s1 .r{font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:54px;color:#121212;line-height:1}
.stair .s1 .g{font-size:22px;font-weight:800;color:#121212;margin-top:6px;text-align:center;line-height:1.3}
.brk{display:flex;flex-direction:column;gap:14px;margin-top:34px}
.brk .box{display:flex;justify-content:space-between;align-items:center;padding:22px 30px;font-size:31px;color:#D6D6D6}
.brk .box b{color:#fff;font-size:36px;font-weight:900}
.two{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:36px}
.two .box{padding:32px 28px 34px}
.two .who{font-size:30px;font-weight:900;color:#fff}
.two .tl{display:flex;flex-direction:column;gap:14px;margin-top:20px;font-size:29px;color:#C8C8C8;line-height:1.4}
.two .tl i{font-style:normal;display:inline-block;background:#2A2A2A;color:#9E9E9E;font-weight:800;font-size:22px;border-radius:8px;padding:2px 10px;margin-right:8px}
.two .res{margin-top:22px;border-top:2px solid #3A3A3A;padding-top:16px;font-size:26px;color:#9E9E9E;font-weight:700}
.two .res b{display:block;font-family:Kkakdugi,Paperlogy;font-size:66px;line-height:1.1;margin-top:4px}
.two .a .res b{color:#FFE45C}.two .b .res b{color:#FF6B6B}
.ba{width:100%;border-collapse:separate;border-spacing:0;margin-top:26px}
.ba th,.ba td{padding:22px 10px;border-bottom:2px solid #2E2E2E;text-align:right;vertical-align:middle;white-space:nowrap}
.ba thead th{font-size:26px;color:#9E9E9E;font-weight:700;border-bottom:3px solid #3A3A3A}
.ba thead th.n{color:#FFE45C}
.ba tbody th{text-align:left;font-size:38px;color:#fff;font-weight:800}
.ba td{font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:50px;color:#8C8C8C;text-decoration:line-through;text-decoration-thickness:3px}
.ba td.n{color:#FFE45C;text-decoration:none;font-size:58px}
.rc{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:36px}
.rc .p{background:#F4F1E8;color:#222;padding:28px 26px 30px;border-radius:4px;box-shadow:0 14px 30px rgba(0,0,0,.6)}
.rc .p:nth-child(1){transform:rotate(-1.5deg)}.rc .p:nth-child(2){transform:rotate(1.5deg)}
.rc .hd{font-size:28px;font-weight:900;text-align:center;border-bottom:3px dashed #999;padding-bottom:12px}
.rc .ln{display:flex;justify-content:space-between;font-size:25px;font-weight:700;line-height:1.5;margin-top:10px}
.rc .tt{border-top:3px solid #222;margin-top:14px;padding-top:12px;text-align:right}
.rc .tt small{display:block;font-size:22px;font-weight:800;color:#666}
.rc .tt b{font-family:Kkakdugi,Paperlogy;font-size:64px;line-height:1.1}
.rc .ok .tt b{color:#2B7A3D}.rc .ng .tt b{color:#C62828}
</style>"""

S = []
# 1 표지 (A1 사진 전면 + 하단 제목)
S.append(cover(layout_for(25),
               "1억 받으면 <span class=\"y\">485만원</span><br>2억이면<br>두 배 아니고 <span class=\"r\">4배</span>",
               chip="부모님께 받은 돈, 세금 얼마?",
               photo="photos/currency/pixabay_4669449.jpg", accent="y"))

# 2 계산 세 줄
S.append(STY + """
 <h2 style="margin-top:22px">증여세는<br><span class="y">세 줄이면 계산돼요</span></h2>
 <div class="f3">
  <div class="st"><div class="k">1</div><div><b>받은 돈에서 5천만원을 빼요</b><span>성인 자녀가 부모님께 받을 때, 10년 동안 합쳐서 5천만원까지</span></div></div>
  <div class="st"><div class="k">2</div><div><b>남은 금액에 세율을 곱해요</b><span>1억원까지 10%, 그 위로 5억원까지 20%, 10억원까지 30%</span></div></div>
  <div class="st"><div class="k">3</div><div><b>기한 안에 신고하면 3%를 빼 줘요</b><span>받은 달 말일부터 3개월 안에 신고·납부할 때</span></div></div>
 </div>
 <div class="ex">
  <div class="h">1억원을 받았다면</div>
  <div class="l"><span>1억원 빼기 5천만원</span><span>5천만원</span></div>
  <div class="l"><span>5천만원 × 10%</span><span>500만원</span></div>
  <div class="l t"><span>3% 빼고 낼 세금</span><span>485만원</span></div>
 </div>
 <div class="src">출처: 국세청 상속증여세 세율·증여재산공제 안내(신고세액공제 2019년 이후 3%), 정책브리핑(2025.4.9, 신고기한). 미성년 자녀는 공제가 2천만원이에요.</div>""")

# 3 금액 계단 두 열 표 (이번 주 디자인 실험, 움직이는 장)
S.append(STY + """
 <h2 style="margin-top:22px">받은 돈별 <span class="y">증여세 표</span></h2>
 <table class="amt" id="amt">
  <tr><th>5천만원</th><td><span class="v z" data-n="0">0</span><span class="u z">원</span></td></tr>
  <tr><th>7천만원</th><td><span class="v" data-n="194">194</span><span class="u">만원</span></td></tr>
  <tr><th>1억원</th><td><span class="v" data-n="485">485</span><span class="u">만원</span></td></tr>
  <tr><th>1억 5천만원</th><td><span class="v" data-n="970">970</span><span class="u">만원</span></td></tr>
  <tr class="hot"><th>2억원<small>1억원의 4배</small></th><td><span class="v" data-n="1940">1,940</span><span class="u">만원</span></td></tr>
  <tr><th>3억원</th><td><span class="v" data-n="3880">3,880</span><span class="u">만원</span></td></tr>
  <tr><th>5억원</th><td><span class="v" data-n="7760">7,760</span><span class="u">만원</span></td></tr>
  <tr class="hot"><th>10억원</th><td><span class="v" data-n="21825">21,825</span><span class="u">만원</span></td></tr>
 </table>
 <p style="font-size:27px;color:#BDBDBD;margin-top:18px;line-height:1.45">성인 자녀가 부모님께 받고, 10년 안에 받은 다른 돈이 없고, 기한 안에 신고한 경우예요.</p>
 <div class="src">국세청 세율로 계산했어요. 1억·2억·3억원은 세무가이드(2026.11.23) 계산과 같아요. 2026년 세법 개정에서 증여세율은 바뀌지 않았어요(충청일보 2026.12.21).</div>""")

# 4 왜 4배인가 (세율 계단, 비노)
S.append(STY + f"""
 {bino('money', 170, 'position:absolute;right:56px;top:120px;transform:rotate(6deg)')}
 <h2 style="margin-top:22px;margin-right:190px">2억원이<br><span class="r">4배</span>가 되는 이유</h2>
 <p class="lead" style="margin-right:190px">세율이 계단처럼 올라가서, <b>1억원을 넘는 부분</b>부터는 20%가 붙어요</p>
 <div class="stair">
  <div class="s1" style="left:0;width:182px;height:110px;background:#7FB2FF"><div class="r">10%</div><div class="g">1억원까지</div></div>
  <div class="s1" style="left:189px;width:182px;height:190px;background:#FFE45C"><div class="r">20%</div><div class="g">5억원까지</div></div>
  <div class="s1" style="left:378px;width:182px;height:270px;background:#FFB35C"><div class="r">30%</div><div class="g">10억원까지</div></div>
  <div class="s1" style="left:567px;width:182px;height:350px;background:#FF8A6B"><div class="r">40%</div><div class="g">30억원까지</div></div>
  <div class="s1" style="left:756px;width:180px;height:430px;background:#FF6B6B"><div class="r">50%</div><div class="g">그 위</div></div>
 </div>
 <p style="font-size:24px;color:#8C8C8C;margin-top:10px">공제를 뺀 뒤의 금액(과세표준) 기준</p>
 <div class="brk">
  <div class="box"><span>2억원 빼기 5천만원</span><b>1억 5천만원</b></div>
  <div class="box"><span>처음 1억원 × 10%</span><b>1,000만원</b></div>
  <div class="box"><span>넘는 5천만원 × 20%</span><b>1,000만원</b></div>
  <div class="box" style="border-color:#FF6B6B"><span>합계 2천만원에서 3% 빼면</span><b class="r">1,940만원</b></div>
 </div>
 <div class="src">출처: 국세청 상속증여세 세율 안내(5단계 누진세율).</div>""")

# 5 10년 합산, 두 사람 비교
S.append(STY + """
 <h2 style="margin-top:22px">같은 1억원인데<br><span class="r">세금이 두 배</span>인 집</h2>
 <div class="two">
  <div class="box a"><div class="who">A씨</div>
   <div class="tl"><span><i>11년 전</i>부모님께 5천만원</span><span><i>올해</i>부모님께 1억원</span><span>10년이 지나 예전 돈은 안 합쳐요</span></div>
   <div class="res">올해 낼 세금<b>485만원</b></div></div>
  <div class="box b"><div class="who">B씨</div>
   <div class="tl"><span><i>7년 전</i>부모님께 5천만원</span><span><i>올해</i>부모님께 1억원</span><span>합쳐서 1억 5천만원으로 계산해요</span></div>
   <div class="res">올해 낼 세금<b>970만원</b></div></div>
 </div>
 <div class="why" style="display:flex;flex-direction:column;gap:16px;margin-top:36px">
  <div class="box" style="font-size:31px;line-height:1.45;color:#D6D6D6">5천만원 공제는 <b style="color:#fff">10년에 한 번</b>이에요. 7년 전에 이미 다 썼어요</div>
  <div class="box" style="font-size:31px;line-height:1.45;color:#D6D6D6">엄마와 아빠는 <b style="color:#fff">한 사람으로</b> 봐요. 각각 5천만원씩이 아니에요</div>
  <div class="box" style="font-size:31px;line-height:1.45;color:#D6D6D6">10년은 <b style="color:#fff">이번에 받는 날부터 거꾸로</b> 세요. 날짜를 적어 두면 계산이 쉬워져요</div>
 </div>
 <div class="src">출처: 국세청 증여재산공제 안내(10년 합산 한도), 토스피드(부모는 한 사람으로 합산). B씨 예시는 7년 전 증여에 낸 세금이 없던 경우예요.</div>""")

# 6 혼인·출산 1억 추가
S.append(STY + """
 <h2 style="margin-top:22px">결혼·출산 앞뒤라면<br><span class="y">1억원을 더 빼 줘요</span></h2>
 <table class="ba">
  <thead><tr><th style="text-align:left">받은 돈</th><th>보통</th><th class="n">혼인·출산 공제</th></tr></thead>
  <tbody>
   <tr><th>1억 5천만원</th><td>970만</td><td class="n">0원</td></tr>
   <tr><th>2억원</th><td>1,940만</td><td class="n">485만</td></tr>
   <tr><th>3억원</th><td>3,880만</td><td class="n">1,940만</td></tr>
  </tbody>
 </table>
 <div class="rows" style="margin-top:34px">
  <div class="row"><div class="num">1</div><div><h3>혼인신고 전후 2년 안에</h3><p>부모님·조부모님께 받은 돈</p></div></div>
  <div class="row"><div class="num">2</div><div><h3>아이 출생일부터 2년 안에</h3><p>입양은 입양신고일부터 2년</p></div></div>
  <div class="row"><div class="num">3</div><div><h3>결혼과 출산 합쳐 평생 1억원</h3><p>기본 5천만원과 별도라 합치면 1억 5천만원까지</p></div></div>
 </div>
 <div class="src">출처: 한국세정신문(2024.6.4), 토스피드. 2024년 1월 1일 이후 받은 돈부터 적용돼요. 위 표는 10년 안 다른 증여가 없고 기한 안에 신고한 경우예요.</div>""")

# 7 기한 영수증 두 장
S.append(STY + """
 <h2 style="margin-top:22px">1억원 받고<br><span class="r">신고를 미루면</span></h2>
 <div class="rc">
  <div class="p ok"><div class="hd">3개월 안에 신고</div>
   <div class="ln"><span>산출세액</span><span>500만</span></div>
   <div class="ln"><span>신고세액공제 3%</span><span>빼기 15만</span></div>
   <div class="ln"><span>가산세</span><span>0</span></div>
   <div class="tt"><small>낼 세금</small><b>485만</b></div></div>
  <div class="p ng"><div class="hd">신고 안 하고 1년</div>
   <div class="ln"><span>산출세액</span><span>500만</span></div>
   <div class="ln"><span>무신고 가산세 20%</span><span>100만</span></div>
   <div class="ln"><span>납부지연 1년</span><span>약 40만</span></div>
   <div class="tt"><small>낼 세금</small><b>약 640만</b></div></div>
 </div>
 <div class="box" style="margin-top:44px;font-size:31px;line-height:1.5;color:#D6D6D6">기한은 <b style="color:#fff">받은 달의 말일부터 3개월</b>이에요. 12월 26일에 받았다면 <b style="color:#FFE45C">내년 3월 31일까지</b>예요.</div>
 <div class="box" style="margin-top:18px;font-size:31px;line-height:1.5;color:#D6D6D6">납부지연 가산세는 <b style="color:#fff">하루 단위</b>로 붙어요. 이미 늦었다면 하루라도 빨리 신고·납부할수록 덜 내요.</div>
 <div class="src">출처: 국세청 가산세 안내(무신고 20%, 납부지연 하루 10만분의 22), 정책브리핑(2025.4.9). 납부지연 가산세는 500만원 × 0.022% × 365일로 계산했어요.</div>""")

# 8 많이 묻는 질문
S.append(STY + """<style>.qa .box{padding:22px 30px}.qa .q{font-size:31px}.qa .a{font-size:27px;margin-top:6px}</style>
 <h2 style="margin-top:22px">많이 묻는 질문</h2>
 <div class="qa" style="gap:14px">
  <div class="box"><div class="q">5천만원 이하면 신고 안 해도 되나요?</div><div class="a">낼 세금은 0원이에요. 다만 나중에 받을 돈과 합쳐지니 신고해 두면 받은 날짜와 금액이 남아요.</div></div>
  <div class="box"><div class="q">세금은 누가 내요?</div><div class="a">돈을 받은 자녀가 신고하고 내요. 홈택스 증여세 자동계산으로 미리 금액을 볼 수 있어요.</div></div>
  <div class="box"><div class="q">미성년 아이 통장에 넣어 주면요?</div><div class="a">미성년 자녀는 10년 동안 2천만원까지 공제돼요. 성인이 되면 다시 5천만원이에요.</div></div>
  <div class="box"><div class="q">배우자끼리는요?</div><div class="a">부부 사이는 10년 동안 6억원까지 공제돼요.</div></div>
  <div class="box"><div class="q">생활비·병원비 보내 드린 것도요?</div><div class="a">사회 통념상 인정되는 생활비·교육비·병원비·축하금·명절 용돈은 비과세예요. 받아서 저축이나 집값에 쓰면 달라질 수 있어요.</div></div>
 </div>
 <div class="src">출처: 국세청 상속증여세 안내(증여재산공제), 정책브리핑(2025.4.9, 홈택스 자동계산·비과세). 개인 상황은 세무서나 세무사와 확인하세요.</div>""")

# 9 마무리 (비노)
S.append(f"""
 {bino('wow', 190, 'position:absolute;right:50px;top:120px;transform:rotate(6deg)')}
 <h2 style="margin-top:36px;margin-right:220px">부모님께 받기 전에<br><span class="y">적어 둘 다섯 가지</span></h2>
 <div class="note" style="margin-top:34px;padding:34px 40px 38px;margin-right:60px">
  <div style="font-size:32px;margin-bottom:10px">받는 날 전에</div>
  <div class="ck" style="font-size:44px"><span>10년 안에 받은 돈 합계</span><span>엄마 아빠 돈은 합쳐서 계산</span><span>혼인·출산 2년 안인지</span><span>받은 달 말일부터 3개월</span><span>홈택스 자동계산 돌려 보기</span></div>
 </div>
 <p style="font-size:30px;margin-top:34px;color:#BDBDBD">집 사거나 결혼 앞둔 형제에게 보내 주세요</p>
 <p style="font-size:30px;margin-top:14px;color:#BDBDBD">주제별 보험·돈 노트 더 보기 <b class="y" style="font-size:38px;font-weight:900">insusecretnote.com</b></p>
 <div class="src">일반 정보예요. 부동산·주식은 평가 방법이 달라 금액이 바뀔 수 있어요.</div>""")

SLIDES = S

MOTION = {
    "3": {"dur": 5, "still_t": 4.8, "js": """
window.setT=function(t){
 document.querySelectorAll('#amt tr').forEach((r,k)=>{
  const a=c((t-0.2-k*0.35)/0.7);const v=r.querySelector('.v');
  const n=Math.round(+v.dataset.n*eo(a));v.textContent=n.toLocaleString('ko-KR');
  r.style.opacity=0.12+0.88*c(a*2.5);r.style.transform='translateX('+(24*(1-eo(a)))+'px)';
 });
};"""},
}

CAPTION = """부모님께 1억 받으면
증여세는 485만원이에요

그럼 2억이면
970만원일까요
1,940만원이에요
두 배가 아니라 4배예요

1억 넘는 부분부터
세율이 20%라서 그래요

5천만원 공제는 10년에 한 번
엄마 아빠는 합쳐서 봐요
신고는 받은 달 말일부터
3개월 안이에요

집이나 결혼 앞둔 형제에게
보내 주세요

#증여세 #부모님증여
#증여세계산 #혼인출산공제
#보험비밀노트"""
