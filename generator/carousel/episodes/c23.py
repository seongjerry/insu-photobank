# 캐러셀 c23 · 아이 키우는 돈 노트 ① "12월 31일생과 1월 1일생, 받는 돈이 달라요" 2027년 출생아 아이맞이지원금
# 배정: 이번 주(12/21) plan 이 아직 없어 직접 선정. 지난주 캐러셀 후보 3번(예비, 8점)과 같은 주제이고
#   총괄 지침 4장 '아직 안 써 본 영역' 중 '출산 지원금 개편'(12월 14일 추가)에서 가져옴
# 커뮤니티 키워드: "하루 빨리 태어나면 3천만원 못 받아?"(맘카페 부글부글, SBS Biz 2026.8.31),
#   "분만예정일도 맞춰야 하는 건지", "1월생 소급 되나요", "예정일이 12월 말인데" (임신·출산 커뮤니티, 2026.12.21 조사)
# 후보 점수: ① 2027 출생아 지원 하루 차이 9점 ② 보험료 미납 실효·부활(SBS Biz 취재여담 12월) 8점 ③ 송년회 음주 사고부담금 8점
# 구조 실험: 직전 3편(c20 결제 방법 세 갈래, c21 질문에 차례로 답하기, c22 판정표 → 사건 카드)과 다르게
#   '하루 차이 달력 두 장 → 금액 두 열 표(이번 주 디자인 실험: 왼쪽 항목, 오른쪽 금액 크게) → 나이별 비교 → 타임라인 → 정해진 것/아직인 것'
# 공식·교차 출처:
#  - 대한민국 정책브리핑 2026.12.4(보건복지부 2027 예산 확정): 7월 개편 시행, 2027.1.1 출생아부터 소급, 1~6월생은 기존 급여 먼저 받고 7월 이후 차액 일괄,
#      아동기본수당 13세 미만 월 20만원(우대 30만원, 절반 현금), 0~1세 가정보육 월 30만원 현금 추가, 아이맞이 1,000/1,200/1,500만원·우대 500만원 추가·분기별 4회,
#      소급 위해 2,389억원 증액
#  - 경향신문 2026.12.3: 12월 2일 국회 본회의 의결, 아동수당·부모급여·첫만남이용권 통합, 2027.7 시행, 1~6월생 소급, 상반기 출생아는 기존 급여 먼저·차액 나중
#  - 복지로(연합뉴스 2026.8.28)·머니투데이 2026.8.28: 아동기본수당 현금 10만원+지역사랑상품권 10만원(우대 15+15), 아이맞이 현금(사용처·기한 제한 없음),
#      수도권 가정보육 첫째 12세까지 현행보다 1,280만원, 우대지역 3,028만원 더(복지부 8월 발표 계산), 우대지역은 행안부 지방우대지수 기준, 시행 전 아동수당법 개정
#  - 지금 제도: 정책브리핑 2026.1.14 부모급여 0세 월 100만원·1세 월 50만원 / 복지로 2026.4.24 아동수당 월 10만원·9세 미만(2030년까지 매년 1세씩) /
#      비건뉴스 2026.11.5·머니투데이 2026.8.28 첫만남이용권 첫째 200만원·둘째 이상 300만원 바우처, 사용기한 2년
#  - 출생신고 1개월: 가족관계의 등록 등에 관한 법률 제44조
# 넣지 않은 것: 신청 창구·서류(12월 기준 공고 전), 우대지역 목록, 차액 산식, 4회 지급 월, 아동기본수당의 기존 출생아 적용 여부(발표 문구가 갈림)
from kit import bino
from covers import cover, layout_for

SERIES = "보험회사 몰래 적어둔 노트"
LABEL = "아이 키우는 돈 노트 ①"
TOPIC = "12월 31일생과 1월 1일생·2027년 1월 출생아부터 아이맞이지원금(첫째 1,000만원·둘째 1,200만원·셋째 1,500만원·우대지역 500만원 추가·분기 4회 현금)·아동기본수당 13세 미만 월 20만원(우대 30만원, 절반 현금)·0~1세 가정보육 30만원·7월 시행 1~6월생 차액 소급·지금 제도(첫만남 200만원 바우처·부모급여 100만/50만원·아동수당 10만원)·정해진 것과 아직인 것"
SOURCES = ["https://www.korea.kr/news/policyNewsView.do?newsId=148977274 (정책브리핑 2026.12.4 복지부 2027 예산 확정)",
           "https://www.khan.co.kr/article/202612031647001/ (경향신문 2026.12.3 아동기본수당·아이맞이지원금 1월 출생아부터)",
           "https://www.bokjiro.go.kr/ssis-tbu/cms/pc/news/news/1310283_1114.html (복지로·연합뉴스 2026.8.28 개편안)",
           "https://www.mt.co.kr/article/2026082818032130294 (머니투데이 2026.8.28 개편안·현행 금액)",
           "https://www.korea.kr/news/policyNewsView.do?newsId=148957936 (정책브리핑 2026.1.14 2026년 부모급여)",
           "https://www.bokjiro.go.kr/ssis-tbu/cms/pc/news/news/1309692_1114.html (복지로 2026.4.24 아동수당 9세 미만)",
           "https://www.vegannews.co.kr/news/article.html?no=401119 (비건뉴스 2026.11.5 첫만남이용권)",
           "https://biz.sbs.co.kr/amp/article/20000331798 (SBS Biz 2026.8.31 맘카페 반응, 주제 발굴용)",
           "https://www.wikitree.co.kr/articles/1156508 (위키트리 2026.9.1 기준일 1월 1일 검토 지시)"]

STY = """<style>
.cal{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:30px}
.cal .c{background:#1C1C1C;border:2px solid #2E2E2E;border-radius:28px;overflow:hidden}
.cal .c.n{border:3px solid #FFE45C}
.cal .hd{background:#2A2A2A;text-align:center;font-size:28px;font-weight:800;color:#BDBDBD;padding:12px 0}
.cal .c.n .hd{background:#FFE45C;color:#121212}
.cal .dd{text-align:center;font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:180px;line-height:1.05;color:#fff;padding-top:14px}
.cal .c.n .dd{color:#FFE45C}
.cal .wk{text-align:center;font-size:26px;color:#9E9E9E;font-weight:700}
.cal ul{list-style:none;padding:26px 22px 32px;display:flex;flex-direction:column;gap:18px}
.cal li{font-size:30px;line-height:1.38;color:#E0E0E0;padding-left:22px;position:relative}
.cal li:before{content:"";position:absolute;left:0;top:14px;width:10px;height:10px;border-radius:50%;background:#6A6A6A}
.cal .c.n li:before{background:#FFE45C}
.cal li b{color:#fff;font-weight:800}
.amt{width:100%;border-collapse:separate;border-spacing:0;margin-top:26px}
.amt th{font-size:38px;color:#fff;font-weight:800;text-align:left;padding:24px 0;border-bottom:2px solid #2E2E2E;vertical-align:middle}
.amt th small{display:block;white-space:nowrap;font-size:24px;color:#9E9E9E;font-weight:600;margin-top:4px}
.amt td{text-align:right;padding:24px 0;border-bottom:2px solid #2E2E2E;vertical-align:middle;white-space:nowrap}
.amt td .v{font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:100px;line-height:1;color:#FFE45C;letter-spacing:-.03em}
.amt td .u{font-size:34px;color:#FFE45C;font-weight:800;margin-left:6px}
.amt tr.plus td .v,.amt tr.plus td .u{color:#7FB2FF}
.qt{display:flex;gap:10px;margin-top:22px}
.qt>div{flex:1;background:#1C1C1C;border:2px solid #2E2E2E;border-radius:18px;text-align:center;padding:20px 4px}
.qt .k{font-size:22px;color:#9E9E9E;font-weight:700}
.qt .v{font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:54px;color:#fff;margin-top:2px}
.cmp{width:100%;border-collapse:separate;border-spacing:0;margin-top:24px;table-layout:fixed}
.cmp th,.cmp td{font-size:30px;line-height:1.4;padding:26px 12px;border-bottom:2px solid #2E2E2E;vertical-align:top;text-align:left}
.cmp thead th{font-size:29px;color:#BDBDBD;font-weight:900;border-bottom:3px solid #3A3A3A}
.cmp thead th.new{color:#FFE45C;border-bottom:3px solid #FFE45C}
.cmp tbody th{font-size:25px;color:#9E9E9E;font-weight:700;width:150px}
.cmp td{color:#D6D6D6}
.cmp td.k{color:#fff;font-weight:800}
.cmp td small{display:block;font-size:24px;color:#9E9E9E;font-weight:500;margin-top:4px}
.tl{display:flex;flex-direction:column;margin-top:26px;border-left:4px solid #3A3A3A;margin-left:14px}
.tl .e{position:relative;padding:0 0 40px 40px}
.tl .e:before{content:"";position:absolute;left:-13px;top:14px;width:22px;height:22px;border-radius:50%;background:#3A3A3A}
.tl .e.hot:before{background:#FFE45C}
.tl .d{font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:44px;color:#7FB2FF}
.tl .e.hot .d{color:#FFE45C}
.tl .x{font-size:33px;color:#E0E0E0;line-height:1.45;margin-top:4px}
.tl .x b{color:#fff}
.two{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:26px}
.two .box{padding:30px 26px 34px}
.two .lb{font-size:26px;font-weight:900;border-radius:10px;padding:4px 14px;display:inline-block}
.two .ok .lb{background:#FFE45C;color:#121212}.two .no .lb{background:#3A3A3A;color:#E0E0E0}
.two ul{list-style:none;margin-top:20px;display:flex;flex-direction:column;gap:22px}
.two li{font-size:30px;line-height:1.4;color:#E0E0E0}
.two li b{color:#fff}
.mon{display:flex;gap:16px;margin-top:26px}
.mon .box{flex:1;text-align:center;padding:32px 10px}
.mon .k{font-size:25px;color:#9E9E9E;font-weight:700}
.mon .v{font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:88px;line-height:1.1;color:#FFE45C}
.mon .d{font-size:27px;color:#BDBDBD;line-height:1.35;margin-top:4px}
</style>"""

S = []
# 1 표지 (A2 사진 위 + 제목 아래, 질문형)
S.append(cover(layout_for(23),
               "12월 31일생과<br>1월 1일생,<br><span class=\"y\">받는 돈이 달라요</span>",
               chip="예정일이 연말인 집이라면",
               sub="2027년 1월 1일 태어난 아이부터 새 제도로 받아요",
               photo="photos/family/pixabay_7601969.jpg", accent="y"))

# 2 하루 차이 달력
S.append(STY + """
 <h2 style="margin-top:22px">하루 차이로<br><span class="y">받는 제도가 갈려요</span></h2>
 <div class="cal">
  <div class="c"><div class="hd">2026년 12월</div><div class="dd">31</div><div class="wk">목요일 출생</div>
   <ul><li><b>지금 제도</b> 그대로</li><li>첫만남이용권 <b>200만원</b> 바우처</li><li>부모급여 0세 월 <b>100만원</b></li><li>아동수당 월 <b>10만원</b></li></ul></div>
  <div class="c n"><div class="hd">2027년 1월</div><div class="dd">1</div><div class="wk">금요일 출생</div>
   <ul><li><b>새 제도</b> 소급 적용</li><li>아이맞이지원금 <b>1,000만원</b> 현금</li><li>아동기본수당 월 <b>20만원</b></li><li>0~1세 집에서 키우면 <b>+30만원</b></li></ul></div>
 </div>
 <p style="font-size:29px;color:#D6D6D6;margin-top:26px;line-height:1.45">12월 2일 국회에서 내년 예산이 확정됐어요. 새 제도는 <b style="color:#fff">7월에 시작</b>하지만 1월 1일 출생아까지 거슬러 적용해요.</p>
 <div class="src">출처: 정책브리핑(보건복지부 2026.12.4), 경향신문(2026.12.3), 정책브리핑 2026년 부모급여(2026.1.14). 첫째 아이, 일반지역 기준이에요.</div>""")

# 3 아이맞이지원금 두 열 표 (움직이는 장)
S.append(STY + """
 <h2 style="margin-top:22px">태어나면 받는 돈<br><span class="y">아이맞이지원금</span></h2>
 <table class="amt" id="amt">
  <tr><th>첫째<small>지금은 200만원 바우처</small></th><td><span class="v" data-n="1000">1,000</span><span class="u">만원</span></td></tr>
  <tr><th>둘째<small>지금은 300만원 바우처</small></th><td><span class="v" data-n="1200">1,200</span><span class="u">만원</span></td></tr>
  <tr><th>셋째 이상</th><td><span class="v" data-n="1500">1,500</span><span class="u">만원</span></td></tr>
  <tr class="plus"><th>우대지역이면<small>행안부 지방우대지수 기준</small></th><td><span class="u">+</span><span class="v" data-n="500">500</span><span class="u">만원</span></td></tr>
 </table>
 <p style="font-size:28px;color:#D6D6D6;margin-top:24px">한 번에 주지 않고 <b style="color:#fff">1년 동안 석 달마다 4번</b> 나눠 줘요. 첫째라면</p>
 <div class="qt"><div><div class="k">1회</div><div class="v">250만</div></div><div><div class="k">2회</div><div class="v">250만</div></div><div><div class="k">3회</div><div class="v">250만</div></div><div><div class="k">4회</div><div class="v">250만</div></div></div>
 <div class="src">출처: 정책브리핑(2026.12.4), 복지로·연합뉴스(2026.8.28), 머니투데이(2026.8.28). 현금이라 쓰는 곳과 기한 제한이 없어요. 250만원은 1,000만원을 4로 나눈 값이에요.</div>""")

# 4 나이별 매달 비교
S.append(STY + """
 <h2 style="margin-top:22px">매달 들어오는 돈은<br><span class="y">이렇게 바뀌어요</span></h2>
 <table class="cmp">
  <colgroup><col style="width:150px"><col><col></colgroup>
  <thead><tr><th></th><th>12월 31일생<br>지금 제도</th><th class="new">1월 1일생<br>새 제도</th></tr></thead>
  <tbody>
   <tr><th>태어날 때</th><td>첫만남이용권 200만원<small>국민행복카드 바우처, 2년 안에 사용</small></td><td class="k">아이맞이지원금 1,000만원<small>현금, 1년 동안 4번</small></td></tr>
   <tr><th>0세 매달</th><td>부모급여 100만원<br>+ 아동수당 10만원</td><td class="k">아동기본수당 20만원<br>+ 집에서 키우면 30만원</td></tr>
   <tr><th>1세 매달</th><td>부모급여 50만원<br>+ 아동수당 10만원</td><td class="k">아동기본수당 20만원<br>+ 집에서 키우면 30만원</td></tr>
   <tr><th>2세부터</th><td>아동수당 10만원<small>9세 미만, 2030년까지 해마다 1세씩 늘어요</small></td><td class="k">아동기본수당 20만원<small>13세 미만까지</small></td></tr>
  </tbody>
 </table>
 <p style="font-size:27px;color:#D6D6D6;margin-top:22px;line-height:1.45">새 제도는 태어날 때 목돈이 크고, 매달 받는 돈은 0~1세가 줄고 2세부터 늘어나는 구조예요.</p>
 <div class="src">출처: 정책브리핑(2026.12.4·2026.1.14), 복지로(2026.4.24), 머니투데이(2026.8.28). 첫째·일반지역 기준. 어린이집을 다니면 부모급여는 보육료를 뺀 차액만, 새 제도의 30만원은 받지 않아요.</div>""")

# 5 1~6월생 타임라인
S.append(STY + """
 <h2 style="margin-top:22px">1월에 태어나도<br><span class="y">처음엔 지금 제도로</span> 받아요</h2>
 <div class="tl">
  <div class="e"><div class="d">2026.12.2</div><div class="x">국회에서 내년 예산 확정. 1월생까지 거슬러 주려고 <b>2,389억원</b>을 더 넣었어요</div></div>
  <div class="e hot"><div class="d">2027.1.1 ~ 6.30 출생</div><div class="x">태어난 달부터 <b>지금 제도</b>(아동수당, 부모급여, 첫만남이용권)를 먼저 받아요</div></div>
  <div class="e hot"><div class="d">2027.7 새 제도 시작</div><div class="x">새 제도로 받을 돈과 이미 받은 돈의 <b>차액을 한꺼번에</b> 줘요</div></div>
  <div class="e"><div class="d">7월 1일 이후 출생</div><div class="x">처음부터 새 제도로 받아요</div></div>
 </div>
 <div class="note" style="margin-top:20px;font-size:33px;padding:20px 30px;margin-right:110px">1~6월생은 출생신고 뒤 지금 제도부터<br>평소처럼 신청해 두는 게 먼저예요</div>
 <div class="src">출처: 정책브리핑(2026.12.4), 경향신문(2026.12.3). 차액을 계산하는 방법과 지급일은 아직 발표되지 않았어요. 출생신고는 태어난 날부터 1개월 안에 해요(가족관계등록법 제44조).</div>""")

# 6 아동기본수당과 12년 합계
S.append(STY + """
 <h2 style="margin-top:22px">13살까지 매달<br><span class="y">아동기본수당</span></h2>
 <div class="mon">
  <div class="box"><div class="k">일반지역</div><div class="v">20만</div><div class="d">현금 10만원<br>+ 지역사랑상품권 10만원</div></div>
  <div class="box"><div class="k">우대지역</div><div class="v">30만</div><div class="d">현금 15만원<br>+ 지역사랑상품권 15만원</div></div>
 </div>
 <div class="box" style="margin-top:22px;padding:28px 30px">
  <p style="font-size:30px;color:#fff;font-weight:800">0~1세를 집에서 키우면 <span class="y">월 30만원 더</span></p>
  <p style="font-size:26px;color:#BDBDBD;line-height:1.45;margin-top:6px">어린이집 같은 시설을 이용하지 않을 때만, 현금으로 따로 줘요.</p>
 </div>
 <p style="font-size:30px;color:#D6D6D6;margin-top:40px">복지부가 계산한 12살까지 차이 · 첫째 기준</p>
 <div class="mon" style="margin-top:12px">
  <div class="box"><div class="k">수도권 · 집에서 키울 때</div><div class="v" style="color:#7FB2FF">+1,280만</div><div class="d">지금 제도보다 더</div></div>
  <div class="box"><div class="k">우대지역 · 집에서 키울 때</div><div class="v" style="color:#7FB2FF">+3,028만</div><div class="d">지금 제도보다 더</div></div>
 </div>
 <div class="src">출처: 정책브리핑(2026.12.4), 복지로·연합뉴스(2026.8.28), 머니투데이(2026.8.28). 차이 금액은 복지부 8월 발표 계산이고, 어린이집 이용 여부와 지역에 따라 달라져요.</div>""")

# 7 정해진 것 / 아직인 것 (비노)
S.append(STY + f"""
 {bino('search', 160, 'position:absolute;right:56px;top:124px;transform:rotate(5deg)')}
 <h2 style="margin-top:22px;margin-right:180px">지금 믿어도 되는 것,<br><span class="y">아직 기다릴 것</span></h2>
 <div class="two">
  <div class="box ok"><span class="lb">정해졌어요</span><ul>
   <li><b>1월 1일 출생아</b>부터 적용</li>
   <li>아이맞이 <b>1,000·1,200·1,500만원</b></li>
   <li>우대지역 <b>500만원</b> 추가</li>
   <li>아동기본수당 <b>월 20만원</b></li>
   <li><b>13세 미만</b>까지 매달</li>
   <li>새 제도 시작은 <b>7월</b></li>
   <li>1~6월생은 <b>차액</b>을 나중에</li></ul></div>
  <div class="box no"><span class="lb">아직이에요</span><ul>
   <li>어디서, 어떤 서류로 신청하는지</li>
   <li>우대지역이 정확히 어디인지</li>
   <li>차액을 언제, 어떻게 계산하는지</li>
   <li>4번 나눠 받는 달이 언제인지</li>
   <li>시행 전 아동수당법 개정</li></ul></div>
 </div>
 <div class="note" style="margin-top:40px;font-size:33px;padding:24px 32px;margin-right:80px">"신청 마감 임박" 같은 문자는 조심하세요<br>아직 접수 공고가 나오지 않았어요</div>
 <div class="src">출처: 정책브리핑(2026.12.4), 경향신문(2026.12.3), 복지로·연합뉴스(2026.8.28). 12월 21일 기준이에요. 공고가 나오면 복지로, 정부24에서 확인하세요.</div>""")

# 8 헷갈리는 질문
S.append(STY + """<style>.qa .box{padding:28px 32px}.qa .q{font-size:34px}.qa .a{font-size:30px;margin-top:10px}</style>
 <h2 style="margin-top:22px">많이 묻는 질문</h2>
 <div class="qa" style="gap:22px">
  <div class="box"><div class="q">12월 31일생은 거슬러 받을 수 없나요?</div><div class="a">발표된 소급 범위는 2027년 1월 1일 출생아부터예요. 12월생은 지금 제도로 받아요.</div></div>
  <div class="box"><div class="q">예정일이 연말이면 날짜를 미뤄야 할까요?</div><div class="a">출산일은 산모와 아이 건강을 기준으로 의료진과 정하세요. 지원금 때문에 무리하게 바꾸는 건 권하지 않아요.</div></div>
  <div class="box"><div class="q">어린이집 보내면 손해인가요?</div><div class="a">집에서 키울 때 주는 월 30만원만 빠지고, 아이맞이지원금과 아동기본수당은 같아요.</div></div>
  <div class="box"><div class="q">태아보험이랑도 관계가 있나요?</div><div class="a">나라에서 주는 돈과 민간 보험은 따로예요. 태아보험은 출생 뒤 보험사에 출생 사실을 알리는 절차가 따로 있어요.</div></div>
 </div>
 <div class="src">출처: 정책브리핑(2026.12.4), 복지로·연합뉴스(2026.8.28). 보험 절차는 보험사·상품에 따라 다를 수 있어요.</div>""")

# 9 마무리 (비노)
S.append(f"""
 {bino('cheer', 200, 'position:absolute;right:50px;top:120px;transform:rotate(6deg)')}
 <h2 style="margin-top:36px;margin-right:220px">출산 앞둔 집이<br><span class="y">챙길 다섯 가지</span></h2>
 <div class="note" style="margin-top:34px;padding:34px 40px 38px;margin-right:60px">
  <div style="font-size:32px;margin-bottom:10px">2027년에 태어나면</div>
  <div class="ck" style="font-size:44px"><span>출생신고는 1개월 안에</span><span>1~6월생은 지금 제도부터 신청</span><span>우대지역인지 발표 확인</span><span>집에서 키울지 어린이집 갈지</span><span>7월 차액 지급 공고 챙기기</span></div>
 </div>
 <p style="font-size:30px;margin-top:34px;color:#BDBDBD">예정일이 연말인 친구, 동생에게 보내 주세요</p>
 <p style="font-size:30px;margin-top:14px;color:#BDBDBD">주제별 보험·돈 노트 더 보기 <b class="y" style="font-size:38px;font-weight:900">insusecretnote.com</b></p>
 <div class="src">일반 정보예요. 세부 기준은 보건복지부 공고에 따라 달라질 수 있어요.</div>""")

SLIDES = S

MOTION = {
    "3": {"dur": 5, "still_t": 4.8, "js": """
window.setT=function(t){
 document.querySelectorAll('#amt tr').forEach((r,k)=>{
  const a=c((t-0.3-k*0.55)/0.9);const v=r.querySelector('.v');const n=+v.dataset.n;
  v.textContent=Math.round(n*eo(a)).toLocaleString('ko-KR');r.style.opacity=0.2+0.8*c(a*2.5);
 });
 document.querySelectorAll('.qt>div').forEach((e,k)=>{const b=c((t-2.4-k*0.25)/0.4);e.style.opacity=0.15+0.85*eo(b);e.style.transform='translateY('+(16*(1-eo(b)))+'px)';});
};"""},
}

CAPTION = """예정일이 연말이라
하루 차이 고민하는 분들
많으시죠

2027년 1월 1일 출생아부터
아이맞이지원금이 적용돼요
첫째 1,000만원이에요

12월 31일생은
지금 제도로 받아요
뭐가 다른지 표로 정리했어요

1~6월생은 지금 제도로
먼저 받고 7월에 차액을
한꺼번에 받아요

예정일이 연말인 친구에게
보내 주세요

#아이맞이지원금 #출산지원금
#아동기본수당 #2027출생아
#보험비밀노트"""
