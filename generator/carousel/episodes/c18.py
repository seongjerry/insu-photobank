# 캐러셀 c18 · 직장인 돈 노트 ② "1월 월급명세서 열어 보기 전에" 2027년 1월부터 바뀌는 숫자 6개
# 배정: week-2026-12-07.json carousels 1번(자동 선택, 수요일 배정). 판매수수료 분급은 설계사 업계 이야기라(릴스 10번 자동 선택 제외와 같은 이유) 빼고,
#       12월 2일 본회의를 통과한 부양가족 소득요건 완화로 바꿈(부모님 보험료 공제와 바로 이어지는 소비자 쪽 변화)
# 커뮤니티 키워드: "월급명세서 열기도 겁나요", "월급 300만원인데 더 떼간다고?", "혼인신고 12월 안에 안 하면 못 받는"
#   (한국경제 2026.12.6 제목, 위드뉴스 직장인 반응 기사, 위키독스·블로그 '12월 안에 혼인신고' 글 다수, 2026.12.9 조사)
# 구조 실험: 직전 3편(c15 순서형, c16 판정표, c17 달력)과 다르게 '월급명세서 해부' 전개. 2장에서 명세서 한 장을 보여 주고 3~8장에서 줄마다 풀기
# 공식·교차 출처:
#  - 국민연금 9.5%→10%, 300만원 142,500→150,000원, 500만원 237,500→250,000원, 지역 연 18만·30만원, 2033년 13%:
#      한국경제 2026.12.6, 위키트리 2026.12.6, SBS Biz 2025.12.4(매년 0.5%p, 직장인 본인 0.25%p)
#  - 최저임금 10,700원(10,320원 대비 380원 3.7%), 월 2,236,300원(209시간), 일급 82,560→85,600원, 2027.1.1 적용:
#      고용노동부 보도자료(최저임금위원회 의결), 위키트리 2026.12.6, 한국경제 2026.12.6
#  - 건강보험료율 7.19% 동결, 재산 점수당 211.5원 동결: 정책브리핑 2026.9.11, 디지털데일리 2026.9.8
#  - 장기요양보험료율 0.9448%→0.9994%(5.78%), 건보료 대비 13.90%, 세대당 월평균 19,029→20,129원: 정책브리핑 2026.11.2, SBS Biz 2026.10.30
#  - 월세 세액공제 한도 1,000만→1,400만원, 총급여 8천만원 이하 무주택 근로자, 5,500만원 이하 17%·그 외 15%, 상한 238만·210만원,
#      2027.1.1 이후 지급 월세부터, 12.2 본회의 통과: 아시아경제 2026.12.1, 한국경제 2026.12.6, 국세신문 2026.12.3, 노컷뉴스 2026.12.3
#  - 혼인세액공제 2024.1.1~2026.12.31 혼인신고, 부부 각 50만원, 생애 1회, 접수일 기준, 신고한 해 세액에서 공제, 올해 말 종료:
#      뉴시스 2026.6.20, 세정일보 2025.1.20, 한국경제 2026.12.6(종료·현금 지원은 추진 단계), SBS Biz 2026.8.3(정부안 폐지)
#  - 부양가족 소득요건 100만→300만원, 근로소득만 총급여 500만→750만원(12.2 본회의 의결): 한국경제·위키트리 2026.12.6
#      적용 시점 2027년 1월 1일 이후 시작 과세기간(정부 문답서), 이번 1월 연말정산은 100만원 기준: 매일신문 2026.10.12
#  - 보장성 보험료 공제는 기본공제 대상자 요건: KB Think 2026.11.20(c17과 같은 출처)
# 2장 명세서의 건강보험·장기요양 금액은 위 요율로 계산한 예시(월 보수 300만원, 본인 부담분, 10원 미만 버림)
from kit import bino
from covers import cover, layout_for

SERIES = "보험회사 몰래 적어둔 노트"
LABEL = "직장인 돈 노트 ②"
TOPIC = "2027년 1월부터 바뀌는 숫자 6개: 국민연금 10%·건보료 7.19% 동결과 장기요양 0.9994%·최저임금 10,700원·월세 공제 1,400만원(2027 지급분)·혼인세액공제 2026.12.31 신고분까지·부양가족 소득요건 300만원"
SOURCES = ["https://hankyung.com/article/202612049551H (한국경제 2026.12.6 새해 달라지는 10가지)",
           "https://www.wikitree.co.kr/articles/1180812 (위키트리 2026.12.6 새해 달라지는 제도 7가지)",
           "https://biz.sbs.co.kr/amp/article/20000276355 (SBS Biz 2025.12.4 국민연금 보험료)",
           "https://moel.go.kr/news/enews/report/enewsView.do?news_seq=19659 (고용노동부 2027년 최저임금)",
           "https://www.wikitree.co.kr/articles/1180851 (위키트리 2026.12.6 최저임금 월 환산)",
           "https://www.korea.kr/news/policyNewsView.do?newsId=148971715 (정책브리핑 2026.9.11 건보료 동결)",
           "https://www.ddaily.co.kr/page/view/2026090814390305108 (디지털데일리 2026.9.8)",
           "https://www.korea.kr/news/policyNewsView.do?newsId=148974757 (정책브리핑 2026.11.2 장기요양보험료율)",
           "https://biz.sbs.co.kr/amp/article/20000343393 (SBS Biz 2026.10.30 장기요양)",
           "https://view.asiae.co.kr/article/2026120108214584099 (아시아경제 2026.12.1 월세 공제 1,400만원)",
           "https://intn.co.kr/news/articleView.html?idxno=3000709 (국세신문 2026.12.3 본회의 통과)",
           "https://www.nocutnews.co.kr/news/6616743 (노컷뉴스 2026.12.3)",
           "https://www.newsis.com/view/NISX20260619_0003676402 (뉴시스 2026.6.20 혼인세액공제 일몰)",
           "https://www.taxtimes.co.kr/mobile/article.html?no=268118 (세정일보 2025.1.20 혼인세액공제)",
           "https://biz.sbs.co.kr/amp/article/20000326284 (SBS Biz 2026.8.3 세제개편안)",
           "https://www.imaeil.com/page/view/2026101216002907263 (매일신문 2026.10.12 부양가족 소득요건 적용 시점)",
           "https://car.withnews.kr/?p=66347 (직장인 반응, 말투 참고)"]

STY = """<style>
.slip{background:#F4F1E8;color:#1E1E1E;border-radius:10px;padding:26px 34px 22px;margin-top:22px;box-shadow:0 16px 40px rgba(0,0,0,.55);transform:rotate(-1deg);position:relative}
.slip .t{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px solid #1E1E1E;padding-bottom:10px}
.slip .t b{font-size:38px;font-weight:900;letter-spacing:-.04em}
.slip .t span{font-size:24px;color:#555;font-weight:600}
.slip .ln{position:relative;display:grid;grid-template-columns:1.25fr 1fr 1fr .9fr;align-items:center;gap:6px;padding:12px 8px;border-bottom:1.5px dashed #B9B3A3;font-size:28px}
.slip .ln.h{font-size:22px;color:#6A6A6A;font-weight:700;border-bottom:2px solid #1E1E1E;padding:10px 8px}
.slip .ln .k{font-weight:800}
.slip .ln .n{font-family:Kkakdugi,Paperlogy;font-weight:700;text-align:right;font-size:31px}
.slip .ln .o{color:#8A8A8A;text-decoration:line-through;text-decoration-thickness:2px}
.slip .ln .d{text-align:right;font-weight:900;font-size:25px}
.slip .mk{position:absolute;left:-6px;right:-6px;top:6px;bottom:6px;background:#FFE45C;opacity:.75;transform-origin:left center;border-radius:6px;z-index:0}
.slip .ln > span{position:relative;z-index:1}
.slip .sum{display:flex;justify-content:space-between;padding:14px 8px 2px;font-size:30px;font-weight:900}
.pin{display:flex;gap:16px;align-items:center;margin-top:18px}
.pin .box{flex:1;padding:16px 22px}
.pin .box b{display:block;font-size:24px;color:#9E9E9E;font-weight:700}
.pin .box span{font-size:30px;color:#fff;font-weight:800;line-height:1.3}
.line{font-size:26px;color:#9E9E9E;font-weight:800;letter-spacing:.02em}
.ba{display:flex;align-items:center;gap:18px;margin-top:16px}
.ba .box{flex:1;text-align:center;padding:22px 10px}
.ba .k{font-size:25px;color:#9E9E9E;font-weight:700}
.ba .v{font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:66px;line-height:1.1;margin-top:4px;letter-spacing:-.02em}
.ba .ar{font-size:54px;color:#FFE45C;font-weight:900;flex:none}
.bar{display:flex;align-items:flex-end;gap:10px;height:210px;margin-top:18px;padding:0 6px}
.bar div{flex:1;background:#2E2E2E;border-radius:8px 8px 0 0;position:relative}
.bar div.on{background:#FFE45C}
.bar div i{position:absolute;left:0;right:0;top:-38px;text-align:center;font-style:normal;font-family:Kkakdugi,Paperlogy;font-size:26px;color:#BDBDBD}
.bar div.on i{color:#FFE45C;font-weight:700}
.yr{display:flex;gap:10px;padding:8px 6px 0}
.yr span{flex:1;text-align:center;font-size:22px;color:#8C8C8C;font-weight:700}
</style>"""

S = []
# 1 표지 (B1 제목 위 + 비노 가운데)
S.append(cover(layout_for(18),
               "1월 월급명세서<br>열어 보기 전에<br><span class=\"y\">바뀌는 숫자 6개</span>",
               chip="2027년 1월부터 달라지는 돈", pose="search", accent="y"))

# 2 월급명세서 해부 (움직이는 장)
S.append(STY + """
 <h2 style="margin-top:22px">월급 300만원이면<br>1월에 <span class="y">이 줄</span>이 바뀌어요</h2>
 <div class="slip">
  <div class="t"><b>급여명세서</b><span>2027년 1월 · 월 보수 3,000,000원</span></div>
  <div class="ln h"><span>공제 항목</span><span style="text-align:right">12월</span><span style="text-align:right">1월</span><span style="text-align:right">차이</span></div>
  <div class="ln" id="l1"><i class="mk"></i><span class="k">국민연금</span><span class="n o">142,500</span><span class="n">150,000</span><span class="d" style="color:#D93636">+7,500</span></div>
  <div class="ln" id="l2"><span class="k">건강보험</span><span class="n">107,850</span><span class="n">107,850</span><span class="d" style="color:#2F6FD6">동결</span></div>
  <div class="ln" id="l3"><i class="mk"></i><span class="k">장기요양</span><span class="n o">14,170</span><span class="n">14,990</span><span class="d" style="color:#D93636">+820</span></div>
  <div class="sum"><span>보험료 공제 합계</span><span id="sm">월 약 8,300원 더</span></div>
 </div>
 <div class="pin">
  <div class="box"><b>최저임금</b><span>시급 10,700원</span></div>
  <div class="box"><b>월세 공제 한도</b><span>1,400만원</span></div>
  <div class="box" style="border-color:#FF6B6B"><b>혼인세액공제</b><span class="r">12월 31일 끝</span></div>
 </div>
 <div class="box" style="margin-top:20px;padding:22px 30px;border-color:#FFE45C">
  <p style="font-size:30px;color:#fff;font-weight:800">월급이 그대로면 실수령액이 이만큼 줄어요</p>
  <p style="font-size:27px;color:#C8C8C8;line-height:1.5;margin-top:6px">한 해로 치면 약 10만원이에요. 월급이 오르면 연금·건보료도 같이 올라요. 소득세는 회사 세액표에 따라 따로 달라져요.</p>
 </div>
 <p style="font-size:26px;color:#BDBDBD;margin-top:14px">여기에 부모님 공제 기준까지, 다음 장부터 한 줄씩 풀어요.</p>
 <div class="src">국민연금: 한국경제·위키트리(2026.12.6). 건강보험·장기요양은 확정 요율(7.19%, 0.9994%)로 계산한 예시예요. 본인 부담분만, 10원 미만 버림. 소득세·비과세 수당은 빼고 계산했어요.</div>""")

# 3 국민연금
S.append(STY + """
 <p class="line" style="margin-top:22px">명세서 첫째 줄 · 국민연금</p>
 <h2 style="margin-top:8px">9.5% → <span class="y">10%</span><br>그리고 7년 더 올라요</h2>
 <table style="margin-top:22px;font-size:30px">
  <thead><tr><th style="width:34%">월 소득</th><th>지금</th><th>1월부터</th><th>한 해 더</th></tr></thead>
  <tbody>
   <tr><th style="color:#fff;font-weight:700">300만원</th><td>142,500원</td><td><b class="y">150,000원</b></td><td>9만원</td></tr>
   <tr><th style="color:#fff;font-weight:700">500만원</th><td>237,500원</td><td><b class="y">250,000원</b></td><td>15만원</td></tr>
  </tbody>
 </table>
 <p style="font-size:26px;color:#BDBDBD;margin-top:10px">직장인은 회사와 반씩 내서 본인 몫은 0.25%p만 올라요. 위 금액이 본인 부담분이에요.</p>
 <div class="bar">
  <div style="height:38%"><i>9.5</i></div><div class="on" style="height:44%"><i>10</i></div><div style="height:50%"><i>10.5</i></div><div style="height:56%"><i>11</i></div><div style="height:62%"><i>11.5</i></div><div style="height:68%"><i>12</i></div><div style="height:74%"><i>12.5</i></div><div style="height:80%"><i>13</i></div>
 </div>
 <div class="yr"><span>26</span><span style="color:#FFE45C">27</span><span>28</span><span>29</span><span>30</span><span>31</span><span>32</span><span>33</span></div>
 <div class="box" style="margin-top:20px;padding:20px 28px;border-color:#FF6B6B">
  <p style="font-size:30px;color:#fff;font-weight:800">회사 없는 지역가입자는 두 배</p>
  <p style="font-size:27px;color:#C8C8C8;line-height:1.5;margin-top:4px">보험료를 혼자 다 내서 같은 소득이면 한 해 18만원(300만원), 30만원(500만원)이 더 나가요. 프리랜서·자영업 부모님 고지서도 같이 봐 주세요.</p>
 </div>
 <div class="src">출처: 한국경제·위키트리(2026.12.6), SBS Biz(2025.12.4). 2033년 13%까지 매년 0.5%p씩 올라요.</div>""")

# 4 건강보험 동결 + 장기요양 인상
S.append(STY + """
 <p class="line" style="margin-top:22px">둘째·셋째 줄 · 건강보험과 장기요양</p>
 <h2 style="margin-top:8px">건보료는 <span class="b">그대로</span>인데<br>바로 밑 줄은 <span class="r">올라요</span></h2>
 <div class="stat" style="margin-top:24px">
  <div class="box" style="border-color:#7FB2FF"><div class="k">건강보험료율</div><div class="v b">7.19%</div><div class="d">올해와 같아요(동결)</div></div>
  <div class="box" style="border-color:#FF6B6B"><div class="k">장기요양보험료율</div><div class="v r">0.9994%</div><div class="d">0.9448%에서 5.78% 인상</div></div>
 </div>
 <div class="ba">
  <div class="box"><div class="k">세대당 월평균 장기요양보험료</div><div class="v" style="font-size:56px">19,029원</div></div>
  <span class="ar">→</span>
  <div class="box" style="border-color:#FFE45C"><div class="k">2027년</div><div class="v y" style="font-size:56px">20,129원</div></div>
 </div>
 <div class="rows" style="margin-top:22px;gap:14px">
  <div class="row"><span class="num">1</span><div><h3>왜 따로 오르나요</h3><p>장기요양보험료는 건보료와 같이 걷지만 요율을 따로 정해요. 건보료 대비 13.90%까지 올라왔어요</p></div></div>
  <div class="row"><span class="num">2</span><div><h3>지역가입자 재산 몫도 그대로</h3><p>재산보험료 점수당 금액 211.5원도 동결이에요</p></div></div>
  <div class="row"><span class="num">3</span><div><h3>이 돈은 어디에 쓰이나요</h3><p>요양등급을 받은 분의 방문요양·요양원 비용에 쓰여요. 등급을 받아야 쓸 수 있어요</p></div></div>
 </div>
 <div class="src">출처: 정책브리핑(2026.9.11, 2026.11.2), SBS Biz(2026.10.30), 디지털데일리(2026.9.8)</div>""")

# 5 최저임금
S.append(STY + """
 <p class="line" style="margin-top:22px">알바하는 자녀, 가게 하는 부모님이라면</p>
 <h2 style="margin-top:8px">최저임금 <span class="y">10,700원</span><br>월급으로는 223만6,300원</h2>
 <table style="margin-top:22px;font-size:30px">
  <thead><tr><th style="width:30%"></th><th>2026년</th><th>2027년</th><th>차이</th></tr></thead>
  <tbody>
   <tr><th style="color:#fff;font-weight:700">시급</th><td>10,320원</td><td><b class="y">10,700원</b></td><td>+380원</td></tr>
   <tr><th style="color:#fff;font-weight:700">일급 8시간</th><td>82,560원</td><td><b class="y">85,600원</b></td><td>+3,040원</td></tr>
   <tr><th style="color:#fff;font-weight:700">월 209시간</th><td>2,156,880원</td><td><b class="y">2,236,300원</b></td><td>+79,420원</td></tr>
  </tbody>
 </table>
 <p style="font-size:26px;color:#BDBDBD;margin-top:10px">월 209시간은 주 40시간에 유급 주휴를 더한 기준이에요. 인상률 3.7%, 업종 구분 없이 모든 사업장이 같아요.</p>
 <div class="box" style="margin-top:22px;padding:22px 30px;border-color:#FFE45C">
  <p style="font-size:30px;color:#fff;font-weight:800">1월 명세서에서 근로계약서와 맞춰 볼 4가지</p>
  <div class="rows" style="margin-top:14px;gap:10px">
   <div class="row"><span class="num" style="width:52px;height:52px;font-size:28px">1</span><div><h3 style="font-size:31px">임금 기간과 지급일</h3></div></div>
   <div class="row"><span class="num" style="width:52px;height:52px;font-size:28px">2</span><div><h3 style="font-size:31px">근로시간(주휴 포함인지)</h3></div></div>
   <div class="row"><span class="num" style="width:52px;height:52px;font-size:28px">3</span><div><h3 style="font-size:31px">시급이 10,700원 아래인 줄은 없는지</h3></div></div>
   <div class="row"><span class="num" style="width:52px;height:52px;font-size:28px">4</span><div><h3 style="font-size:31px">공제 내역(4대보험·세금)</h3></div></div>
  </div>
 </div>
 <div class="src">출처: 고용노동부(최저임금위원회 의결), 위키트리·한국경제(2026.12.6). 2027년 1월 1일부터 적용돼요.</div>""")

# 6 월세 공제 1,400만원
S.append(STY + """
 <p class="line" style="margin-top:22px">월세 사는 직장인</p>
 <h2 style="margin-top:8px">월세 공제 한도 <span class="y">1,400만원</span><br><span class="r">이번 연말정산은 아니에요</span></h2>
 <div class="ba">
  <div class="box"><div class="k">지금(올해 낸 월세)</div><div class="v">1,000만원</div></div>
  <span class="ar">→</span>
  <div class="box" style="border-color:#FFE45C"><div class="k">2027년 1월 1일 이후 낸 월세</div><div class="v y">1,400만원</div></div>
 </div>
 <table style="margin-top:22px;font-size:29px">
  <thead><tr><th style="width:42%">총급여</th><th>공제율</th><th>한도 꽉 채우면</th></tr></thead>
  <tbody>
   <tr><th style="color:#fff;font-weight:700">5,500만원 이하</th><td>17%</td><td><b class="y">238만원</b></td></tr>
   <tr><th style="color:#fff;font-weight:700">5,500만~8,000만원</th><td>15%</td><td><b class="y">210만원</b></td></tr>
  </tbody>
 </table>
 <div class="box" style="margin-top:22px;padding:22px 30px">
  <p style="font-size:30px;color:#fff;font-weight:800">월세 110만원, 공제율 17%라면</p>
  <p style="font-size:28px;color:#C8C8C8;line-height:1.5;margin-top:6px">한 해 1,320만원을 내요. 지금은 1,000만원까지만 쳐서 170만원, 2027년 낸 월세부터는 224만4천원까지 돌려받을 수 있어요.</p>
 </div>
 <div class="note" style="margin-top:22px;font-size:30px;padding:20px 30px;margin-right:60px">무주택, 총급여 8천만원 이하 근로자 기준. 12월 2일 국회를 통과했어요.</div>
 <div class="src">출처: 아시아경제(2026.12.1), 한국경제(2026.12.6), 국세신문·노컷뉴스(2026.12.3). 주택·소득 요건을 채워야 해요.</div>""")

# 7 혼인세액공제
S.append(STY + """
 <p class="line" style="margin-top:22px">결혼했거나 결혼 앞둔 커플</p>
 <h2 style="margin-top:8px">혼인세액공제는<br><span class="r">12월 31일 신고분</span>까지</h2>
 <div class="stat" style="margin-top:24px">
  <div class="box" style="border-color:#FFE45C"><div class="k">부부 각자</div><div class="v y">50만원</div><div class="d">합쳐서 100만원 세액공제</div></div>
  <div class="box"><div class="k">대상 혼인신고</div><div class="v" style="font-size:44px;line-height:1.35;margin-top:14px">2024.1.1<br>~2026.12.31</div><div class="d">올해 말로 끝나요</div></div>
 </div>
 <div class="qa" style="gap:12px;margin-top:24px">
  <div class="box"><div class="q">결혼식은 했는데 신고는 아직이에요</div><div class="a">기준은 결혼식이 아니라 혼인신고서를 구청·주민센터에 접수한 날이에요. 기간 안에 접수해야 해요.</div></div>
  <div class="box"><div class="q">언제 돌려받나요?</div><div class="a">혼인신고를 한 해의 소득세에서 빼요. 올해 신고했다면 다가오는 1월 연말정산이에요. 낸 세금이 있어야 빠지고, 생애 한 번만 돼요.</div></div>
  <div class="box"><div class="q">내년엔 대신 다른 지원이 있나요?</div><div class="a">현금 지원으로 바꾸는 안이 추진 중이에요. 금액과 시기는 아직 확정 전이라 확정되면 따로 정리할게요.</div></div>
 </div>
 <div class="src">출처: 뉴시스(2026.6.20), 세정일보(2025.1.20), 한국경제(2026.12.6), SBS Biz(2026.8.3)</div>""")

# 8 부양가족 소득요건 (비노 체크)
S.append(STY + f"""
 {bino('check', 180, 'position:absolute;right:52px;top:126px;transform:rotate(6deg)')}
 <p class="line" style="margin-top:22px;margin-right:190px">부모님 보험료 내 드리는 자녀</p>
 <h2 style="margin-top:8px;margin-right:190px">부모님 소득 기준<br>100만원 → <span class="y">300만원</span></h2>
 <table style="margin-top:26px;font-size:30px">
  <thead><tr><th style="width:44%">부양가족 소득 기준</th><th>지금</th><th class="new">바뀐 뒤</th></tr></thead>
  <tbody>
   <tr><th style="color:#fff;font-weight:700">연 소득금액</th><td>100만원 이하</td><td><b class="y">300만원 이하</b></td></tr>
   <tr><th style="color:#fff;font-weight:700">근로소득만 있을 때 총급여</th><td>500만원 이하</td><td><b class="y">750만원 이하</b></td></tr>
  </tbody>
 </table>
 <div class="box" style="margin-top:24px;padding:22px 30px;border-color:#FFE45C">
  <p style="font-size:30px;color:#fff;font-weight:800">이게 보험료랑 무슨 상관이냐면</p>
  <p style="font-size:28px;color:#C8C8C8;line-height:1.5;margin-top:6px">부모님 보장성 보험료를 내가 공제받으려면 부모님이 내 기본공제 대상이어야 해요. 일하시면서 소득이 조금 있는 부모님도 기준 안에 들어올 수 있어요.</p>
  <p style="font-size:28px;color:#fff;line-height:1.5;margin-top:10px;font-weight:700">보장성 보험료 공제: 연 100만원까지 12%(지방소득세 포함 13.2%)</p>
 </div>
 <div class="box" style="margin-top:16px;padding:22px 30px;border-color:#FF6B6B">
  <p style="font-size:30px;color:#fff;font-weight:800">다가오는 1월 연말정산은 옛 기준</p>
  <p style="font-size:28px;color:#C8C8C8;line-height:1.5;margin-top:6px">2027년 소득부터 적용돼요. 올해 소득을 정산하는 1월에는 100만원 기준 그대로예요. 나이 요건(부모님 만 60세 이상)은 바뀌지 않아요.</p>
 </div>
 <div class="src">출처: 한국경제·위키트리(2026.12.6, 12월 2일 본회의 의결), 매일신문(2026.10.12, 정부 문답서 적용 시점), KB Think(2026.11.20)</div>""")

# 9 마무리
S.append("""
 <h2 style="margin-top:36px">1월 명세서가 줄어 보여도<br><span class="y">미리 알면</span> 덜 놀라요</h2>
 <p class="lead" style="margin-top:16px">빠져나가는 돈은 정해졌고, 챙길 돈은 날짜가 있어요.</p>
 <div class="note" style="margin-top:36px;padding:34px 40px 38px;margin-right:60px">
  <div style="font-size:32px;margin-bottom:10px">12월 안에 볼 것</div>
  <div class="ck" style="font-size:48px"><span>혼인신고 12월 31일까지</span><span>부모님 연금 고지서 확인</span><span>알바 자녀 시급 10,700원</span><span>월세 계약서·이체 내역 보관</span><span>1월 명세서 공제 줄 대조</span></div>
 </div>
 <p style="font-size:30px;margin-top:36px;color:#BDBDBD">다음 노트: 이사 나온 전셋집, 보증보험료 돌려받는 법</p>
 <p style="font-size:30px;margin-top:14px;color:#BDBDBD">주제별 보험·돈 노트 더 보기 <b class="y" style="font-size:38px;font-weight:900">insusecretnote.com</b></p>
 <div class="src">일반 정보이며, 실제 금액은 사람마다 달라요. 정확한 금액은 회사 담당자나 국세청·공단에 확인하세요.</div>""")

SLIDES = S

MOTION = {
    "2": {"dur": 5, "still_t": 4.8, "js": """
window.setT=function(t){
 const mk=document.querySelectorAll('.slip .mk');
 mk.forEach((e,i)=>{const a=c((t-0.5-i*1.0)/0.5);e.style.transform='scaleX('+eo(a)+')';});
 [['#l1',0.5],['#l3',1.5]].forEach(([id,st])=>{const d=$(id).querySelector('.d');const a=c((t-st-0.3)/0.3);d.style.opacity=a;d.style.transform='scale('+(0.6+0.4*eb(a))+')';});
 const s=$('#sm');const a=c((t-2.6)/0.4);s.style.opacity=a;s.style.color='#D93636';
 document.querySelectorAll('.pin .box').forEach((e,i)=>{const b=c((t-3.1-i*0.3)/0.4);e.style.opacity=0.15+0.85*eo(b);e.style.transform='translateY('+(18*(1-eo(b)))+'px)';});
};"""},
}

CAPTION = """1월 월급명세서
왜 줄었지 하기 전에

국민연금 9.5%에서 10%
월급 300만원이면
매달 7,500원 더

건보료는 동결인데
장기요양은 5.78% 올라요

최저임금 10,700원
월세 공제 한도 1,400만원
혼인세액공제는 12월 31일
신고분까지예요

부모님 공제 소득 기준도
300만원으로 넓어져요

월급명세서 받는 가족에게
보내 주세요

#2027달라지는것 #월급명세서
#국민연금인상 #혼인세액공제
#보험비밀노트"""
