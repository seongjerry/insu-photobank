# 캐러셀 c22 · 보험사가 먼저 말 안 해주는 것 ⑤ "그런 설명 못 들었는데요?" 올해 대법원 보험 판정 4건
# 배정: week-2026-12-14.json carousels 2번(자동 선택, 금요일 배정). precheck(판결마다 두 번째 출처)는 대법원 판결문 원문으로 확인
#   수익자 판결(2022다306048)은 c21(12/16)에서 자세히 다뤄 30일 중복을 피하려고 표 한 줄과 짧은 상자로만 넣음
# 커뮤니티 키워드: "그런 설명 못 들었는데요", "고지 안 한 병이랑 상관없는데 왜 안 줘요"(고지의무 거절 질문 글들),
#   "가입 후에 배달 오토바이 시작했는데 알려야 하나요"(보험 카페·지식iN 질문), "갑상선암 림프절 전이 일반암 차액" (2026.12.18 조사)
# 구조 실험: 직전 3편(c19 타임라인 계산, c20 결제 방법 세 갈래, c21 질문에 차례로 답하기)과 다르게
#   '판정표 → 사건 카드(보험사 말 / 가입자 말 / 대법원)' 전개, 7장에서 같은 '설명 안 함'인데 결과가 갈린 이유를 나란히 비교
# 공식·교차 출처:
#  - 전이암 분류 조항: 대법원 2025.3.13 선고 2023다250746 판결문(대법원 누리집), 법률신문 2025.4.7(해설), 법률신문 2025.12(2025년 중요판례 보험법)
#      2015.9.24 가입, 2019.1.3 갑상선암(C73)·림프절 전이(C77.9) 진단, 보험사 440만원(진단 400만·수술 40만) 지급,
#      가입자 2,200만원(진단 2,000만·수술 200만) 청구, 갑상선암 20%, 1심 2,200만원 → 항소심 패소 → 대법원 파기 환송, 차액 기준
#  - 고지의무와 인과관계 증명: 대법원 2025.1.9 선고 2024다272941 판결문, 법률신문(205137, 230539)
#      2019.11.14~25 급성 신우신염 입원, 2019.12.2 가입(같은 날 진료의뢰서: 백혈구·혈소판 수치 지속 상승), '최근 3개월 진찰·검사' 질문에 아니오,
#      2020.4.20 만성 골수성 백혈병 진단, 2020.6.9 해지 통지, 원심 지급 → 대법원 파기 환송(인과관계 없다는 증명은 계약자, 여지가 조금이라도 있으면 상법 제655조 단서 적용 안 됨)
#  - 계약 후 알릴 의무와 상법 통지의무: 대법원 2025.8.14 선고 2024다289680 판결문, 법률신문(230539)
#      2015.8.26 가입, '현재 운전을 하고 있습니까' 아니오, 상해사망 2억원, 2019년 초 배달 음식점·오토바이, 2019.5.2 사고 사망,
#      2019.5.28 해지·면책 통보, 원심은 설명 안 한 약관 조항이라 해지 주장 배척 → 대법원은 상법 제652조 해지(안 날부터 1개월)를 따로 심리하라며 파기 환송
#  - 수익자 판결: 대법원 2025.2.20 선고 2022다306048(c21에서 판결문 확인), 법률신문 2025.12(230539)
# 넣지 않은 것: 고지의무 해지 기간(3년 등, 이번 조사에서 원문 확인 안 함), 파산 해약환급금 150만원 판결(대상이 좁음), 사건별 최종 지급액(환송 뒤 결과 미확인)
from kit import bino
from covers import cover, layout_for

SERIES = "보험회사 몰래 적어둔 노트"
LABEL = "보험사가 먼저 말 안 해주는 것 ⑤"
TOPIC = "올해 대법원 보험 판정 4건·전이암 원발부위 분류 조항 설명의무(2023다250746, 440만원 vs 2,200만원, 차액 기준)·고지의무 위반과 인과관계 증명은 가입자 몫(2024다272941)·오토바이 계약 후 알릴 의무 약관은 설명 대상이지만 상법 652조 통지의무는 따로(2024다289680)·수익자 먼저 사망(2022다306048)·같은 '설명 안 함'인데 결과가 갈린 이유"
SOURCES = ["https://www.scourt.go.kr/sjudge/1742432849382_100729.pdf (대법원 2025.3.13 2023다250746 판결문)",
           "https://www.lawtimes.co.kr/news/articleViewAmp.html?idxno=206896 (법률신문 2025.4.7 전이암 분류 특약 설명의무)",
           "https://www.lawtimes.co.kr/news/articleViewAmp.html?idxno=219103 (법률신문 2023다250746 판례 해설)",
           "https://www.scourt.go.kr/sjudge/1737004289327_141129.pdf (대법원 2025.1.9 2024다272941 판결문)",
           "https://www.lawtimes.co.kr/news/articleViewAmp.html?idxno=205137 (법률신문 2024다272941 보도)",
           "https://www.scourt.go.kr/sjudge/1755741127652_105207.pdf (대법원 2025.8.14 2024다289680 판결문)",
           "https://www.lawtimes.co.kr/news/articleViewAmp.html?idxno=230539 (법률신문 2025년 분야별 중요판례분석 보험법)",
           "https://www.khan.co.kr/article/202511070600031 (경향신문 2025.11.7 금감원 분쟁사례, 인과관계 없으면 지급)"]

STY = """<style>
.sb{width:100%;border-collapse:separate;border-spacing:0;margin-top:26px;table-layout:fixed}
.sb thead th{font-size:24px;color:#9E9E9E;font-weight:700;text-align:left;padding:0 10px 12px 0;border-bottom:3px solid #FFE45C}
.sb td{font-size:28px;color:#E0E0E0;line-height:1.36;padding:16px 12px 16px 0;border-bottom:2px solid #2E2E2E;vertical-align:top}
.sb td.n{font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:44px;color:#FFE45C;width:70px}
.sb td b{color:#fff;font-weight:800;display:block;font-size:30px}
.sb td small{display:block;font-size:23px;color:#9E9E9E;margin-top:4px}
.res{display:inline-block;font-size:24px;font-weight:900;border-radius:10px;padding:4px 12px;white-space:nowrap}
.res.me{background:#FFE45C;color:#121212}.res.co{background:#FF6B6B;color:#121212}.res.eq{background:#7FB2FF;color:#121212}
.case{font-size:26px;color:#9E9E9E;font-weight:800;margin-top:22px}
.vs{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:26px}
.vs .box{padding:22px 24px}
.vs .lb{font-size:23px;font-weight:900;border-radius:8px;padding:3px 10px;display:inline-block}
.vs .co .lb{background:#3A2222;color:#FF6B6B}.vs .me .lb{background:#3A3720;color:#FFE45C}
.vs .t{font-size:29px;color:#fff;font-weight:700;line-height:1.4;margin-top:12px}
.court{margin-top:18px;background:#1C1C1C;border:3px solid #7FB2FF;border-radius:28px;padding:26px 30px}
.court .lb{font-size:24px;font-weight:900;color:#7FB2FF}
.court .t{font-size:31px;color:#fff;font-weight:800;line-height:1.42;margin-top:8px}
.court .t2{font-size:27px;color:#C8C8C8;line-height:1.45;margin-top:10px}
.bars{margin-top:26px;display:flex;flex-direction:column;gap:20px}
.bars .bl{font-size:27px;color:#BDBDBD;font-weight:700}
.bars .tr{height:84px;background:#1C1C1C;border:2px solid #2E2E2E;border-radius:18px;overflow:hidden;margin-top:8px;position:relative}
.bars .fl{height:100%;border-radius:16px;display:flex;align-items:center;padding-left:24px;font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:50px;color:#121212;white-space:nowrap}
.tl{display:flex;flex-direction:column;gap:0;margin-top:24px;border-left:4px solid #3A3A3A;margin-left:14px}
.tl .e{position:relative;padding:0 0 18px 34px}
.tl .e:before{content:"";position:absolute;left:-13px;top:8px;width:22px;height:22px;border-radius:50%;background:#3A3A3A}
.tl .e.hot:before{background:#FF6B6B}
.tl .d{font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:34px;color:#7FB2FF}
.tl .e.hot .d{color:#FF6B6B}
.tl .x{font-size:28px;color:#E0E0E0;line-height:1.4;margin-top:2px}
.cmp{width:100%;border-collapse:separate;border-spacing:0;margin-top:24px}
.cmp th,.cmp td{font-size:29px;line-height:1.4;padding:22px 14px;border-bottom:2px solid #2E2E2E;vertical-align:top;text-align:left}
.cmp thead th{font-size:30px;color:#fff;font-weight:900;border-bottom:3px solid #FFE45C}
.cmp tbody th{font-size:24px;color:#9E9E9E;font-weight:700;width:170px}
.cmp td{color:#E0E0E0}
.cmp td.k{color:#FFE45C;font-weight:800}
.kv{width:100%;border-collapse:separate;border-spacing:0}
.kv th{width:150px;font-size:30px;color:#FFE45C;font-weight:900;padding:20px 10px 20px 0;border-bottom:2px solid #2E2E2E;vertical-align:top;text-align:left}
.kv td{font-size:30px;color:#E0E0E0;line-height:1.42;padding:20px 0;border-bottom:2px solid #2E2E2E}
.kv td small{display:block;font-size:25px;color:#9E9E9E;margin-top:4px;line-height:1.4}
</style>"""

S = []
# 1 표지 (B1 제목 위 + 비노 가운데)
S.append(cover(layout_for(22),
               "&ldquo;그런 설명<br>못 들었는데요?&rdquo;<br><span class=\"y\">올해 대법원 판정 4건</span>",
               chip="보험금 싸움, 누가 이겼을까", pose="angry", accent="y"))

# 2 판정표
S.append(STY + """
 <h2 style="margin-top:22px">올해 대법원까지 간<br>보험금 싸움 <span class="y">한눈에</span></h2>
 <table class="sb"><colgroup><col style="width:70px"><col><col style="width:190px"></colgroup>
  <thead><tr><th></th><th>무엇을 다퉜나</th><th>대법원</th></tr></thead><tbody>
  <tr><td class="n">1</td><td><b>갑상선암이 림프절로 번졌어요</b>작은 암으로 볼지, 일반암으로 볼지<small>2025.3.13 · 2023다250746</small></td><td><span class="res me">가입자 쪽</span></td></tr>
  <tr><td class="n">2</td><td><b>가입 전 입원을 안 알렸어요</b>그 병과 상관없는 암이라고 볼 수 있는지<small>2025.1.9 · 2024다272941</small></td><td><span class="res co">보험사 쪽</span></td></tr>
  <tr><td class="n">3</td><td><b>가입 뒤 오토바이를 탔어요</b>설명 안 한 약관이면 해지도 못 하는지<small>2025.8.14 · 2024다289680</small></td><td><span class="res co">보험사 쪽</span></td></tr>
  <tr><td class="n">4</td><td><b>받을 사람이 먼저 떠났어요</b>사망보험금은 누구 몫인지<small>2025.2.20 · 2022다306048</small></td><td><span class="res eq">상속인 비율</span></td></tr>
 </tbody></table>
 <p style="font-size:28px;color:#D6D6D6;margin-top:24px;line-height:1.45">1~3번은 대법원이 원심을 깨고 <b style="color:#fff">다시 재판하라고 돌려보낸 사건</b>이에요. 누구 주장이 받아들여졌는지로 표시했어요.</p>
 <div class="note" style="margin-top:22px;font-size:30px;padding:18px 30px;margin-right:150px">세 건 모두 '가입할 때 무엇을 말했고<br>무엇을 들었나'의 싸움이에요</div>
 <div class="src">출처: 대법원 판결문 4건, 법률신문 2025년 분야별 중요판례분석(보험법)</div>""")

# 3 사건 1 숫자 (움직이는 장)
S.append(STY + """
 <p class="case">판정 1 · 갑상선암 + 림프절 전이</p>
 <h2 style="margin-top:8px">같은 진단서인데<br>보험금이 <span class="y">5배</span> 차이</h2>
 <p class="lead" style="font-size:31px;margin-top:14px">2019년 1월, 갑상선암(C73)과 <b>림프절 전이(C77.9)</b> 진단을 함께 받았어요. 갑상선암은 약관상 일반암의 20%만 주는 암이었어요.</p>
 <div class="bars" id="bars">
  <div><div class="bl">보험사가 준 돈 · 갑상선암 기준</div><div class="tr"><div class="fl" style="width:20%;background:#FF6B6B" data-w="20">440만원</div></div></div>
  <div><div class="bl">가입자가 청구한 돈 · 일반암 기준</div><div class="tr"><div class="fl" style="width:100%;background:#FFE45C" data-w="100">2,200만원</div></div></div>
 </div>
 <div class="vs" style="margin-top:24px">
  <div class="box co"><span class="lb">보험사</span><div class="t">전이암은 처음 생긴 곳(갑상선) 기준으로 분류한다는 조항이 있어요</div></div>
  <div class="box me"><span class="lb">가입자</span><div class="t">그런 기준은 가입할 때 설명 들은 적이 없어요</div></div>
 </div>
 <div class="note" style="margin-top:34px;font-size:31px;padding:20px 30px;margin-right:120px">소액 사건인데도 대법원이 직접 판단했어요<br>법원마다 결론이 엇갈렸던 쟁점이라서요</div>
 <div class="src">출처: 대법원 2025.3.13 선고 2023다250746 판결문, 법률신문(2025.4.7). 440만원은 진단비 400만원과 수술비 40만원, 2,200만원은 진단비 2,000만원과 수술비 200만원이에요.</div>""")

# 4 사건 1 판정
S.append(STY + """
 <p class="case">판정 1 · 대법원의 결론</p>
 <h2 style="margin-top:8px">'처음 생긴 곳 기준'은<br><span class="y">설명해야 하는 조항</span></h2>
 <div class="court">
  <div class="lb">대법원 2025.3.13</div>
  <div class="t">보험금을 줄지, 얼마를 줄지를 바로 가르는 중요한 내용이라 가입할 때 구체적으로 설명해야 해요.</div>
  <div class="t2">설명하지 않았다면 보험사는 이 조항을 계약 내용이라고 내세울 수 없어요. 많은 보험사가 같은 약관을 쓴다는 이유만으로 달라지지 않는다고 봤어요.</div>
 </div>
 <table class="kv" style="margin-top:22px">
  <tr><th>얼마를</th><td>일반암 기준에서 이미 받은 갑상선암 보험금을 뺀 <b class="y">차액</b><small>두 번 받는 게 아니라 모자란 만큼이에요</small></td></tr>
  <tr><th>그 뒤</th><td>설명을 했는지 다시 따지라고 부산지법으로 환송<small>1심 2,200만원 → 항소심 패소 → 대법원 파기</small></td></tr>
  <tr><th>내 서류</th><td>진단서 질병코드에 <b class="y">C73과 C77</b>이 같이 적혀 있는지<small>갑상선암 보험금만 받았다면 지급 내역과 함께 보관</small></td></tr>
 </table>
 <div class="src">출처: 대법원 2023다250746 판결문, 법률신문 판례 해설. 설명을 했는지는 사건마다 따로 판단해요. 약관은 보험사·가입 시기에 따라 다를 수 있어요.</div>""")

# 5 사건 2 고지의무
S.append(STY + """
 <p class="case">판정 2 · 가입 전 입원을 안 알렸어요</p>
 <h2 style="margin-top:8px">"그 병이랑 상관없잖아요"<br>증명은 <span class="r">가입자 몫</span></h2>
 <div class="tl">
  <div class="e"><div class="d">2019.11.14~25</div><div class="x">급성 신우신염으로 입원</div></div>
  <div class="e hot"><div class="d">2019.12.2 가입</div><div class="x">'최근 3개월 안에 진찰·검사' 질문에 아니오. 같은 날 백혈구·혈소판 수치가 계속 높다는 진료의뢰서가 나옴</div></div>
  <div class="e"><div class="d">2020.4.20</div><div class="x">만성 골수성 백혈병 진단, 보험금 청구</div></div>
  <div class="e hot"><div class="d">2020.6.9</div><div class="x">보험사가 알릴 의무 위반으로 해지 통지</div></div>
 </div>
 <div class="court" style="margin-top:8px">
  <div class="lb">원심은 지급 → 대법원은 파기</div>
  <div class="t">숨긴 사실과 병 사이에 관계가 없다는 건 가입자가 증명해야 하고, 관계가 있을 여지가 조금이라도 있으면 보험금을 줄 의무가 생기지 않아요.</div>
  <div class="t2">혈구 수치 상승은 이 백혈병의 주요 의심 지표이고, 4개월은 관계를 부정할 만큼 긴 기간이 아니라고 봤어요.</div>
 </div>
 <div class="src">출처: 대법원 2025.1.9 선고 2024다272941 판결문, 법률신문(2025년 중요판례분석), 상법 제655조. 정말 관계없는 사고라면 해지돼도 그 사고 보험금은 줄 수 있어요(경향신문 2025.11.7 금감원 분쟁사례).</div>""")

# 6 사건 3 오토바이
S.append(STY + """
 <p class="case">판정 3 · 가입 뒤에 오토바이를 탔어요</p>
 <h2 style="margin-top:8px">약관 설명이 없어도<br><span class="r">법에 있는 의무</span>는 남아요</h2>
 <div class="tl">
  <div class="e"><div class="d">2015.8 가입</div><div class="x">'현재 운전을 하고 있습니까'에 아니오 · 상해사망 2억원</div></div>
  <div class="e"><div class="d">2019년 초</div><div class="x">배달 음식점을 열고 오토바이로 혼자 배달</div></div>
  <div class="e hot"><div class="d">2019.5.2 · 5.28</div><div class="x">배달 중 사고로 사망 → 보험사가 '계약 후 알릴 의무' 위반으로 해지·면책 통보</div></div>
 </div>
 <div class="vs" style="margin-top:6px">
  <div class="box me"><span class="lb">원심</span><div class="t" style="font-size:27px">오토바이를 타면 알리라는 조항을 설명하지 않았으니 그 조항으로 해지 못 해요</div></div>
  <div class="box co"><span class="lb">대법원</span><div class="t" style="font-size:27px">맞아요. 그래도 상법 제652조 통지의무로 한 해지는 따로 따져야 해요</div></div>
 </div>
 <p style="font-size:28px;color:#D6D6D6;margin-top:22px;line-height:1.45">상법은 보험기간 중 사고 위험이 크게 늘어난 걸 알면 <b style="color:#fff">바로 알리라</b>고 정해요. 보험사는 그 사실을 안 날부터 1개월 안에 해지할 수 있어요.</p>
 <div class="src">출처: 대법원 2025.8.14 선고 2024다289680 판결문, 법률신문(2025년 중요판례분석), 상법 제652조. 서울중앙지법에서 다시 재판해요.</div>""")

# 7 같은 '설명 안 함', 다른 결과 (비노)
S.append(STY + f"""
 {bino('stop', 150, 'position:absolute;right:58px;top:130px;transform:rotate(5deg)')}
 <h2 style="margin-top:22px;margin-right:170px">똑같이 설명을 안 했는데<br><span class="y">결과가 갈린 이유</span></h2>
 <table class="cmp">
  <thead><tr><th></th><th>판정 1 · 전이암</th><th>판정 3 · 오토바이</th></tr></thead>
  <tbody>
   <tr><th>설명 안 한 것</th><td>처음 생긴 곳 기준 분류</td><td>오토바이 타면 알리기</td></tr>
   <tr><th>그 내용이<br>어디에 있나</th><td class="k">약관에만 있어요</td><td class="k">약관에도 있고<br>상법에도 있어요</td></tr>
   <tr><th>설명이 없으면</th><td>그 기준을 내세울 수 없어요</td><td>약관 조항은 못 쓰지만 상법으로 해지를 다툴 수 있어요</td></tr>
   <tr><th>가입자가 할 일</th><td>진단 코드와 지급 내역 확인</td><td>직업·운전이 바뀌면 바로 알리기</td></tr>
  </tbody>
 </table>
 <div class="note" style="margin-top:30px;font-size:33px;padding:22px 32px;margin-right:60px">"설명 못 들었어요"가 통하는 건<br>약관에만 있는 기준일 때예요</div>
 <div class="src">출처: 대법원 2023다250746·2024다289680 판결문. 개별 사건은 설명 여부, 위험 증가 정도에 따라 결과가 달라질 수 있어요.</div>""")

# 8 지금 할 일 + 4번 사건
S.append(STY + """
 <h2 style="margin-top:22px">판정 4건에서 꺼낸<br><span class="y">지금 할 일</span></h2>
 <div class="rows" style="margin-top:28px;gap:22px">
  <div class="row"><span class="num">1</span><div><h3>가입할 때 질문표는 기간부터 읽기</h3><p>'최근 3개월 진찰·검사'에는 입원, 검사, 이상 소견이 다 들어가요. 애매하면 적고 넘어가요</p></div></div>
  <div class="row"><span class="num">2</span><div><h3>직업, 운전이 바뀌면 바로 알리기</h3><p>배달·오토바이, 위험한 일로 바뀐 경우예요. 약관 설명을 못 들었어도 상법상 의무는 남아요</p></div></div>
  <div class="row"><span class="num">3</span><div><h3>보험금이 생각보다 적으면 근거 조항 묻기</h3><p>어느 조항으로 깎였는지 받아 두고, 가입 때 그 설명을 들었는지 청약서와 녹취를 확인해요</p></div></div>
  <div class="row"><span class="num">4</span><div><h3>받는 사람 칸 다시 보기</h3><p>판정 4번, 받을 사람이 먼저 떠난 뒤 고치지 않은 보험은 그 사람의 상속인들이 법정 비율로 나눠 받았어요</p></div></div>
 </div>
 <div class="box" style="margin-top:28px;padding:20px 28px">
  <p style="font-size:28px;color:#fff;font-weight:800">판정 4번은 지난 노트에서 자세히</p>
  <p style="font-size:26px;color:#BDBDBD;line-height:1.45;margin-top:6px">남은 가족 돈 노트 ① 7장에 1/2, 1/4로 나뉜 과정을 그려 뒀어요.</p>
 </div>
 <div class="src">출처: 대법원 판결문 4건, 상법 제652·655·733조. 분쟁이 생기면 금융감독원 분쟁조정이나 법률 전문가와 확인하세요.</div>""")

# 9 마무리
S.append("""
 <h2 style="margin-top:36px">보험금 싸움은<br><span class="y">가입하는 날</span> 시작돼요</h2>
 <p class="lead" style="margin-top:16px">무엇을 말했고 무엇을 들었는지가 대법원까지 가서 갈렸어요.</p>
 <div class="note" style="margin-top:34px;padding:34px 40px 38px;margin-right:60px">
  <div style="font-size:32px;margin-bottom:10px">내 보험 다시 볼 것</div>
  <div class="ck" style="font-size:46px"><span>질문표 답, 사실대로 적었나</span><span>가입 뒤 직업·운전 바뀌었나</span><span>암 진단서 코드 C73, C77</span><span>깎인 보험금 근거 조항 받기</span><span>받는 사람 칸 지금 이름인가</span></div>
 </div>
 <p style="font-size:30px;margin-top:34px;color:#BDBDBD">가입 뒤 배달 일을 시작한 가족에게 보내 주세요</p>
 <p style="font-size:30px;margin-top:14px;color:#BDBDBD">주제별 보험·돈 노트 더 보기 <b class="y" style="font-size:38px;font-weight:900">insusecretnote.com</b></p>
 <div class="src">일반 정보예요. 실제 지급은 약관과 가입 당시 설명, 사고 경위에 따라 달라요.</div>""")

SLIDES = S

MOTION = {
    "3": {"dur": 5, "still_t": 4.8, "js": """
window.setT=function(t){
 document.querySelectorAll('#bars .fl').forEach((e,k)=>{
  const a=c((t-0.3-k*0.9)/1.0);const w=+e.dataset.w;e.style.width=(Math.max(14,w*eo(a)))+'%';e.style.opacity=c(a*3);
 });
};"""},
}

CAPTION = """그런 설명 못 들었는데요
보험금 싸움에서
제일 많이 나오는 말이에요

올해 대법원까지 간
보험 사건 4건을
판정표로 모았어요

갑상선암이 번진 사건은
440만원과 2,200만원이
설명 하나로 갈렸어요

같은 설명 안 함인데
오토바이 사건은
결과가 달랐어요

가입 뒤 배달 일을
시작한 가족에게
보내 주세요

#고지의무 #알릴의무
#갑상선암보험금 #대법원판결
#보험비밀노트"""
