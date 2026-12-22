# 캐러셀 c24 · 직장인 돈 노트 ③ "연말정산, 이 9가지는 토해내요" 국세청이 꼽은 과다공제 9가지와 1월 일정
# 배정: week-2026-12-21 plan 캐러셀 1번(본부장님 무응답 자동 선택, 12/23 수요일 배정)
# 커뮤니티 키워드: "연말정산 토해냈어요", "부모님 공제 잘못 넣었다가 가산세 폭탄"(다음 뉴스 제목 2026.5),
#   "형제끼리 부모님 중복공제", "실손 받은 병원비 빼야 하나요"(삼쩜삼 도움말·위키독스 절세 글, 2026.12.23 조사)
# 계획서의 8가지 대신 국세청 원문(12/16)대로 9가지로 정리함(교육비 과다공제 포함)
# 구조 실험: 직전 3편(c21 질문에 차례로 답하기, c22 판정표 → 사건 카드, c23 달력 → 두 열 표 → 비교 → 타임라인)과 다르게
#   '적발 숫자 → 사람 공제 4 · 돈 공제 5(틀린 예 / 기준 두 줄 카드) → 두 열 표(이번 주 디자인 실험) → 1월 달력 → 고치는 시점 두 갈래'
# 공식·교차 출처:
#  - 국세청 보도자료 2026.12.16 (nttSn=1356780): 과다공제 ①~⑨, 일정(1.14 명단 등록, 1.15 간소화 개통, 1.15~1.17 의료비 신고센터,
#      1.19 일괄제공 동의, 4.9 환급 기한), 부양가족 소득금액 100만원(근로소득만 총급여 500만원), '25.12.31 이전 사망자
#  - 비즈니스워치 2026.12.16: 간소화 1월 15일 개통, 회사 1월 14일 명단 등록, 근로자 1월 19일까지 동의
#  - 뉴시스 2026.1.23: 지난해 8만명 넘는 근로자 점검, 맞벌이 자녀 중복은 5월 종소세 신고로 고침, 6억원 초과 주택 이자 제외, 실손보험금 차감
#  - SBS Biz 2026.3.19: 과다공제 적발 2020년 5만2천명 → 2024년 8만4천명, 추징 2023년 644억원, 주택자금 6.4배
#  - 뉴시스 2024.5.8·정책브리핑 2024.5.7: 5월 31일까지 종합소득세 신고로 정정·납부하면 가산세 없음
#  - 이투데이 2025.1.15·한국세정신문 2024.12.5: 과다공제 가산세 최대 40%(부당과소신고), 기본공제 150만원·경로우대 100만원 제외 사례
#  - 소득세법 제50조(기본공제 150만원)·제51조(경로우대 100만원)·제55조(과세표준 1,400만~5,000만원 15%)
#  - 부양가족 기준 300만원은 2027년 소득분부터: 국세청 2026.12.16, c18 출처(정책브리핑 2026.11.2 등)
# 넣지 않은 것: 일반 과소신고 가산세율(출처 1곳), 형제 중복 때 우선순위 세부, 중소기업 감면 업종 전체 목록
from kit import bino
from covers import cover, layout_for

SERIES = "보험회사 몰래 적어둔 노트"
LABEL = "직장인 돈 노트 ③"
TOPIC = "연말정산에서 세금을 다시 내게 되는 국세청 과다공제 9가지(소득 100만원 넘는 가족·형제 중복·작년 이전 사망자·같은 지출 나눠 공제·집 있는데 월세·6억원 넘는 집 이자·대학원과 장학금·실손보험금 받은 병원비·내가 안 낸 기부금·대상 아닌 중소기업 감면)·부모님 한 분 잘못 올리면 250만원 공제와 약 41만원·적발 5.2만→8.4만명·1월 일정(1.15 개통, 1.15~17 의료비 신고, 1.19 동의)·5월 31일까지 고치면 가산세 없음"
SOURCES = ["https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?nttSn=1356780 (국세청 2026.12.16 연말정산 안내·과다공제 유형)",
           "https://www.taxwatch.co.kr/article/tax/2026/12/16/0001 (비즈니스워치 2026.12.16 간소화 1월 15일·동의 1월 19일)",
           "https://www.newsis.com/view/NISX20260123_0003487493 (뉴시스 2026.1.23 과다공제 유형·8만명 점검)",
           "https://biz.sbs.co.kr/amp/article/20000298421 (SBS Biz 2026.3.19 적발 인원 연도별)",
           "https://www.newsis.com/view/NISX20240507_0002726156 (뉴시스 2024.5.8 5월 정정 시 가산세 없음)",
           "https://www.korea.kr/news/policyNewsView.do?newsId=148928889 (정책브리핑 2024.5.7 종소세 신고 때 정정)",
           "https://www.etoday.co.kr/news/view/2437786 (이투데이 2025.1.15 가산세 최대 40%)",
           "https://www.taxtimes.co.kr/mobile/article.html?no=267481 (한국세정신문 2024.12.5 과다공제 사례·기본공제 150만원·경로우대 100만원)",
           "https://help.3o3.co.kr/hc/ko/articles/42195775342489 (삼쩜삼 도움말, 주제 발굴용)"]

STY = """<style>
.bars{display:flex;align-items:flex-end;gap:18px;height:400px;margin-top:30px;padding:0 6px;border-bottom:3px solid #3A3A3A}
.bars .bc{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%}
.bars .bv{font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:44px;color:#fff;margin-bottom:8px}
.bars .bb{width:100%;background:#3A3A3A;border-radius:12px 12px 0 0}
.bars .bc.hot .bb{background:#FF6B6B}.bars .bc.hot .bv{color:#FF6B6B}
.bars .yr{font-size:26px;color:#9E9E9E;font-weight:700;margin-top:10px;text-align:center}
.why{display:flex;flex-direction:column;gap:18px;margin-top:56px}
.why .box{padding:28px 32px;font-size:33px;line-height:1.42;color:#D6D6D6}
.why b{color:#fff}
.it{display:flex;flex-direction:column;gap:16px;margin-top:28px}
.it .box{padding:22px 26px 24px}
.it .hd{display:flex;align-items:center;gap:16px}
.it .n{flex:none;width:52px;height:52px;border-radius:14px;background:#FF6B6B;color:#121212;font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:30px;display:flex;align-items:center;justify-content:center}
.it .t{font-size:34px;font-weight:800;color:#fff;line-height:1.25}
.it .ln{display:flex;gap:12px;margin-top:12px;font-size:27px;line-height:1.42;color:#C8C8C8}
.it .ln i{flex:none;font-style:normal;font-weight:900;font-size:22px;border-radius:8px;padding:3px 10px;margin-top:3px;height:fit-content}
.it .ln.x i{background:#3A2222;color:#FF8A8A}
.it .ln.o i{background:#FFE45C;color:#121212}
.it .ln.o{color:#fff}
.amt{width:100%;border-collapse:separate;border-spacing:0;margin-top:26px}
.amt th{width:64%;font-size:36px;color:#fff;font-weight:800;text-align:left;padding:30px 0;border-bottom:2px solid #2E2E2E;vertical-align:middle}
.amt th small{display:block;font-size:24px;color:#9E9E9E;font-weight:600;margin-top:4px}
.amt td{text-align:right;padding:30px 0;border-bottom:2px solid #2E2E2E;vertical-align:middle;white-space:nowrap}
.amt td .v{font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:92px;line-height:1;color:#FFE45C;letter-spacing:-.03em}
.amt td .u{font-size:32px;color:#FFE45C;font-weight:800;margin-left:6px}
.amt td .w{font-size:34px;color:#FFE45C;font-weight:800}
.amt tr.sum th{color:#FF6B6B}
.amt tr.sum td .v,.amt tr.sum td .u{color:#FF6B6B}
.amt tr.sum th,.amt tr.sum td{border-bottom:3px solid #FF6B6B}
.cal{display:flex;flex-direction:column;gap:30px;margin-top:44px}
.cal .r{display:flex;align-items:stretch;gap:20px}
.cal .d{flex:none;width:190px;background:#1C1C1C;border:2px solid #2E2E2E;border-radius:20px;text-align:center;padding:12px 0}
.cal .d .m{font-size:22px;color:#9E9E9E;font-weight:800}
.cal .d .dd{font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:64px;line-height:1.05;color:#fff}
.cal .r.hot .d{border:3px solid #FFE45C}.cal .r.hot .d .dd{color:#FFE45C}
.cal .r.red .d{border:3px solid #FF6B6B}.cal .r.red .d .dd{color:#FF6B6B}
.cal .x{flex:1;display:flex;flex-direction:column;justify-content:center}
.cal .x b{font-size:35px;color:#fff;font-weight:800;line-height:1.3}
.cal .x span{font-size:28px;color:#BDBDBD;line-height:1.4;margin-top:4px}
.fork{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:30px}
.fork .box{padding:32px 28px 36px}
.fork .lb{display:inline-block;font-size:26px;font-weight:900;border-radius:10px;padding:4px 14px}
.fork .ok .lb{background:#FFE45C;color:#121212}.fork .ng .lb{background:#FF6B6B;color:#121212}
.fork .big{font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:64px;line-height:1.1;margin-top:18px}
.fork .ok .big{color:#FFE45C}.fork .ng .big{color:#FF6B6B}
.fork p{font-size:29px;line-height:1.45;color:#D6D6D6;margin-top:12px}
.fork p b{color:#fff}
</style>"""

S = []
# 1 표지 (B2 큰 숫자 + 비노 옆, 숫자형)
S.append(cover(layout_for(24),
               "연말정산<br>이 9가지는<br><span class=\"r\">토해내요</span>",
               big="8.4만", big_label="과다공제로 다시 걸린 근로자",
               pose="think", accent="r",
               source="2024년 적발 인원이에요. 4년 전보다 60% 넘게 늘었어요"))

# 2 왜 봄에 걸리나 + 적발 추이 (움직이는 장)
S.append(STY + """
 <h2 style="margin-top:22px">1월에 환급받고<br><span class="r">봄에 다시 걷어 가요</span></h2>
 <div class="bars" id="bars">
  <div class="bc"><div class="bv" data-n="5.2">5.2만</div><div class="bb" data-h="190"></div></div>
  <div class="bc"><div class="bv" data-n="6.9">6.9만</div><div class="bb" data-h="252"></div></div>
  <div class="bc hot"><div class="bv" data-n="8.4">8.4만</div><div class="bb" data-h="306"></div></div>
 </div>
 <div style="display:flex;gap:18px;padding:0 6px"><div class="yr" style="flex:1">2020년</div><div class="yr" style="flex:1">2023년</div><div class="yr" style="flex:1">2024년</div></div>
 <div class="why">
  <div class="box">회사는 내가 낸 서류만 보고 <b>1월 월급에 환급</b>해 줘요</div>
  <div class="box">국세청은 그 뒤에 <b>가족 소득, 사망 신고, 중복 공제</b>를 맞춰 봐요</div>
  <div class="box">틀린 게 나오면 <b>덜 낸 세금에 가산세까지</b> 붙어서 돌아와요</div>
 </div>
 <div class="src">출처: SBS Biz(2026.3.19, 과다공제 적발 인원·공제 유형 간 중복 제외), 뉴시스(2026.1.23, 지난해 8만명 넘게 점검). 2023년 추징세액은 644억원이었어요.</div>""")

# 3 사람 공제 4가지
S.append(STY + """
 <h2 style="margin-top:22px">가족을 올릴 때<br><span class="r">틀리는 4가지</span></h2>
 <div class="it">
  <div class="box"><div class="hd"><div class="n">1</div><div class="t">소득 기준을 넘은 가족</div></div>
   <div class="ln x"><i>틀린 예</i><span>연금·월세 수입이 있는 부모님을 그대로 올림</span></div>
   <div class="ln o"><i>기준</i><span>소득금액 100만원, 근로소득만 있으면 총급여 500만원 이하</span></div></div>
  <div class="box"><div class="hd"><div class="n">2</div><div class="t">한 사람을 두 명이 공제</div></div>
   <div class="ln x"><i>틀린 예</i><span>형제가 같은 부모님을, 맞벌이 부부가 같은 아이를 각자 올림</span></div>
   <div class="ln o"><i>기준</i><span>가족 한 명은 한 사람만 공제받아요</span></div></div>
  <div class="box"><div class="hd"><div class="n">3</div><div class="t">작년 이전에 돌아가신 가족</div></div>
   <div class="ln x"><i>틀린 예</i><span>2025년 12월 31일 이전에 돌아가신 분을 올림</span></div>
   <div class="ln o"><i>기준</i><span>올해 돌아가셨다면 올해까지만 공제돼요</span></div></div>
  <div class="box"><div class="hd"><div class="n">4</div><div class="t">같은 지출을 나눠서 공제</div></div>
   <div class="ln x"><i>틀린 예</i><span>부모님 병원비·카드값을 형제가 반씩 넣음</span></div>
   <div class="ln o"><i>기준</i><span>그 가족을 공제받은 사람만 넣을 수 있어요</span></div></div>
 </div>
 <div class="src">출처: 국세청 보도자료(2026.12.16) 자주 실수하는 과다공제 유형, 뉴시스(2026.1.23). 2026년에 번 소득 기준이에요.</div>""")

# 4 돈 공제 5가지
S.append(STY + """
 <h2 style="margin-top:22px">돈을 넣을 때<br><span class="r">틀리는 5가지</span></h2>
 <div class="it" style="gap:14px">
  <div class="box"><div class="hd"><div class="n">5</div><div class="t">집이 있는데 월세·주택 공제</div></div>
   <div class="ln o"><i>기준</i><span>무주택이어야 하고, 기준시가 6억원 넘는 집의 대출 이자는 빠져요</span></div></div>
  <div class="box"><div class="hd"><div class="n">6</div><div class="t">대학원비, 장학금 받은 등록금</div></div>
   <div class="ln o"><i>기준</i><span>대학원은 본인만, 회사 학자금·장학금은 빼고 넣어요</span></div></div>
  <div class="box"><div class="hd"><div class="n">7</div><div class="t">실손보험금 받은 병원비</div></div>
   <div class="ln o"><i>기준</i><span>보험금과 본인부담상한제 환급금은 의료비에서 빼요</span></div></div>
  <div class="box"><div class="hd"><div class="n">8</div><div class="t">내가 안 낸 기부금</div></div>
   <div class="ln o"><i>기준</i><span>정치자금·고향사랑기부금은 낸 본인만, 영수증 한 장은 한 명만</span></div></div>
  <div class="box"><div class="hd"><div class="n">9</div><div class="t">대상이 아닌 중소기업 감면</div></div>
   <div class="ln o"><i>기준</i><span>대표의 배우자·최대주주, 보건업·금융보험업 등은 대상이 아니에요</span></div></div>
 </div>
 <div class="src">출처: 국세청 보도자료(2026.12.16), 뉴시스(2026.1.23). 세부 조건은 국세청 연말정산 안내 책자에서 확인하세요.</div>""")

# 5 두 열 표 (이번 주 디자인 실험, 움직이는 장)
S.append(STY + """
 <h2 style="margin-top:22px">부모님 한 분을<br>잘못 올렸다면 <span class="r">빠지는 것</span></h2>
 <table class="amt" id="amt">
  <tr><th>기본공제<small>부양가족 1명</small></th><td><span class="v" data-n="150">150</span><span class="u">만원</span></td></tr>
  <tr><th>경로우대공제<small>70세 이상이면</small></th><td><span class="v" data-n="100">100</span><span class="u">만원</span></td></tr>
  <tr><th>그분 보험료·카드·기부금<small>함께 빠져요. 의료비는 예외</small></th><td><span class="w">같이 제외</span></td></tr>
  <tr class="sum"><th>다시 내는 세금<small>세율 15% 구간, 지방소득세 포함</small></th><td><span class="u">약 </span><span class="v" data-n="41">41</span><span class="u">만원</span></td></tr>
 </table>
 <p style="font-size:28px;color:#D6D6D6;margin-top:26px;line-height:1.45">250만원 × 15% = 37만 5천원, 여기에 지방소득세 10%를 더하면 <b style="color:#fff">41만 2,500원</b>이에요. 5월이 지나 적발되면 <b style="color:#fff">가산세</b>가 더 붙어요.</p>
 <div class="src">근거: 소득세법 제50조·제51조·제55조(과세표준 1,400만~5,000만원 15%), 한국세정신문(2024.12.5) 국세청 사례. 세율 구간과 보험료·카드 사용액에 따라 금액이 달라져요.</div>""")

# 6 1월 달력 (장 첫 문장을 날짜로 시작하는 흐름)
S.append(STY + """
 <h2 style="margin-top:22px">1월 15일 전에<br><span class="y">달력에 적어 두세요</span></h2>
 <div class="cal">
  <div class="r"><div class="d"><div class="m">1월</div><div class="dd">14</div></div><div class="x"><b>회사가 직원 명단 등록</b><span>간소화 자료를 회사가 한 번에 받는 곳이라면</span></div></div>
  <div class="r hot"><div class="d"><div class="m">1월</div><div class="dd">15</div></div><div class="x"><b>간소화 서비스 열림</b><span>가족 소득과 형제 중복부터 확인하세요</span></div></div>
  <div class="r"><div class="d"><div class="m">1월</div><div class="dd">15~17</div></div><div class="x"><b>안 보이는 의료비 신고</b><span>조회되지 않는 병원비를 신고하는 기간</span></div></div>
  <div class="r hot"><div class="d"><div class="m">1월</div><div class="dd">19</div></div><div class="x"><b>자료 제공 동의 마감</b><span>회사 일괄제공을 쓰려면 근로자가 동의해요</span></div></div>
  <div class="r red"><div class="d"><div class="m">5월</div><div class="dd">31</div></div><div class="x"><b>틀린 걸 스스로 고치는 마지막 날</b><span>종합소득세 신고로 정정하고 덜 낸 세금을 내요</span></div></div>
 </div>
 <div class="src">출처: 국세청 보도자료(2026.12.16), 비즈니스워치(2026.12.16), 뉴시스(2024.5.8). 회사 환급금의 법정 지급 기한은 4월 9일이에요.</div>""")

# 7 고치는 시점 두 갈래 (비노)
S.append(STY + f"""
 {bino('point', 150, 'position:absolute;right:60px;top:126px;transform:rotate(6deg)')}
 <h2 style="margin-top:22px;margin-right:170px">이미 넣었다면<br><span class="y">언제 고치느냐</span>가 달라요</h2>
 <div class="fork">
  <div class="box ok"><span class="lb">5월 31일까지</span><div class="big">가산세 0원</div>
   <p>종합소득세 신고 때 잘못 넣은 공제를 빼고 <b>덜 낸 세금만</b> 내면 돼요</p>
   <p>맞벌이 부부 자녀 중복도 이때 한 명을 빼고 신고해요</p>
   <p>홈택스에서 직접 하거나 세무서에서 도움을 받아요</p></div>
  <div class="box ng"><span class="lb">그 뒤 적발되면</span><div class="big">+ 가산세</div>
   <p>국세청이 하반기에 점검해서 <b>수정신고 안내</b>를 보내요</p>
   <p>고의로 부풀린 경우는 가산세가 <b>최대 40%</b>까지 붙어요</p>
   <p>안내를 받으면 미루지 말고 바로 고치는 게 덜 내요</p></div>
 </div>
 <div class="note" style="margin-top:56px;font-size:35px;padding:28px 34px;margin-right:60px">세금을 내지 않고 신고만 하면<br>납부지연 가산세는 따로 붙어요</div>
 <div class="src">출처: 뉴시스(2024.5.8), 정책브리핑(2024.5.7), 뉴시스(2026.1.23), 이투데이(2025.1.15), 한국세정신문(2024.12.5, 부당과소신고 40%).</div>""")

# 8 헷갈리는 질문
S.append(STY + """<style>.qa .box{padding:26px 30px}.qa .q{font-size:33px}.qa .a{font-size:29px;margin-top:10px}</style>
 <h2 style="margin-top:22px">많이 묻는 질문</h2>
 <div class="qa" style="gap:20px">
  <div class="box"><div class="q">부양가족 기준이 300만원으로 올랐다던데요?</div><div class="a">2027년에 번 소득부터예요. 1월에 하는 이번 연말정산은 아직 100만원이에요.</div></div>
  <div class="box"><div class="q">간소화에 떴으니 넣어도 되는 거죠?</div><div class="a">간소화는 영수증을 모아 보여 줄 뿐이에요. 공제 대상인지는 본인이 확인해야 해요.</div></div>
  <div class="box"><div class="q">형제 중 누가 부모님을 올려야 하나요?</div><div class="a">누가 올려도 되지만 한 명만이에요. 둘 다 올리면 국세청이 정한 순서로 한쪽을 빼고 세금을 다시 걷어요.</div></div>
  <div class="box"><div class="q">실손보험금은 다 빼야 하나요?</div><div class="a">그해 병원비 중 보험금으로 돌려받은 만큼만 빼고, 나머지는 공제돼요.</div></div>
 </div>
 <div class="src">출처: 국세청 보도자료(2026.12.16), 뉴시스(2026.1.23). 보험금 지급 시점과 금액은 보험사·상품에 따라 다를 수 있어요.</div>""")

# 9 마무리 (비노)
S.append(f"""
 {bino('check', 200, 'position:absolute;right:50px;top:120px;transform:rotate(6deg)')}
 <h2 style="margin-top:36px;margin-right:220px">1월 15일에<br><span class="y">먼저 볼 다섯 가지</span></h2>
 <div class="note" style="margin-top:34px;padding:34px 40px 38px;margin-right:60px">
  <div style="font-size:32px;margin-bottom:10px">공제 넣기 전에</div>
  <div class="ck" style="font-size:44px"><span>부모님 연금·월세 수입 확인</span><span>형제끼리 누가 올릴지 정하기</span><span>작년 이전 돌아가신 가족 빼기</span><span>실손으로 받은 병원비 빼기</span><span>틀렸으면 5월 31일 전에</span></div>
 </div>
 <p style="font-size:30px;margin-top:34px;color:#BDBDBD">부모님 같이 모시는 형제에게 보내 주세요</p>
 <p style="font-size:30px;margin-top:14px;color:#BDBDBD">주제별 보험·돈 노트 더 보기 <b class="y" style="font-size:38px;font-weight:900">insusecretnote.com</b></p>
 <div class="src">일반 정보예요. 개인별 공제 여부는 국세청 홈택스와 연말정산 안내 책자에서 확인하세요.</div>""")

SLIDES = S

MOTION = {
    "2": {"dur": 5, "still_t": 4.8, "js": """
window.setT=function(t){
 document.querySelectorAll('#bars .bc').forEach((e,k)=>{
  const a=eo(c((t-0.3-k*0.5)/1.0));const bb=e.querySelector('.bb');const bv=e.querySelector('.bv');
  bb.style.height=(+bb.dataset.h*a)+'px';bv.textContent=(+bv.dataset.n*a).toFixed(1)+'만';bv.style.opacity=c(a*3);
 });
 document.querySelectorAll('.why .box').forEach((e,k)=>{const b=eo(c((t-2.2-k*0.35)/0.5));e.style.opacity=0.1+0.9*b;e.style.transform='translateX('+(30*(1-b))+'px)';});
};"""},
    "5": {"dur": 5, "still_t": 4.8, "js": """
window.setT=function(t){
 document.querySelectorAll('#amt tr').forEach((r,k)=>{
  const a=c((t-0.3-k*0.6)/0.8);const v=r.querySelector('.v');
  if(v){v.textContent=Math.round(+v.dataset.n*eo(a));}
  r.style.opacity=0.15+0.85*c(a*2.5);
 });
};"""},
}

CAPTION = """연말정산 끝났는데
봄에 토해냈다는 분들
꽤 많으시죠

국세청이 자주 틀린다고
꼽은 게 9가지예요
가족 공제 4개, 돈 공제 5개

부모님 한 분 잘못 올리면
약 41만원을 다시 내요
세율 15% 구간 기준이에요

틀렸다면 5월 31일까지
고치면 가산세가 없어요

부모님 같이 모시는
형제에게 보내 주세요

#연말정산 #과다공제
#부양가족공제 #13월의월급
#보험비밀노트"""
