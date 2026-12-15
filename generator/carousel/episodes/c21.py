# 캐러셀 c21 · 남은 가족 돈 노트 ① "장례 끝나고 '천천히 하자' 하면 먼저 끝나는 기한" 가족이 떠난 뒤 1년 안에 할 돈 정리
# 배정: week-2026-12-14.json carousels 1번(자동 선택, 수요일 배정). precheck(수익자 판결 두 번째 출처)는 대법원 판결문 원문으로 확인
# 커뮤니티 키워드: "아버지 돌아가신 후 필요한 절차?"(모요 커뮤니티 질문 제목), "돌아가신 부모 보험금 상속인 자격으로 받는 법",
#   "가족이 갑자기 떠났다면 재산·빚부터 조회"(블로그 글 제목들), 다음 카페 부모사랑 '사망 후 절차' 글 (2026.12.16 조사)
# 구조 실험: 직전 3편(c18 월급명세서 해부, c19 타임라인 계산, c20 결제 방법 세 갈래)과 다르게
#   '장례 뒤 가족들이 실제로 묻는 질문에 차례로 답하는' 전개. 2장 질문 모음 → 3장 기한 다섯 개 → 4~7장 질문별 답 → 8장 Q&A → 9장 체크리스트
# 공식·교차 출처:
#  - 안심상속 원스톱: 사망일이 속한 달의 말일부터 1년 이내 → 하남시 안내, 정책브리핑(문체부 2023.12.7), 도봉구 안내 세 곳
#      조회 대상 9가지(금융거래·국세·4대사회보험료·연금·공제회·토지·건축물·지방세·자동차) → 하남시, 도봉구
#      결과 7~20일(토지·지방세 7일, 금융·국세·연금 20일, 자동차·건축물 방문은 바로) → 하남시, 아주좋은뉴스(ajd) 안내
#      신청인: 방문 1·2·3순위 상속인·대습상속인, 온라인(정부24) 1·2순위만, 사망자 가족관계증명서 → 도봉구
#  - 내보험찾아줌에 접수번호 입력해 고인의 보험·숨은보험금 확인, 청구는 보험사에 직접 → 브라보마이라이프 2025.7.3, 금융위원회 주요정책문답 2025.6.30(c05)
#  - 사망신고 사망 사실을 안 날부터 1개월, 넘기면 과태료 → 서울시 미디어허브, 한경MONEY 2025.7.1
#  - 상속포기·한정승인 상속개시를 안 날부터 3개월 가정법원, 특별한정승인 → 찾기쉬운 생활법령정보(법제처), 한경MONEY 2025.7.1
#      3개월 지나면 단순승인으로 봄 → 한경MONEY 2025.7.1, 민법 제1026조
#  - 상속세 신고 상속개시일이 속한 달의 말일부터 6개월(외국 거주 상속인 9개월) → 한경MONEY 2025.7.1, 상속세및증여세법 제67조
#  - 보험금 청구권 소멸시효 3년 → 상법 제662조, 법제처 2015.3.4(c15에서 확인)
#  - 수익자가 먼저 사망한 사건: 대법원 2025.2.20 선고 2022다306048(판결문 원문, 대법원 누리집), 법률신문 2025.3.16
#      5,000만원 상해사망보험, 수익자 아들이 먼저 사망, 다시 지정하기 전 계약자도 사망 → 아이 아버지(이혼한 전 배우자) 1/2, 계약자의 부모 각 1/4
#      수익자의 상속인이 여럿이면 법정상속분 비율, 상법 제733조 제3·4항
#  - 수익자가 '상속인'이면 상속포기와 별개로 받을 수 있음 → 대법원 2000다31502·2003다29463(릴스 제작 때 교차 확인, 2026.11 기록)
# 넣지 않은 것: 금융 조회 결과 열람 기간 3개월(금감원 자료 한 곳만 확인), 사망신고 과태료 금액, 사건 속 사망 경위
from kit import bino
from covers import cover, layout_for

SERIES = "보험회사 몰래 적어둔 노트"
LABEL = "남은 가족 돈 노트 ①"
TOPIC = "가족이 떠난 뒤 돈 정리 기한 다섯 개(사망신고 1개월·상속포기 한정승인 3개월·상속세 6개월·안심상속 1년·보험금 3년)·안심상속 신청 방법과 조회 9가지·결과 7~20일·내보험찾아줌·수익자가 먼저 사망한 보험금 대법원 2022다306048(1/2·1/4)·상속포기와 사망보험금"
SOURCES = ["https://www.hanam.go.kr/www/contents.do?key=7065 (하남시 안심상속 원스톱서비스 안내)",
           "https://www.korea.kr/news/policyNewsView.do?newsId=148923491 (정책브리핑 2023.12.7)",
           "https://www.dobong.go.kr/Contents.asp?code=10009934 (도봉구 안심상속 안내)",
           "https://www.ajd.co.kr/contents/basic-tip/detail/안심상속_원스톱서비스_조회_신청방법부터_결과_확인_기간까지-94266 (결과 기간 교차)",
           "https://bravo.etoday.co.kr/view/atc_view/16567 (브라보마이라이프 2025.7.3 내보험찾아줌)",
           "https://mediahub.seoul.go.kr/archives/188057 (서울시 사망신고 1개월)",
           "https://magazine.hankyung.com/money/article/202506168383c (한경MONEY 2025.7.1 상속 기한)",
           "https://www.easylaw.go.kr/CSA/template/hwp/csm/255/4-3-1-12/parsed/content.view.html (찾기쉬운 생활법령 한정승인)",
           "https://www.easylaw.go.kr/CSA/template/hwp/csm/255/4-4-1-8/parsed/content.view.html (찾기쉬운 생활법령 상속포기)",
           "https://www.scourt.go.kr/sjudge/1740707823784_105703.pdf (대법원 2025.2.20 2022다306048 판결문)",
           "https://www.lawtimes.co.kr/news/articleViewAmp.html?idxno=206332 (법률신문 2025.3.16)",
           "https://www.moyoplan.com/community/questions/89a49525 (커뮤니티 질문, 말투 참고)"]

STY = """<style>
.qs{display:flex;flex-direction:column;gap:18px;margin-top:30px}
.qs .box{padding:26px 30px;display:flex;gap:20px;align-items:flex-start}
.qs .who{flex:none;font-size:24px;font-weight:800;color:#121212;background:#7FB2FF;border-radius:10px;padding:4px 12px;margin-top:4px}
.qs .t{font-size:34px;font-weight:800;color:#fff;line-height:1.35}
.qs .w{font-size:27px;color:#BDBDBD;line-height:1.4;margin-top:6px}
.qs .w b{color:#FFE45C;font-weight:800}
.ld{display:flex;flex-direction:column;gap:14px;margin-top:28px;position:relative}
.ld .st{display:flex;align-items:center;gap:22px;background:#1C1C1C;border:2px solid #2E2E2E;border-radius:22px;padding:20px 26px}
.ld .v{flex:none;width:170px;font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:62px;line-height:1;color:#FFE45C;text-align:center}
.ld .k{font-size:34px;font-weight:800;color:#fff;line-height:1.25}
.ld .d{font-size:25px;color:#A8A8A8;line-height:1.35;margin-top:4px}
.ld .st.hot{border-color:#FF6B6B}.ld .st.hot .v{color:#FF6B6B}
.kv{width:100%;border-collapse:separate;border-spacing:0;margin-top:26px}
.kv th{width:170px;font-size:30px;color:#FFE45C;font-weight:900;padding:22px 10px 22px 0;border-bottom:2px solid #2E2E2E;vertical-align:top;text-align:left}
.kv td{font-size:30px;color:#E0E0E0;line-height:1.42;padding:22px 0;border-bottom:2px solid #2E2E2E}
.kv td small{display:block;font-size:25px;color:#9E9E9E;margin-top:4px;line-height:1.4}
.g9{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:20px}
.g9 .box{padding:16px 16px;text-align:center;border-radius:20px}
.g9 .t{font-size:32px;font-weight:900;color:#fff}
.g9 .sb{font-size:22px;color:#9E9E9E;margin-top:4px;line-height:1.3}
.g9 .box.hl{border-color:#FFE45C}.g9 .box.hl .t{color:#FFE45C}
.days{display:flex;flex-direction:column;gap:12px;margin-top:24px}
.days .r1{display:flex;align-items:center;gap:20px}
.days .dv{flex:none;width:200px;font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:46px;color:#7FB2FF}
.days .dt{font-size:29px;color:#E0E0E0;line-height:1.35}
.tree{margin-top:26px;display:flex;flex-direction:column;align-items:stretch;gap:0}
.tree .tp{display:flex;gap:14px}
.tree .tp .box{flex:1;padding:22px 22px}
.tree .lb{font-size:23px;color:#9E9E9E;font-weight:700}
.tree .nm{font-size:31px;font-weight:800;color:#fff;line-height:1.3;margin-top:4px}
.tree .x{text-decoration:line-through;text-decoration-color:#FF6B6B;text-decoration-thickness:4px;color:#8C8C8C}
.tree .arr{text-align:center;font-size:30px;color:#FFE45C;font-weight:800;padding:14px 0}
.tree .out{display:grid;grid-template-columns:1.2fr 1fr 1fr;gap:12px}
.tree .out .box{padding:22px 16px;text-align:center}
.tree .fr{font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:62px;line-height:1.05;color:#FFE45C}
.tree .mo{font-size:26px;color:#fff;font-weight:800;margin-top:6px}
.tree .who2{font-size:24px;color:#BDBDBD;line-height:1.35;margin-top:6px}
</style>"""

S = []
# 1 표지 (A1 사진 전면 + 하단 제목)
S.append(cover(layout_for(21),
               "장례 끝나고<br>&lsquo;천천히 하자&rsquo; 하면<br><span class=\"y\">먼저 끝나는 기한</span>",
               chip="돌아가신 후 필요한 절차",
               photo="photos/elderly/pixabay_4344711.jpg", accent="y"))

# 2 다들 묻는 질문 (비노 기본)
S.append(STY + f"""
 {bino('base', 150, 'position:absolute;right:60px;top:126px;transform:rotate(4deg)')}
 <h2 style="margin-top:22px;margin-right:170px">장례를 치르고 나면<br><span class="y">다들 이걸 물어요</span></h2>
 <div class="qs">
  <div class="box"><span class="who">질문 1</span><div><div class="t">아버지 보험이 몇 개였는지 아무도 몰라요</div><div class="w">재산·빚·보험을 한 번에 조회하는 신청이 있어요 <b>4~6장</b></div></div></div>
  <div class="box"><span class="who">질문 2</span><div><div class="t">빚이 있는지도 모르는데 뭐부터 해요?</div><div class="w">빚을 물려받을지 정하는 기한이 생각보다 짧아요 <b>3장</b></div></div></div>
  <div class="box"><span class="who">질문 3</span><div><div class="t">보험금 받을 사람이 이미 세상을 떠났으면요?</div><div class="w">대법원까지 간 사건이 있어요 <b>7장</b></div></div></div>
  <div class="box"><span class="who">질문 4</span><div><div class="t">상속포기하면 보험금도 못 받나요?</div><div class="w">증권의 받는 사람 칸에 따라 달라져요 <b>8장</b></div></div></div>
 </div>
 <p style="font-size:30px;color:#D6D6D6;margin-top:30px;line-height:1.45">경황이 없을 때라 순서만 알아 두면 한결 덜 헤매요. 질문 순서대로 풀어 볼게요.</p>
 <div class="note" style="margin-top:28px;font-size:32px;padding:22px 32px;margin-right:60px">기한마다 세는 날이 달라요<br>'안 날부터', '사망한 달의 말일부터'</div>
 <div class="src">가족들이 커뮤니티에 남긴 질문을 상황만 바꿔 옮겼어요.</div>""")

# 3 기한 다섯 개 (움직이는 장)
S.append(STY + """
 <h2 style="margin-top:22px">돈 정리에 걸린 기한은<br><span class="y">짧은 것부터</span> 다섯 개</h2>
 <div class="ld" id="ld">
  <div class="st"><div class="v">1개월</div><div><div class="k">사망신고</div><div class="d">사망 사실을 안 날부터 · 주민센터 · 넘기면 과태료</div></div></div>
  <div class="st hot"><div class="v">3개월</div><div><div class="k">빚까지 물려받을지 결정</div><div class="d">상속 시작을 안 날부터 · 상속포기·한정승인은 가정법원에</div></div></div>
  <div class="st"><div class="v">6개월</div><div><div class="k">상속세 신고</div><div class="d">사망한 달의 말일부터 · 상속인이 외국에 살면 9개월</div></div></div>
  <div class="st"><div class="v">1년</div><div><div class="k">재산·빚 한 번에 조회 신청</div><div class="d">사망한 달의 말일부터 · 안심상속 원스톱서비스</div></div></div>
  <div class="st"><div class="v">3년</div><div><div class="k">사망보험금 청구</div><div class="d">청구할 수 있게 된 때부터 · 지나면 청구권이 사라져요</div></div></div>
 </div>
 <div class="note" id="nt" style="margin-top:28px;font-size:33px;padding:22px 32px;margin-right:40px">조회는 1년이라 미루기 쉬운데<br>빚을 정하는 3개월이 먼저 끝나요</div>
 <div class="src">출처: 서울시(사망신고), 찾기쉬운 생활법령정보·한경MONEY 2025.7.1(3개월·6개월), 하남시·정책브리핑(1년), 상법 제662조(3년). 3개월 동안 포기나 한정승인을 하지 않으면 단순승인으로 봐요.</div>""")

# 4 한 번에 조회하는 신청
S.append(STY + """
 <p style="font-size:26px;color:#9E9E9E;font-weight:800;margin-top:22px">질문 1 · 보험이 몇 개였는지 몰라요</p>
 <h2 style="margin-top:8px">주민센터에서<br><span class="y">안심상속 원스톱</span>부터</h2>
 <p class="lead" style="margin-top:14px;font-size:33px">고인 이름으로 된 재산과 빚을 기관마다 찾아다니지 않고 <b>신청 한 번</b>으로 조회해요.</p>
 <table class="kv">
  <tr><th>언제</th><td>사망신고 할 때 같이<small>이미 신고했다면 사망한 달의 말일부터 1년 안에</small></td></tr>
  <tr><th>어디서</th><td>시·구청, 읍·면·동 주민센터<small>온라인은 정부24, 사망신고가 끝난 뒤부터</small></td></tr>
  <tr><th>누가</th><td>방문은 1·2·3순위 상속인, 대습상속인<small>온라인은 1·2순위 상속인만 돼요</small></td></tr>
  <tr><th>준비물</th><td>신분증, 고인의 가족관계증명서<small>온라인은 통합처리신청서와 함께 첨부해요</small></td></tr>
 </table>
 <p style="font-size:27px;color:#BDBDBD;margin-top:22px;line-height:1.45">1순위는 자녀 같은 직계비속, 2순위는 부모 같은 직계존속, 3순위는 형제자매예요. 배우자는 1·2순위와 함께 상속인이 돼요.</p>
 <div class="src">출처: 하남시·도봉구 안심상속 원스톱서비스 안내, 정책브리핑(2023.12.7), 민법 상속 순위. 지자체마다 접수 창구 이름이 다를 수 있어요.</div>""")

# 5 조회되는 것과 기간
S.append(STY + """
 <p style="font-size:26px;color:#9E9E9E;font-weight:800;margin-top:22px">질문 2 · 빚이 있는지도 몰라요</p>
 <h2 style="margin-top:8px">한 번 신청하면<br><span class="y">이 아홉 가지</span>가 나와요</h2>
 <div class="g9">
  <div class="box hl"><div class="t">금융거래</div><div class="sb">예금·보험·대출</div></div>
  <div class="box"><div class="t">국세</div><div class="sb">체납·환급 등</div></div>
  <div class="box"><div class="t">지방세</div><div class="sb">체납·환급 등</div></div>
  <div class="box"><div class="t">연금</div><div class="sb">국민연금 등 가입</div></div>
  <div class="box"><div class="t">4대보험료</div><div class="sb">내지 못한 보험료</div></div>
  <div class="box"><div class="t">공제회</div><div class="sb">가입 여부</div></div>
  <div class="box"><div class="t">토지</div><div class="sb">소유 현황</div></div>
  <div class="box"><div class="t">건축물</div><div class="sb">소유 현황</div></div>
  <div class="box"><div class="t">자동차</div><div class="sb">어선 포함</div></div>
 </div>
 <p style="font-size:28px;color:#9E9E9E;font-weight:800;margin-top:28px">결과가 오는 데 걸리는 시간</p>
 <div class="days">
  <div class="r1"><span class="dv">방문 즉시</span><span class="dt">자동차·건축물 (온라인은 7일 안)</span></div>
  <div class="r1"><span class="dv">7일 안</span><span class="dt">토지·지방세 · 문자, 우편, 방문 중 선택</span></div>
  <div class="r1"><span class="dv" style="color:#FF6B6B">20일 안</span><span class="dt">금융·국세·연금 · 문자를 받고 기관 누리집에서 확인</span></div>
 </div>
 <div class="box" style="margin-top:20px;padding:20px 28px">
  <p style="font-size:30px;color:#fff;font-weight:800">빚이 재산보다 많아 보이면 3개월 안에 가정법원</p>
  <p style="font-size:27px;color:#C8C8C8;line-height:1.45;margin-top:6px"><b class="y">상속포기</b>는 재산도 빚도 받지 않는 것, <b class="y">한정승인</b>은 물려받은 재산 안에서만 빚을 갚는 거예요.</p>
 </div>
 <div class="src">출처: 하남시·도봉구 안심상속 안내, 결과 기간 안내(ajd), 찾기쉬운 생활법령정보(상속포기·한정승인)</div>""")

# 6 보험은 어디서
S.append(STY + """
 <p style="font-size:26px;color:#9E9E9E;font-weight:800;margin-top:22px">질문 1 이어서 · 보험은 어디서 보나요</p>
 <h2 style="margin-top:8px">접수번호 하나로<br><span class="y">고인의 보험</span>까지</h2>
 <div class="rows" style="margin-top:30px;gap:24px">
  <div class="row"><span class="num">1</span><div><h3>신청 때 받은 접수번호 챙기기</h3><p>안심상속이나 상속인 금융거래조회를 신청하면 받는 번호예요. 접수증을 사진으로 남겨 두세요</p></div></div>
  <div class="row"><span class="num">2</span><div><h3>내보험찾아줌에 접수번호 넣기</h3><p>본인 인증을 거치면 고인 앞으로 된 보험과 찾아가지 않은 보험금을 볼 수 있어요</p></div></div>
  <div class="row"><span class="num">3</span><div><h3>증권에서 받는 사람 칸 확인</h3><p>사망보험금을 누가 받는지는 상속 순위가 아니라 이 칸이 먼저 정해요</p></div></div>
  <div class="row"><span class="num">4</span><div><h3>청구는 보험사에 직접</h3><p>조회 사이트에서는 청구까지 되지 않아요. 보험사마다 사망진단서, 가족관계증명서 같은 서류를 따로 받아요</p></div></div>
 </div>
 <div class="note" style="margin-top:32px;font-size:34px;padding:22px 32px;margin-right:90px">사망보험금도 3년이 지나면<br>청구할 권리가 사라져요</div>
 <div class="src">출처: 브라보마이라이프(2025.7.3), 금융위원회 주요정책문답(2025.6.30), 상법 제662조. 필요한 서류는 보험사·상품에 따라 다를 수 있어요.</div>""")

# 7 수익자가 먼저 사망한 사건
S.append(STY + """
 <p style="font-size:26px;color:#9E9E9E;font-weight:800;margin-top:22px">질문 3 · 받을 사람이 먼저 떠났다면</p>
 <h2 style="margin-top:8px">받는 사람 칸을<br><span class="r">그대로 둔 보험</span>의 결말</h2>
 <div class="tree">
  <div class="tp">
   <div class="box"><div class="lb">가입한 사람</div><div class="nm">엄마<br><span style="font-size:25px;color:#BDBDBD;font-weight:600">상해사망보험 5,000만원</span></div></div>
   <div class="box" style="border-color:#FF6B6B"><div class="lb">받는 사람으로 적은 사람</div><div class="nm"><span class="x">아들</span><br><span style="font-size:25px;color:#FF6B6B;font-weight:700">엄마보다 먼저 사망</span></div></div>
  </div>
  <div class="arr">받는 사람을 다시 적기 전에 엄마도 사망 ↓ 대법원의 결론</div>
  <div class="out">
   <div class="box" style="border-color:#FFE45C"><div class="fr">1/2</div><div class="mo">2,500만원</div><div class="who2">아들의 아버지<br>(엄마와 이혼한 전 배우자)</div></div>
   <div class="box"><div class="fr">1/4</div><div class="mo">1,250만원</div><div class="who2">엄마의<br>아버지</div></div>
   <div class="box"><div class="fr">1/4</div><div class="mo">1,250만원</div><div class="who2">엄마의<br>어머니</div></div>
  </div>
 </div>
 <p style="font-size:29px;color:#D6D6D6;margin-top:26px;line-height:1.45">받는 사람이 먼저 떠나고 다시 적지 않으면 <b style="color:#fff">그 사람의 상속인</b>이 받아요. 여럿이면 <b style="color:#fff">법정상속분 비율</b>로 나눠요.</p>
 <div class="box" style="margin-top:24px;padding:24px 30px;border-color:#FFE45C">
  <p style="font-size:30px;color:#FFE45C;font-weight:800">살아 있는 가족이 지금 할 일</p>
  <p style="font-size:28px;color:#D6D6D6;line-height:1.45;margin-top:6px">받는 사람을 정하고 바꾸는 건 계약자 권리예요. 가족 중 누가 먼저 떠났다면 계약자가 보험사에 받는 사람 변경을 신청해 두세요.</p>
 </div>
 <div class="src">출처: 대법원 2025.2.20 선고 2022다306048 판결, 법률신문(2025.3.16), 상법 제733조. 금액은 판결의 비율로 계산했어요. 가족 구성이 다르면 나뉘는 몫도 달라져요.</div>""")

# 8 Q&A
S.append(STY + """
 <h2 style="margin-top:22px">많이 헷갈려 하는<br><span class="y">질문 4개</span></h2>
 <div class="qa" style="gap:18px;margin-top:32px">
  <div class="box" style="padding:24px 30px"><div class="q" style="font-size:33px">상속포기하면 사망보험금도 못 받나요?</div><div class="a" style="font-size:28px">받는 사람이 '상속인'이나 자녀 이름으로 적혀 있으면 그 사람 몫이라 포기와 따로 받을 수 있어요. 고인 본인이 받는 사람이면 상속재산이에요.</div></div>
  <div class="box" style="padding:24px 30px"><div class="q" style="font-size:33px">3개월이 지나서 빚을 알았어요</div><div class="a" style="font-size:28px">빚이 더 많다는 걸 큰 잘못 없이 몰랐다면, 안 날부터 3개월 안에 특별한정승인을 신청할 수 있어요.</div></div>
  <div class="box" style="padding:24px 30px"><div class="q" style="font-size:33px">고인의 형제가 온라인으로 해도 되나요?</div><div class="a" style="font-size:28px">정부24 온라인은 1·2순위 상속인만 돼요. 3순위인 형제자매는 주민센터에 가서 신청해요.</div></div>
  <div class="box" style="padding:24px 30px"><div class="q" style="font-size:33px">보험금을 받으면 세금은 없나요?</div><div class="a" style="font-size:28px">고인이 보험료를 냈다면 상속세 계산에 들어갈 수 있어요. 신고는 사망한 달의 말일부터 6개월 안이에요.</div></div>
 </div>
 <div class="src">출처: 대법원 2000다31502·2003다29463, 찾기쉬운 생활법령정보(특별한정승인), 도봉구 안심상속 안내, 한경MONEY(2025.7.1). 개별 사안은 법률 전문가와 확인하세요.</div>""")

# 9 마무리
S.append("""
 <h2 style="margin-top:36px">슬픈 와중에도<br><span class="y">순서 하나</span>만 챙기기</h2>
 <p class="lead" style="margin-top:16px">사망신고 하는 날, 조회 신청을 같이 하면 3개월을 벌어요.</p>
 <div class="note" style="margin-top:34px;padding:34px 40px 38px;margin-right:60px">
  <div style="font-size:32px;margin-bottom:10px">가족이 떠난 뒤 챙길 것</div>
  <div class="ck" style="font-size:46px"><span>사망신고 때 안심상속 같이 신청</span><span>20일 안에 결과 문자 확인</span><span>빚이 크면 3개월 안에 가정법원</span><span>내보험찾아줌, 3년 안에 청구</span><span>내 보험 받는 사람 칸 다시 보기</span></div>
 </div>
 <p style="font-size:30px;margin-top:34px;color:#BDBDBD">부모님 서류를 함께 챙길 형제자매에게 보내 주세요</p>
 <p style="font-size:30px;margin-top:14px;color:#BDBDBD">주제별 보험·돈 노트 더 보기 <b class="y" style="font-size:38px;font-weight:900">insusecretnote.com</b></p>
 <div class="src">일반 정보예요. 실제 상속과 보험금 지급은 가족 관계와 계약 내용에 따라 달라요.</div>""")

SLIDES = S

MOTION = {
    "3": {"dur": 5, "still_t": 4.8, "js": """
window.setT=function(t){
 document.querySelectorAll('#ld .st').forEach((e,k)=>{
  const a=c((t-0.2-k*0.42)/0.45);e.style.opacity=a;e.style.transform='translateX('+(1-eo(a))*-60+'px)';
 });
 const n=$('#nt');const b=c((t-2.6)/0.5);n.style.opacity=b;n.style.transform='rotate(-2deg) scale('+(0.85+0.15*eb(b))+')';
};"""},
}

CAPTION = """아버지 돌아가신 후
뭐부터 해야 하냐는 질문
정말 많이 올라와요

재산·빚 조회는 1년인데
빚을 물려받을지 정하는 건
3개월이에요

사망신고 하는 날
안심상속을 같이 신청하면
결과가 20일 안에 와요

받는 사람 칸을 그대로 둔
보험 한 건은
대법원까지 갔어요

부모님 서류를 챙기는
형제자매에게 보내 주세요

#안심상속 #사망보험금
#상속포기 #부모님보험
#보험비밀노트"""
