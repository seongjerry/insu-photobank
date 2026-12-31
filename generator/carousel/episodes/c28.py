# 캐러셀 c28 · 청구 서류 노트 ① "그 진단서, 안 떼도 되는 경우가 많아요" 실손 청구 금액별 서류와 발급비
# 배정: week-2026-12-28 plan 캐러셀 2번(자동 선택, carousel_days 2027-01-01). 릴스 ep65(12/31 '진단서부터 떼지 마세요')를 캐러셀로 깊게 확장
#   precheck(금감원·복지부 안내에서 구간과 금액 확인) 통과: 금액 구간은 정책브리핑 2014.11.27 + 금감원 길라잡이 보도자료 2015.1.16, 발급비 상한은 복지부 고시 보도 2곳
# 커뮤니티 키워드: "귀찮다고 미루다 소멸?"(다음·블로그 실손 청구 글 제목 반복), "실비 청구 진단서 떼야 하나요"(지식iN·클리앙 질문형),
#   "소액이라 포기?"(블로그 제목). 사람들 질문은 "만원짜리 진료에 2만원 진단서를 떼야 하나"
# 구조 실험: 직전 3편(c25 계산 세 줄·금액표·영수증, c26 통지서·세 관문·두 칸·막대, c27 화살표 표·타임라인·누적 막대·안내장)과 다르게
#   '영수증 금액 계단(움직이는 장) → 처방전 한 장에서 볼 칸 → 서류 가격표 → 실손24 세 장 전송 흐름 → 새해 영수증 정리 순서 → Q&A → 창구 대사 → 체크'
#   새해 첫날이라 '작년 병원비 영수증 정리'로 시점을 잡음
#   문장 기법(총괄 지침 5장): 3번 역설(표지 보조문·4장), 6번 물리 단위(2장 '영수증 한 장, 처방전 한 장'), 1번 낯선 문맥(6장 '새해 첫 정리는 지갑 속 영수증')
# 공식·교차 출처:
#  - 정책브리핑 2014.11.27 '10만원 이하 실손보험료 서류 간소화': 금감원·생보협회·손보협회 11.13 합의, 2015년 1월 시행.
#      3만원 초과~10만원 이하 통원 = 청구서 + 병원 영수증 + 질병분류기호 처방전(진단서 불필요), 3만원 이하 = 청구서 + 영수증.
#      통원 청구의 약 70%가 진단서 없이 가능할 것으로 예상(국민대통합위). 산부인과·항문외과·비뇨기과·피부과, 짧은 기간 청구가 많은 경우 추가 서류 요구 가능
#  - 금융감독원·생명보험협회·손해보험협회 보도자료 2015.1.16 '실손의료보험 길라잡이'(경향신문 2015.1.18 보도): 3만~10만원 통원 진단서 없이 영수증 + 질병분류코드 처방전,
#      3만원 이하 영수증만. 진단서 발급비용은 진료와 무관한 비용으로 보상하지 않음
#  - 제증명수수료 상한(복지부 고시 2017.9.21 시행): 정책브리핑(일반진단서 2만원·후유장애진단서 10만원), 메디칼타임즈 2017.9.19(진료확인서 3천원·진료영상 CD 1만원 등 항목표),
#      메디게이트뉴스 2020.10.13(진료확인서 상한 3천원인데 '보험회사 제출용' 20만원 받은 곳, 일반진단서 상한 2만원)
#  - 실손24: 정책브리핑 금융위 2024.10.25(전자 전송 서류 = 계산서·영수증, 진료비 세부산정내역서, 처방전 / 입원 진단서 등 추가 서류는 사진 전송 / 자녀 등 대리청구 / 1811-3000),
#      정책브리핑 2025.8.8(2025.10.25부터 의원·약국 확대), 정책브리핑 2026.10.28(9.28 기준 10만5,643곳 중 5만340곳 연계 47.7%, 연말 80~90% 목표,
#      '실손24 표시가 있는 곳은 서류 없이', 네이버 지도·네이버페이·토스에서 청구, 청구 완료가 지급 확정은 아님), 정책브리핑 2026.10.2(연계율 47%)
#  - 청구 기한 3년: 상법 제662조, c15에서 확인한 금감원 안내
# 넣지 않은 것: 입원 50만원 구간(협회 표준안을 인용한 블로그 한 곳뿐), 입퇴원·통원확인서 3천원(한 곳뿐), 상해진단서 상한(한 곳뿐),
#   '환자 보관용 처방전' 의무(2014년 추진안으로만 확인), 연계율 최신치(10월 이후 공식 발표 못 찾음)
from kit import bino
from covers import cover, layout_for

SERIES = "보험회사 몰래 적어둔 노트"
LABEL = "청구 서류 노트 ①"
TOPIC = "실손 청구 금액별 서류와 발급비: 통원 3만원 이하 청구서+영수증·10만원 이하 질병분류기호 처방전 추가(진단서 불필요, 2015년부터)·10만원 초과는 보험사가 추가 서류 요구·4개 진료과 예외·처방전에서 볼 칸·발급비 상한(일반진단서 2만원·진료확인서 3천원·후유장애진단서 10만원·영상 CD 1만원)·진단서값은 보상 안 됨·실손24 전송 세 가지(영수증·세부산정내역서·처방전)·연계율 47.7%(2026.9.28)·새해 영수증 정리 순서·창구 대사"
SOURCES = ["https://www.korea.kr/news/policyNewsView.do?newsId=148787559 (정책브리핑 2014.11.27 10만원 이하 실손 서류 간소화, 금감원·생보·손보협회 합의)",
           "https://nhfire.co.kr/file/announce/Gillajabi_10type.pdf (금융감독원·생명보험협회·손해보험협회 보도자료 2015.1.16 실손의료보험 길라잡이)",
           "https://www.khan.co.kr/article/201501182032285 (경향신문 2015.1.18 3만~10만원 진단서 없이 청구)",
           "https://www.korea.kr/news/policyNewsView.do?newsId=148842758 (정책브리핑 2017.9 제증명수수료 상한 일반진단서 2만원)",
           "https://www.medicaltimes.com/Main/News/NewsView.html?ID=1113944 (메디칼타임즈 2017.9.19 제증명수수료 항목별 상한)",
           "https://medigatenews.com/news/1549399955 (메디게이트뉴스 2020.10.13 진료확인서 상한 3천원 위반 사례)",
           "https://www.korea.kr/news/policyNewsView.do?newsId=148935501 (정책브리핑 금융위 2024.10.25 실손24 전송 서류·대리청구)",
           "https://www.korea.kr/news/policyNewsView.do?newsId=148953772 (정책브리핑 금융위 2025.8.8 의원·약국 확대)",
           "https://www.korea.kr/news/reporterView.do?newsId=148974239 (정책브리핑 2026.10.28 연계율 47.7%·네이버·토스 청구)",
           "https://www.korea.kr/news/policyNewsView.do?newsId=148972935 (정책브리핑 2026.10.2 연계율 47%)",
           "https://v.daum.net/v/KWIGM5UZv8 (\"귀찮다고 미루다 소멸?\" 주제 발굴용)"]

STY = """<style>
.stair{position:relative;height:560px;margin-top:30px}
.stp{position:absolute;bottom:0;width:300px;border-radius:22px 22px 0 0;padding:22px 22px 0;background:#1C1C1C;border:2px solid #2E2E2E;border-bottom:none;transform-origin:bottom}
.stp .amt{font-family:Kkakdugi,Paperlogy;font-size:44px;font-weight:700;line-height:1.05}
.stp .amt small{font-family:Paperlogy;font-size:24px;color:#9E9E9E;font-weight:700;margin-left:4px}
.stp ul{list-style:none;margin-top:14px}
.stp li{font-size:26px;line-height:1.35;color:#E0E0E0;font-weight:700;padding:8px 0;border-top:2px solid #2E2E2E}
.stp li.add{color:#FFE45C}
.stp li.ask{color:#FF9C9C}
.stp .no{display:inline-block;margin-top:12px;font-size:22px;font-weight:900;color:#121212;background:#9BE3A8;border-radius:8px;padding:3px 10px}
.rx{margin-top:30px;background:#F4F1E8;color:#222;border-radius:6px;padding:28px 34px 24px;box-shadow:0 16px 36px rgba(0,0,0,.65);transform:rotate(-1deg);position:relative}
.rx .ttl{font-size:38px;font-weight:900;text-align:center;letter-spacing:.3em;border-bottom:3px double #555;padding-bottom:10px}
.rx .ex{position:absolute;right:24px;top:-18px;background:#FF6B6B;color:#fff;font-size:22px;font-weight:900;border-radius:8px;padding:4px 12px;transform:rotate(4deg)}
.rx table{margin-top:10px;font-size:27px}
.rx td,.rx th{border-bottom:2px solid #D3CEC0;color:#333;padding:12px 10px}
.rx th{width:220px;color:#666;font-size:25px;font-weight:700}
.rx .hl{background:linear-gradient(transparent 36%,#FFE45C 36%,#FFE45C 90%,transparent 90%);font-weight:900;color:#111}
.rx .code{font-family:Kkakdugi,Paperlogy;font-size:34px;letter-spacing:.06em}
.tags{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:30px}
.tg{position:relative;background:#1C1C1C;border:2px solid #2E2E2E;border-radius:20px 20px 20px 60px;padding:20px 24px 18px 30px}
.tg:before{content:"";position:absolute;left:18px;top:18px;width:16px;height:16px;border-radius:50%;background:#121212;border:2px solid #3A3A3A}
.tg .k{font-size:26px;color:#BDBDBD;font-weight:700;padding-left:26px;line-height:1.3}
.tg .v{font-family:Kkakdugi,Paperlogy;font-size:58px;font-weight:700;line-height:1.1;margin-top:6px;text-align:right}
.tg .d{font-size:22px;color:#8C8C8C;text-align:right;font-weight:700}
.flow{display:flex;align-items:stretch;gap:0;margin-top:30px}
.flow .nd{flex:1;background:#1C1C1C;border:2px solid #2E2E2E;border-radius:22px;padding:22px 18px;text-align:center}
.flow .nd h3{font-size:31px;font-weight:900;color:#fff;line-height:1.25}
.flow .nd p{font-size:23px;color:#BDBDBD;line-height:1.4;margin-top:8px}
.flow .ar{flex:none;width:56px;display:flex;align-items:center;justify-content:center;font-size:44px;color:#7FB2FF;font-weight:900}
.papers{display:flex;flex-direction:column;gap:8px;margin-top:12px}
.papers span{display:block;background:#F4F1E8;color:#222;font-size:22px;font-weight:800;border-radius:6px;padding:6px 8px}
.gauge{margin-top:28px}
.gauge .bar{position:relative;height:64px;border-radius:16px;background:#262626;overflow:hidden}
.gauge .fill{position:absolute;left:0;top:0;bottom:0;width:47.7%;background:#7FB2FF;border-radius:16px}
.gauge .goal{position:absolute;top:-8px;bottom:-8px;left:80%;width:20%;border-left:4px dashed #FFE45C;border-right:4px dashed #FFE45C;background:rgba(255,228,92,.12)}
.gauge .lb{display:flex;justify-content:space-between;font-size:24px;color:#9E9E9E;font-weight:700;margin-top:10px}
.gauge .big{font-family:Kkakdugi,Paperlogy;font-size:56px;font-weight:700;color:#7FB2FF;position:absolute;left:24px;top:2px;color:#121212}
.r6 h3{font-size:34px}.r6 p{font-size:27px;line-height:1.4;margin-top:2px}
.say{display:flex;flex-direction:column;gap:26px;margin-top:44px}
.say .b{position:relative;align-self:flex-start;max-width:86%;background:#FFE45C;color:#1a1a1a;border-radius:30px 30px 30px 8px;padding:30px 34px;font-size:36px;font-weight:800;line-height:1.4}
.say .b.me{align-self:flex-end;background:#F4F1E8;border-radius:30px 30px 8px 30px}
.say .b small{display:block;font-size:22px;color:#6b6b6b;font-weight:700;margin-bottom:6px}
.say .why{font-size:27px;color:#9E9E9E;font-weight:700;margin-top:-10px;line-height:1.4}
.say .why.r{text-align:right}
</style>"""

S = []
# 1 표지 (B2 큰 숫자 + 비노 옆, 숫자형)
S.append(cover(layout_for(28),
               "그 진단서<br><span class=\"r\">안 떼도</span><br>되는 경우가<br>많아요",
               big="2만원", big_label="실손 청구한다고 떼는 진단서 한 장",
               pose="angry", accent="r",
               source="통원 10만원 이하는 영수증과 처방전으로 청구해요. 받을 돈보다 서류값이 클 때도 있어요"))

# 2 영수증 금액 계단 (움직이는 장)
S.append(STY + """
 <h2 style="margin-top:22px">서류는 병명이 아니라<br><span class="y">영수증 금액</span>이 정해요</h2>
 <p class="lead" style="font-size:31px;margin-top:14px">병원 한 번 다녀온 통원 진료비 기준이에요. 2015년부터 금감원과 보험협회가 맞춘 규칙이에요</p>
 <div class="stair" id="st">
  <div class="stp" style="left:0;height:300px"><div class="amt" style="color:#9BE3A8">3만원<small>이하</small></div>
   <ul><li>보험금 청구서</li><li>병원 영수증</li></ul><span class="no">진단서 X</span></div>
  <div class="stp" style="left:318px;height:420px"><div class="amt" style="color:#FFE45C">10만원<small>이하</small></div>
   <ul><li>보험금 청구서</li><li>병원 영수증</li><li class="add">+ 처방전 한 장<br><span style="font-size:22px;color:#BDBDBD">병명 코드가 적힌 것</span></li></ul><span class="no">진단서 X</span></div>
  <div class="stp" style="left:636px;height:540px"><div class="amt" style="color:#FF9C9C">10만원<small>넘으면</small></div>
   <ul><li>청구서·영수증</li><li class="ask">+ 보험사가 정한 추가 서류</li><li style="font-size:23px;color:#BDBDBD;font-weight:600">진단서, 진료확인서, 통원확인서 중 무엇을 낼지 먼저 물어보세요</li></ul></div>
 </div>
 <div class="box" style="margin-top:22px;font-size:26px;line-height:1.5;color:#D6D6D6;padding:20px 28px">산부인과·항문외과·비뇨기과·피부과, 짧은 기간에 청구가 많은 경우는 10만원 이하여도 <b style="color:#fff">추가 서류를 요구할 수 있어요</b></div>
 <div class="src">출처: 정책브리핑(2014.11.27, 금융감독원·생명보험협회·손해보험협회 합의), 금융감독원 실손의료보험 길라잡이(2015.1.16), 경향신문(2015.1.18). 보험사·상품에 따라 다를 수 있어요.</div>""")

# 3 처방전 한 장에서 볼 칸
S.append(STY + """
 <h2 style="margin-top:22px">10만원 이하 청구의 열쇠<br><span class="y">처방전의 이 한 칸</span></h2>
 <div class="rx">
  <span class="ex">예시</span>
  <div class="ttl">처 방 전</div>
  <table>
   <tr><th>교부 번호</th><td>2027년 1월 ○일 제 ○○호</td></tr>
   <tr><th>환자 성명</th><td>○○○</td></tr>
   <tr><th>질병분류기호</th><td><span class="hl code">J○○.○</span> <span style="font-size:23px;color:#666">← 이 칸</span></td></tr>
   <tr><th>의료기관</th><td>○○의원</td></tr>
   <tr><th>처방 의약품</th><td>○○정 외 2종</td></tr>
  </table>
 </div>
 <div class="rows" style="gap:16px;margin-top:34px">
  <div class="row"><div class="num">1</div><div><h3>알파벳과 숫자로 된 병명 코드예요</h3><p>이 칸이 비어 있으면 10만원 이하라도 병명을 따로 증명하라는 요청을 받을 수 있어요</p></div></div>
  <div class="row"><div class="num">2</div><div><h3>약국에 내기 전에 사진 한 장</h3><p>처방전은 약국에 내고 나면 손에 안 남아요. 진료실을 나올 때 찍어 두세요</p></div></div>
  <div class="row"><div class="num">3</div><div><h3>약을 안 받는 진료라면</h3><p>처방전이 없을 땐 어떤 서류로 병명을 낼지 보험사에 먼저 물어보세요</p></div></div>
 </div>
 <div class="src">출처: 정책브리핑(2014.11.27), 금융감독원 실손의료보험 길라잡이(2015.1.16). 예시 처방전은 실제 서식을 단순하게 그린 거예요.</div>""")

# 4 서류 가격표
S.append(STY + """
 <h2 style="margin-top:22px">같은 병명을 적어도<br><span class="r">일곱 배</span> 차이 나는 서류값</h2>
 <p class="lead" style="font-size:31px;margin-top:14px">복지부가 정한 <b>발급 수수료 상한</b>이에요. 병원은 이보다 비싸게 받을 수 없어요</p>
 <div class="tags">
  <div class="tg"><div class="k">일반진단서</div><div class="v r">20,000</div><div class="d">원 이하</div></div>
  <div class="tg" style="border-color:#FFE45C"><div class="k">진료확인서</div><div class="v y">3,000</div><div class="d">원 이하</div></div>
  <div class="tg"><div class="k">후유장애진단서</div><div class="v" style="color:#E0E0E0">100,000</div><div class="d">원 이하</div></div>
  <div class="tg"><div class="k">진료영상 CD</div><div class="v" style="color:#E0E0E0">10,000</div><div class="d">원 이하</div></div>
 </div>
 <div class="rows" style="gap:16px;margin-top:32px">
  <div class="row"><div class="num" style="background:#FF6B6B;color:#fff">!</div><div><h3>진단서값은 실손에서 안 돌려줘요</h3><p>금감원 안내상 진료와 무관한 비용이라 보상하지 않아요. 만원대 진료에 2만원 진단서면 손해부터 보고 시작하는 셈이에요</p></div></div>
  <div class="row"><div class="num" style="background:#FF6B6B;color:#fff">!</div><div><h3>보험사 제출용이라고 더 받으면</h3><p>상한 3천원인 진료확인서를 '보험회사 제출용'이라며 20만원 받은 병원이 조사에서 나온 적 있어요</p></div></div>
 </div>
 <div class="src">출처: 보건복지부 제증명수수료 고시(2017.9.21 시행, 정책브리핑·메디칼타임즈 2017.9.19), 메디게이트뉴스(2020.10.13), 금융감독원 실손의료보험 길라잡이(2015.1.16). 일곱 배는 2만원 ÷ 3천원.</div>""")

# 5 실손24, 서류를 아예 안 떼는 길
S.append(STY + """
 <h2 style="margin-top:22px">서류를 <span class="b">아예 안 떼는</span> 길<br>병원이 직접 보내요</h2>
 <div class="flow">
  <div class="nd"><h3>병원·약국</h3><p>실손24 연결된 곳</p></div>
  <div class="ar">→</div>
  <div class="nd" style="border-color:#7FB2FF"><h3>세 장을 전송</h3><div class="papers"><span>계산서·영수증</span><span>세부산정내역서</span><span>처방전</span></div></div>
  <div class="ar">→</div>
  <div class="nd"><h3>보험사</h3><p>심사와 지급은 보험사에서</p></div>
 </div>
 <div class="box" style="margin-top:22px;font-size:26px;line-height:1.5;color:#D6D6D6;padding:20px 28px">진단서는 이 세 장에 없어요. 보험사가 더 달라고 하면 <b style="color:#fff">사진을 찍어 앱으로</b> 같이 보내요</div>
 <p style="font-size:27px;color:#9E9E9E;font-weight:700;margin-top:30px">연결된 병원·약국, 2026년 9월 28일 기준</p>
 <div class="gauge">
  <div class="bar"><div class="fill" id="gf"></div><div class="goal"></div><span class="big" id="gn">47.7%</span></div>
  <div class="lb"><span>10만 5,643곳 중 5만 340곳</span><span style="color:#FFE45C">연말 목표 80~90%</span></div>
 </div>
 <div class="rows" style="gap:14px;margin-top:28px">
  <div class="row"><div class="num" style="background:#7FB2FF">1</div><div><h3 style="font-size:32px">네이버 지도에서 실손24 표시 확인</h3><p>표시가 있는 곳은 서류 없이 청구돼요. 예전에 없던 병원도 새로 연결됐을 수 있어요</p></div></div>
  <div class="row"><div class="num" style="background:#7FB2FF">2</div><div><h3 style="font-size:32px">실손24 앱, 네이버페이, 토스에서 청구</h3><p>문의 1811-3000. 청구 완료가 지급 확정은 아니에요</p></div></div>
 </div>
 <div class="src">출처: 정책브리핑(금융위원회 2024.10.25·2025.8.8), 정책브리핑(2026.10.28·2026.10.2). 연결된 병원은 계속 늘고 있어요.</div>""")

# 6 새해 영수증 정리 순서
S.append(STY + """
 <h2 style="margin-top:22px">새해 첫 정리는<br><span class="y">지갑 속 병원 영수증</span></h2>
 <p class="lead" style="font-size:30px;margin-top:10px">작년에 다녀온 병원, 청구 안 한 게 있다면 이 순서로요</p>
 <div class="rows r6" style="gap:12px;margin-top:20px">
  <div class="row"><div class="num">1</div><div><h3>작년 병원비를 한곳에</h3><p>종이 영수증, 카드 내역, 약국 영수증까지. 토스처럼 날짜별 병원비 내역이 보이는 앱이면 더 빨라요</p></div></div>
  <div class="row"><div class="num">2</div><div><h3>3만원, 10만원으로 나누기</h3><p>병원 한 번 다녀온 영수증 금액 기준. 대부분 앞의 두 칸에 들어가요</p></div></div>
  <div class="row"><div class="num">3</div><div><h3>실손24 표시 병원은 앱으로</h3><p>병원과 진료일만 고르면 서류는 병원이 보내요</p></div></div>
  <div class="row"><div class="num">4</div><div><h3>나머지는 영수증·처방전 사진</h3><p>보험사 앱에 사진으로 올려요. 처방전이 없으면 무엇으로 대신할지 먼저 물어보기</p></div></div>
  <div class="row"><div class="num">5</div><div><h3>10만원 넘는 건 전화 한 통 먼저</h3><p>필요한 서류 이름을 듣고 그것만 떼요. 2만원 대신 3천원으로 끝날 수도 있어요</p></div></div>
 </div>
 <div class="note" style="margin-top:20px;font-size:27px;line-height:1.4;font-weight:700;padding:18px 30px">청구 기한은 진료받은 날부터 3년이에요. 2024년 1월 진료분은 이번 달에 차례로 기한이 끝나요</div>
 <div class="src">출처: 정책브리핑(2026.10.28, 토스 날짜별 병원비 내역 청구), 상법 제662조(보험금 청구권 3년). 서류 기준은 2장 출처와 같아요.</div>""")

# 7 헷갈리는 질문
S.append(STY + """
 <h2 style="margin-top:22px">자주 묻는 것 <span class="y">다섯 가지</span></h2>
 <div class="qa" style="gap:12px;margin-top:24px">
  <div class="box"><div class="q">진단서 떼는 데 쓴 2만원도 청구되나요?</div><div class="a">아니요. 실손은 진단서 발급비를 보상하지 않아요. 그래서 필요한 서류인지 먼저 묻는 게 돈을 아끼는 길이에요</div></div>
  <div class="box"><div class="q">10만원 넘으면 꼭 진단서를 내야 하나요?</div><div class="a">보험사가 정해요. 진료확인서나 통원확인서로 되는 경우도 있으니 서류 이름을 확인하고 떼세요</div></div>
  <div class="box"><div class="q">부모님 청구를 제가 대신 해도 되나요?</div><div class="a">실손24는 자녀 등의 대리청구를 안내하고 있어요. 미성년 자녀는 공공 마이데이터로 가족관계를 확인해요</div></div>
  <div class="box"><div class="q">10만원 이하인데 서류를 더 달래요</div><div class="a">산부인과·항문외과·비뇨기과·피부과, 짧은 기간 여러 번 청구한 경우는 추가 요구가 가능한 예외예요</div></div>
  <div class="box"><div class="q">앱에서 청구 완료가 떴으면 끝인가요?</div><div class="a">접수가 끝난 거예요. 심사와 지급 결과는 가입한 보험사에서 확인해요</div></div>
 </div>
 <div class="src">출처: 금융감독원 실손의료보험 길라잡이(2015.1.16), 정책브리핑(2014.11.27·금융위원회 2024.10.25·2026.10.28). 보험사·상품에 따라 다를 수 있어요.</div>""")

# 8 병원 창구에서 이렇게 (말풍선)
S.append(STY + """
 <h2 style="margin-top:22px">수납 창구에서<br><span class="y">이 두 마디</span>면 돼요</h2>
 <div class="say">
  <div class="b me"><small>진료비 10만원 이하일 때</small>실비 청구할 건데요, 영수증이랑 병명 코드 들어간 처방전 주세요</div>
  <div class="why r">진단서 없이 청구하는 기본 세트예요</div>
  <div class="b me"><small>10만원이 넘을 때</small>보험사에서 진료확인서로 된대요. 진단서 말고 진료확인서로 부탁드려요</div>
  <div class="why r">보험사에 미리 물어서 된다고 했을 때만 써요</div>
  <div class="b"><small>이런 말을 들으면</small>보험사 제출용은 따로 금액이 있어요</div>
  <div class="why">진료확인서 상한은 3천원, 일반진단서는 2만원이에요. 용도가 달라도 상한은 같아요</div>
 </div>
 <div class="src">출처: 보건복지부 제증명수수료 고시(메디칼타임즈 2017.9.19, 메디게이트뉴스 2020.10.13), 정책브리핑(2014.11.27). 대사는 상황을 각색한 예시예요.</div>""")

# 9 마무리 체크 (비노 만세)
S.append(f"""
 {bino('cheer', 190, 'position:absolute;right:46px;top:116px;transform:rotate(6deg)')}
 <h2 style="margin-top:36px;margin-right:230px">2만원 내기 전에<br><span class="y">확인할 다섯 가지</span></h2>
 <div class="note" style="margin-top:34px;padding:34px 40px 38px;margin-right:60px">
  <div style="font-size:32px;margin-bottom:10px">실손 청구 전에</div>
  <div class="ck" style="font-size:44px"><span>영수증 금액 3만·10만원 확인</span><span>처방전 병명 코드 칸 사진</span><span>네이버 지도 실손24 표시</span><span>10만원 넘으면 서류 이름 묻기</span><span>2024년 1월 진료분 이번 달</span></div>
 </div>
 <p style="font-size:30px;margin-top:34px;color:#BDBDBD">병원 자주 다니시는 부모님께 보내 주세요</p>
 <p style="font-size:30px;margin-top:14px;color:#BDBDBD">주제별 보험·돈 노트 더 보기 <b class="y" style="font-size:38px;font-weight:900">insusecretnote.com</b></p>
 <div class="src">일반 정보예요. 실제로 필요한 서류는 가입한 보험사 안내를 따르세요.</div>""")

SLIDES = S

MOTION = {
    "2": {"dur": 5, "still_t": 4.8, "js": """
window.setT=function(t){
 document.querySelectorAll('#st .stp').forEach((s,k)=>{
  const a=c((t-0.3-k*0.7)/0.6);
  s.style.opacity=0.08+0.92*a;
  s.style.transform='scaleY('+(0.35+0.65*eb(a))+')';
  s.querySelectorAll('li,.no,.amt').forEach((e,j)=>{e.style.opacity=c((t-0.7-k*0.7-j*0.12)/0.35);});
 });
};"""},
}

CAPTION = """실비 청구한다고
진단서부터 떼셨나요

통원 진료비가
3만원 이하면
청구서와 영수증
10만원 이하면
병명 코드 처방전 추가

진단서값 2만원은
실손에서 안 돌려줘요

10만원이 넘으면
필요한 서류 이름을
보험사에 먼저 묻기

실손24 표시 병원은
서류를 병원이 보내요

새해 첫날, 작년 영수증
부모님 것까지 챙겨 보세요

#실손보험 #실비청구
#진단서 #실손24
#보험비밀노트"""
