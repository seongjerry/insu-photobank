# 캐러셀 c26 · 부모님 돈 노트 ① "엄마는 연금 0원인데 왜 건보료가 나와요?" 부모님이 내 건강보험에서 빠지는 기준
# 배정: week-2026-12-28 plan 없음(총괄 보고 07:40 전). 직전 plan(week-2026-12-21) 캐러셀 3번 예비 후보를 직접 조사로 다시 골라 씀
# 커뮤니티 키워드: "건강보험 피부양자 자격상실 예정안내"(블라인드), "아버님, 이제는 건보료 내셔야 해요"(SBS Biz 제목, 자녀 질문형),
#   "국민연금 200만원 받는다 좋아했는데 날벼락"(재테크 커뮤니티·기사 제목 반복), 영역 지도 '은퇴한 부모님 건강보험료'(아직 안 써 본 영역)
# 후보 점수(RESEARCH 1장 다섯 질문): 1) 부모님 피부양자 탈락 기준 9점(새 영역) 2) 빙판 낙상 누구에게 청구 8점(새 영역, 판결 출처 한 매체뿐)
#   3) 2027년 달라지는 우리 집 돈 6점(c18과 겹침) → 1번
# 릴스 ep61(12/27)과 같은 주제. c25·ep60처럼 릴스 다음 캐러셀로 깊게 확장(세 관문·들어가는 돈·연기연금 분기점·통지 뒤 순서)
# 구조 실험: 직전 3편(c23 달력·두 열 표·타임라인, c24 적발 숫자·카드·달력, c25 계산 세 줄·금액표·영수증)과 다르게
#   '통지서 한 장으로 시작 → 세 관문 판정 → 들어가는 돈과 안 들어가는 돈 두 칸 → 연기연금 분기점 막대(움직이는 장) → 숫자 네 칸과 끝난 경감 → 통지 뒤 순서 → Q&A → 체크'
#   디자인 실험: 2장을 종이 통지서(예시) 한 장으로 시작
# 공식·교차 출처:
#  - 국민건강보험법 시행규칙 [별표 1의2] (2022.9.1 개정): 소득 합계 연 2천만원 이하, 사업소득 원칙 없음(연 500만원 이하 예외),
#      재산세 과세표준 5억4천만원 이하 / 5억4천만원 초과 9억원 이하면 소득 1천만원 이하 / 형제자매 1억8천만원 이하
#  - KB Think 피부양자 안내(2025.10.22), 세무가이드(2026.12.27 수정): 같은 기준 교차, 형제자매 30세 미만·65세 이상, 90일 신고, 통지 뒤 정정 요청
#  - 정책브리핑 사실은 이렇습니다(복지부 2023.2.7), 매일신문 2026.10.11: 부부 중 한 명만 넘어도 둘 다 상실
#  - SBS Biz 2025.4.24, 매일신문 2026.10.11: 2022.9~2025.2 공적연금 때문에 탈락 31만4,474명, 공무원연금 69.8%, 배우자 동반 11만6,306명(37%),
#      탈락자 평균 지역보험료 월 9만9,190원, 4년 한시 경감 80·60·40·20%는 2026년 8월까지
#  - SBS Biz 2026.2.6, 미래에셋투자와연금센터 2025.1.16: 피부양자 판단 때 공적연금 100% 반영, 사적연금·기초연금에는 건보료 부과 안 함,
#      장애·유족연금 비과세, 조기수령 1년당 6% 최대 30% 감액, 기준 월 약 167만원
#  - 매일신문 2026.10.11: 연기연금 1년 7.2% 최대 5년 36%, 5년 연기 분기점 월 122만5,490원(직접 다시 계산: 2천만원/12/1.36)
# 넣지 않은 것: 금융소득 1천만원 기준(두 번째 공식 출처 못 찾음), 일용근로소득 부과(추진 중), 매년 2월 일괄 정리(한 곳만 확인)
from kit import bino
from covers import cover, layout_for

SERIES = "보험회사 몰래 적어둔 노트"
LABEL = "부모님 돈 노트 ①"
TOPIC = "부모님이 자녀 건강보험 피부양자에서 빠지는 기준: 통지서 예시(배우자 동반 상실)·세 관문(소득 합계 연 2천만원·월 약 167만원, 사업소득, 재산세 과표 5.4억·9억, 형제자매 1.8억)·들어가는 돈(공적연금 100%)과 안 들어가는 돈(사적연금·기초연금·장애·유족연금)·연기연금 분기점(1년 155만·3년 137만·5년 122.5만원)·31만4,474명·69.8%·37%·월 9만9,190원·경감 2026년 8월 종료·통지 뒤 순서·Q&A"
SOURCES = ["https://www.law.go.kr/flDownload.do?flSeq=120798031 (국민건강보험법 시행규칙 별표 1의2 피부양자 소득·재산요건, 2022.9.1)",
           "https://kbthink.com/life/daily/health-insurance-dependent.html (KB Think 피부양자 등록·상실, 2025.10.22)",
           "https://guide.taxmedicenter.com/health-insurance-dependent/ (세무가이드 피부양자 요건·통지 뒤 대응, 2026.12.27 수정)",
           "https://m.korea.kr/news/actuallyView.do?newsId=148911440 (정책브리핑 복지부 2023.2.7 부부 동반 상실)",
           "https://www.imaeil.com/page/view/2026101106154788977 (매일신문 2026.10.11 연기연금 분기점·탈락 현황·경감 종료)",
           "https://biz.sbs.co.kr/amp/article/20000230577 (SBS Biz 2025.4.24 31만4,474명·경감 80/60/40/20%)",
           "https://biz.sbs.co.kr/amp/article/20000290232 (SBS Biz 2026.2.6 사적연금·기초연금 미부과, 조기수령 감액)",
           "https://investpension.miraeasset.com/contents/view.do?idx=22668 (미래에셋투자와연금센터 2025.1.16 피부양자 판단 연금 100%)",
           "https://www.teamblind.com/kr/post/건강보험-피부양자-자격상실-예정안내-RvgCcUAa (블라인드, 주제 발굴용)"]

STY = """<style>
.paper{margin-top:40px;background:#F4F1E8;color:#222;border-radius:4px;padding:40px 44px 36px;box-shadow:0 16px 36px rgba(0,0,0,.65);transform:rotate(-1.2deg);position:relative}
.paper .ttl{font-size:40px;font-weight:900;text-align:center;letter-spacing:-.03em;border-bottom:3px double #555;padding-bottom:14px}
.paper .ex{position:absolute;right:26px;top:-18px;background:#FF6B6B;color:#fff;font-size:22px;font-weight:900;border-radius:8px;padding:4px 12px;transform:rotate(4deg)}
.paper table{margin-top:16px;font-size:32px}
.paper th,.paper td{border-bottom:2px solid #D3CEC0;padding:16px 6px;color:#222}
.paper tbody th{width:210px;color:#666;font-weight:700;font-size:28px}
.paper td b{color:#C62828;font-weight:900}
.paper .hand{font-family:NanumPen,cursive;font-size:60px;color:#1E5BD8;margin-top:14px;transform:rotate(-2deg);font-weight:400;letter-spacing:0}
.gate{display:flex;flex-direction:column;gap:22px;margin-top:40px}
.gate .g{display:flex;gap:22px;background:#1C1C1C;border:2px solid #2E2E2E;border-radius:24px;padding:28px 30px}
.gate .k{flex:none;width:70px;height:70px;border-radius:20px;background:#FFE45C;color:#121212;font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:38px;display:flex;align-items:center;justify-content:center}
.gate h3{font-size:36px;font-weight:900;color:#fff;line-height:1.3}
.gate p{font-size:30px;color:#BDBDBD;line-height:1.45;margin-top:6px}
.gate p b{color:#FFE45C;font-weight:800}
.lv{display:flex;gap:10px;margin-top:12px}
.lv span{flex:1;border-radius:12px;padding:14px 8px;text-align:center;font-size:26px;font-weight:800;line-height:1.3}
.lv .ok{background:#24402A;color:#9BE3A8}.lv .mid{background:#4A4020;color:#FFE45C}.lv .no{background:#4A2424;color:#FF9C9C}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:30px}
.cols .box{padding:26px 26px 28px}
.cols .hd{font-size:31px;font-weight:900;padding-bottom:14px;border-bottom:3px solid}
.cols .in .hd{color:#FF6B6B;border-color:#FF6B6B}.cols .out .hd{color:#7FB2FF;border-color:#7FB2FF}
.cols ul{list-style:none;display:flex;flex-direction:column;gap:22px;margin-top:22px}
.cols li{font-size:32px;line-height:1.36;color:#E0E0E0;font-weight:700}
.cols li small{display:block;font-size:25px;color:#9E9E9E;font-weight:600;margin-top:2px}
.bars{display:flex;flex-direction:column;gap:22px;margin-top:30px}
.bars .bl{display:flex;align-items:center;gap:18px}
.bars .lb{flex:none;width:150px;font-size:29px;font-weight:800;color:#fff}
.bars .tr{position:relative;flex:1;height:64px;background:#1C1C1C;border:2px solid #2E2E2E;border-radius:14px;overflow:hidden}
.bars .fl{position:absolute;left:0;top:0;bottom:0;background:#7FB2FF;border-radius:12px 0 0 12px}
.bars .vl{position:absolute;right:16px;top:50%;transform:translateY(-50%);font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:40px;color:#fff}
.line{position:absolute;top:-8px;bottom:-8px;width:4px;background:#FF6B6B}
.four{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:30px}
.four .box{padding:24px 26px}
.four .k{font-size:25px;color:#9E9E9E;font-weight:700;line-height:1.35}
.four .v{font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:66px;line-height:1.1;color:#FFE45C;margin-top:6px;letter-spacing:-.02em}
.four .v small{font-family:Paperlogy;font-size:28px;font-weight:800;margin-left:4px}
.four .d{font-size:24px;color:#BDBDBD;line-height:1.38;margin-top:4px}
.end{margin-top:26px}
.end .yrs{display:flex;gap:10px;margin-top:14px}
.end .yrs span{flex:1;text-align:center;background:#1C1C1C;border:2px solid #2E2E2E;border-radius:14px;padding:14px 4px;font-size:24px;color:#8C8C8C;font-weight:700}
.end .yrs b{display:block;font-family:Kkakdugi,Paperlogy;font-size:46px;color:#8C8C8C;text-decoration:line-through;text-decoration-color:#FF6B6B;text-decoration-thickness:4px}
</style>"""

S = []
# 1 표지 (B1 제목 위 + 비노 가운데, 반전형)
S.append(cover(layout_for(26),
               "엄마는 연금 0원인데<br>왜 <span class=\"r\">건보료</span>가<br>나와요?",
               chip="피부양자 자격상실 안내 받았다면", pose="sad", accent="r"))

# 2 통지서 한 장으로 시작 (디자인 실험)
S.append(STY + """
 <h2 style="margin-top:22px">우편함에 이런 안내가<br><span class="r">두 분 이름으로</span> 왔어요</h2>
 <div class="paper">
  <span class="ex">예시</span>
  <div class="ttl">건강보험 피부양자 자격상실 안내</div>
  <table>
   <tr><th>대상</th><td>아버지, 어머니</td></tr>
   <tr><th>아버지 사유</th><td>소득요건 <b>초과</b> (공적연금)</td></tr>
   <tr><th>어머니 사유</th><td><b>배우자</b>의 소득요건 초과</td></tr>
   <tr><th>이후</th><td>지역가입자로 바뀌어 보험료가 따로 나와요</td></tr>
  </table>
  <div class="hand">엄마는 소득이 하나도 없는데?</div>
 </div>
 <div class="box" style="margin-top:46px;font-size:34px;line-height:1.5;color:#D6D6D6;padding:36px 38px">부부는 <b style="color:#fff">한 사람만 기준을 넘어도 둘 다</b> 빠져요. 연금 때문에 빠진 31만 4,474명 중 <b style="color:#FF6B6B">11만 6,306명(37%)</b>이 이렇게 배우자 때문에 함께 빠졌어요.</div>
 <div class="src">출처: 정책브리핑 사실은 이렇습니다(보건복지부 2023.2.7), SBS Biz(2025.4.24), 매일신문(2026.10.11). 인원은 2022년 9월부터 2025년 2월까지 공적연금 소득 때문에 빠진 사람이에요.</div>""")

# 3 세 관문
S.append(STY + """
 <h2 style="margin-top:22px">부모님이 내 건강보험에<br><span class="y">남는 세 관문</span></h2>
 <div class="gate">
  <div class="g"><div class="k">1</div><div><h3>소득 합계 연 2천만원 이하</h3><p>연금·근로·사업 등을 모두 더해서요. 연금만 받으면 <b>월 약 167만원</b>이 선이에요. 1원이라도 넘으면 빠져요</p></div></div>
  <div class="g"><div class="k">2</div><div><h3>사업소득은 없어야 해요</h3><p>사업자등록이 있으면 소득이 조금만 있어도 빠져요. 등록 없이 연 500만원 이하면 없는 것으로 봐요(주택임대소득이 있으면 이 예외는 안 돼요)</p></div></div>
  <div class="g"><div class="k">3</div><div><h3>재산세 과세표준</h3><p>공시가격이 아니라 재산세 고지서의 과세표준 합계로 봐요</p>
   <div class="lv"><span class="ok">5억4천만원 이하<br>1번 기준 그대로</span><span class="mid">9억원 이하<br>소득 1천만원 이하만</span><span class="no">9억원 초과<br>안 돼요</span></div></div></div>
 </div>
 <div class="src">출처: 국민건강보험법 시행규칙 별표 1의2(2022.9.1 개정), KB Think(2025.10.22), 세무가이드(2026.12). 형제자매는 30세 미만·65세 이상 등 조건에 재산 1억8천만원 이하예요.</div>""")

# 4 들어가는 돈과 안 들어가는 돈 (비노 쉿)
S.append(STY + f"""
 {bino('shh', 170, 'position:absolute;right:56px;top:122px;transform:rotate(6deg)')}
 <h2 style="margin-top:22px;margin-right:190px">2천만원에<br><span class="r">들어가는 돈</span>과<br><span class="b">안 들어가는 돈</span></h2>
 <div class="cols">
  <div class="box in"><div class="hd">더해서 봐요</div><ul>
   <li>국민연금 노령연금<small>받는 금액 100%</small></li>
   <li>공무원·사학·군인연금<small>빠진 사람의 69.8%가 공무원연금</small></li>
   <li>근로소득·사업소득</li>
   <li>이자·배당<small>금액에 따라 반영 방식이 달라요</small></li>
  </ul></div>
  <div class="box out"><div class="hd">건보료 안 붙어요</div><ul>
   <li>연금저축·퇴직연금<small>연금계좌로 받는 사적연금</small></li>
   <li>기초연금</li>
   <li>장애연금·유족연금<small>비과세라 빼고 봐요</small></li>
  </ul></div>
 </div>
 <div class="note" style="margin-top:40px;font-size:31px;line-height:1.45;font-weight:700">국민연금 월 100만원 + 연금저축 월 100만원이면 공적연금 연 1,200만원만 봐서 선 아래예요</div>
 <div class="src">출처: 미래에셋투자와연금센터(2025.1.16, 피부양자 판단 때 연금 100%), SBS Biz(2026.2.6, 사적연금·기초연금 미부과), 세무가이드(장애·유족연금 비과세), SBS Biz(2025.4.24, 69.8%).</div>""")

# 5 연기연금 분기점 (움직이는 장)
S.append(STY + """
 <h2 style="margin-top:22px">국민연금 미뤘다가<br><span class="r">선을 넘는</span> 집</h2>
 <p class="lead">1년 미룰 때마다 7.2%씩, 5년이면 36% 늘어요. 그런데 늘어난 금액이 <b>월 약 167만원</b>을 넘으면 빠져요</p>
 <p style="font-size:27px;color:#9E9E9E;margin-top:22px;font-weight:700">지금 연금이 이 금액을 넘으면 선을 넘어요</p>
 <div class="bars" id="bars">
  <div class="bl"><span class="lb">1년 미룸</span><div class="tr"><div class="fl" data-w="62"></div><span class="vl" data-n="1554726">155만 4,726원</span></div></div>
  <div class="bl"><span class="lb">3년 미룸</span><div class="tr"><div class="fl" data-w="54.7"></div><span class="vl" data-n="1370614">137만 614원</span></div></div>
  <div class="bl"><span class="lb">5년 미룸</span><div class="tr"><div class="fl" data-w="48.9" style="background:#FF6B6B"></div><span class="vl" data-n="1225490">122만 5,490원</span></div></div>
 </div>
 <div class="note" style="margin-top:44px;font-size:33px;line-height:1.45;font-weight:700">월 130만원 받던 분이 5년 미루면 176만 8천원. 월 46만 8천원 더 받지만, 건보료가 따로 나와요</div>
 <div class="box" style="margin-top:36px;font-size:28px;line-height:1.5;color:#D6D6D6">피하려고 앞당겨 받으면 1년에 6%씩, 최대 <b style="color:#FF6B6B">30%가 평생</b> 깎여요. 연금은 매년 물가만큼 올라서 지금 선 바로 아래여도 몇 년 뒤 넘을 수 있어요.</div>
 <div class="src">출처: 매일신문(2026.10.11), SBS Biz(2026.2.6). 연 2천만원 ÷ 12 ÷ (1 + 늘어나는 비율)로 직접 계산했고, 미루는 동안의 물가 인상은 뺐어요.</div>""")

# 6 숫자 네 칸과 끝난 경감
S.append(STY + """
 <h2 style="margin-top:22px">숫자로 보면<br><span class="y">남의 집 일이 아니에요</span></h2>
 <div class="four">
  <div class="box"><div class="k">연금 때문에<br>피부양자에서 빠진 사람</div><div class="v">31만<small>4,474명</small></div><div class="d">2022년 9월~2025년 2월</div></div>
  <div class="box"><div class="k">그중<br>공무원연금 받는 분</div><div class="v">69.8<small>%</small></div><div class="d">국민연금은 4만 7,620명</div></div>
  <div class="box"><div class="k">배우자 때문에<br>함께 빠진 분</div><div class="v" style="color:#FF6B6B">37<small>%</small></div><div class="d">11만 6,306명</div></div>
  <div class="box"><div class="k">빠진 뒤 내는<br>평균 지역보험료</div><div class="v">9만<small>9,190원</small></div><div class="d">한 달, 2025년 2월 기준</div></div>
 </div>
 <div class="end">
  <p style="font-size:31px;font-weight:800;color:#fff;margin-top:30px">빠진 첫해 보험료를 깎아 주던 제도는 <span class="r">끝났어요</span></p>
  <div class="yrs"><span><b>80%</b>1년차</span><span><b>60%</b>2년차</span><span><b>40%</b>3년차</span><span><b>20%</b>4년차</span></div>
  <p style="font-size:27px;color:#BDBDBD;margin-top:16px;line-height:1.45">2022년 개편 때 만든 4년 한시 경감이 2026년 8월로 끝나서, 지금 빠지면 처음부터 다 내요.</p>
 </div>
 <div class="src">출처: SBS Biz(2025.4.24), 매일신문(2026.10.11). 둘 다 건강보험공단 자료를 인용했어요.</div>""")

# 7 통지 받은 뒤 순서
S.append(STY + """
 <h2 style="margin-top:22px">안내를 받았다면<br><span class="y">이 순서로</span></h2>
 <div class="rows" style="gap:24px">
  <div class="row"><div class="num">1</div><div><h3>사유와 상실일부터 봐요</h3><p>본인 소득인지, 배우자 소득인지, 재산인지에 따라 할 일이 달라요</p></div></div>
  <div class="row"><div class="num">2</div><div><h3>잡힌 소득·재산 내역을 확인해요</h3><p>건강보험공단에 어떤 자료가 반영됐는지 물어보면 돼요</p></div></div>
  <div class="row"><div class="num">3</div><div><h3>잘못 잡혔거나 줄었다면 조정 신청</h3><p>폐업·퇴직으로 소득이 없어졌다면 폐업사실증명 같은 서류를 붙여 공단에 문의해요</p></div></div>
  <div class="row"><div class="num">4</div><div><h3>다시 선 아래로 내려가면 재등록</h3><p>자녀(직장가입자)가 피부양자 취득 신고를 해요. 사유가 생기고 90일 안에 해야 거슬러 인정돼요</p></div></div>
 </div>
 <div class="box" style="margin-top:34px;font-size:29px;line-height:1.5;color:#D6D6D6">기준은 <b style="color:#fff">부모님 본인의 소득과 재산</b>이에요. 다른 형제 회사 밑으로 옮겨도 결과는 같아요.</div>
 <div class="src">출처: 세무가이드(2026.12, 통지 뒤 대응), KB Think(2025.10.22, 90일 신고), 시행규칙 별표 1의2. 개인 상황은 건강보험공단에 확인하세요.</div>""")

# 8 많이 묻는 질문
S.append(STY + """<style>.qa .box{padding:22px 30px}.qa .q{font-size:31px}.qa .a{font-size:27px;margin-top:6px}</style>
 <h2 style="margin-top:22px">많이 묻는 질문</h2>
 <div class="qa" style="gap:14px">
  <div class="box"><div class="q">집 한 채뿐인데도 빠지나요?</div><div class="a">재산세 과세표준 합계가 5억4천만원 이하면 소득 2천만원 기준만 봐요. 넘으면 소득 기준이 1천만원으로 내려가요.</div></div>
  <div class="box"><div class="q">아버지 연금이 연 1,990만원이에요</div><div class="a">지금은 남아요. 다만 연금은 매년 물가만큼 올라서 내년에 2천만원을 넘을 수 있어요.</div></div>
  <div class="box"><div class="q">연금저축으로 매달 받는 돈도 더해요?</div><div class="a">연금계좌로 받는 사적연금에는 건보료가 붙지 않아요. 국민연금·공무원연금 같은 공적연금이 기준이에요.</div></div>
  <div class="box"><div class="q">어머니 유족연금은요?</div><div class="a">유족연금과 장애연금은 비과세라서 소득에서 빼고 봐요.</div></div>
  <div class="box"><div class="q">동생이 20대인데 제 밑에 둘 수 있나요?</div><div class="a">형제자매는 30세 미만·65세 이상(장애인 등은 예외)이고 미혼이어야 하며, 재산 1억8천만원 이하여야 해요.</div></div>
 </div>
 <div class="src">출처: 시행규칙 별표 1의2, 세무가이드(2026.12), 미래에셋투자와연금센터(2025.1.16), 매일신문(2026.10.11).</div>""")

# 9 마무리 체크
S.append(f"""
 {bino('base', 180, 'position:absolute;right:50px;top:120px;transform:rotate(6deg)')}
 <h2 style="margin-top:36px;margin-right:220px">명절 전에<br><span class="y">부모님께 여쭤볼 다섯 가지</span></h2>
 <div class="note" style="margin-top:34px;padding:34px 40px 38px;margin-right:60px">
  <div style="font-size:32px;margin-bottom:10px">두 분 것을 합쳐서</div>
  <div class="ck" style="font-size:44px"><span>공적연금 1년에 받는 합계</span><span>배우자 연금도 같이 보기</span><span>사업자등록·임대소득 있는지</span><span>재산세 고지서의 과세표준</span><span>연금 미루기·당기기 계획</span></div>
 </div>
 <p style="font-size:30px;margin-top:34px;color:#BDBDBD">부모님을 내 건강보험에 올려 둔 형제에게 보내 주세요</p>
 <p style="font-size:30px;margin-top:14px;color:#BDBDBD">주제별 보험·돈 노트 더 보기 <b class="y" style="font-size:38px;font-weight:900">insusecretnote.com</b></p>
 <div class="src">일반 정보예요. 실제 자격은 건강보험공단이 자료를 보고 정해요.</div>""")

SLIDES = S

MOTION = {
    "5": {"dur": 5, "still_t": 4.8, "js": """
window.setT=function(t){
 document.querySelectorAll('#bars .bl').forEach((r,k)=>{
  const a=c((t-0.3-k*0.45)/1.1);const f=r.querySelector('.fl');const v=r.querySelector('.vl');
  f.style.width=(+f.dataset.w*eo(a))+'%';
  const n=Math.round(+v.dataset.n*eo(a));const man=Math.floor(n/10000),won=n%10000;
  v.textContent=man+'만 '+won.toLocaleString('ko-KR')+'원';
  r.style.opacity=0.15+0.85*c(a*2.5);
 });
};"""},
}

CAPTION = """엄마는 소득이 없는데
아빠 연금 때문에
두 분 다 건보료가 나와요

부부는 한 사람만
기준을 넘어도 함께 빠져요
연금만 받으면 선은
월 약 167만원이에요

국민연금 미뤘다가
선을 넘는 집도 있어요
5년 미루면 지금 연금
122만원이 분기점이에요

부모님을 건강보험에
올려 둔 형제에게
보내 주세요

#피부양자 #건강보험료
#국민연금 #부모님건보료
#보험비밀노트"""
