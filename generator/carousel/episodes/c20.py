# 캐러셀 c20 · 돈 지키는 노트 ③ "1년 치 끊은 헬스장이 갑자기 문 닫으면" 선결제 폐업 피해와 결제 방법별 대응
# 배정: 이번 주(12/14) 주간 plan 이 아직 없어 직접 선정. 지난주 캐러셀 후보 3번(퇴사 뒤 건보료, 8점), 반려견 사고 배상(8점, 두 번째 출처 부족)과 비교해
#   총괄 지침 4장 '아직 안 써 본 영역'의 선불 결제 피해(9점)를 골랐다. 1월은 새해 운동 등록이 몰리는 달이라 등록 전에 볼 내용으로 잡았다.
# 커뮤니티 키워드: "1년 끊었는데 갑자기 폐업", "헬스장 먹튀", "PT 끊었는데 문 닫았어요"
#   (위키트리 2026.9.27 제목 말투, 세계일보 2026.9.24 '헬스장 먹튀', 블로그·지식iN '헬스장 폐업 환불' 글 다수, 2026.12.14 조사)
# 구조 실험: 직전 3편(c17 달력, c18 월급명세서 해부, c19 타임라인 계산)과 다르게 '결제 방법에 따라 갈리는 세 갈래' 전개.
#   2장 숫자 → 3장 왜 못 받나 → 4장 세 갈래 → 5장 할부 갈래 쓰는 순서 → 6장 표준약관 → 7장 등록 전 질문 → 8장 Q&A → 9장 체크리스트
# 공식·교차 출처:
#  - 한국소비자원 자료(박성훈 의원실 공개): 2021년~2026년 7월 폐업 관련 선불거래 피해구제 838건, 연도별 37·96·133·264·204·104(7월까지),
#      필라테스 325건(38.8%), 헬스장 291건(34.7%), 처리불능 304건(36.3%), 환급 150건(17.9%), 계약 이행 40건(4.8%)
#      → SBS Biz 2026.9.26, 위키트리 2026.9.27 두 곳 교차 확인. 처리불능 이유(연락 두절·환급 능력 부족)는 위키트리
#  - 체육시설법 개정안(박성훈 의원 대표발의, 국회 계류): 1개월 이상 선불 받는 체육시설업 보증보험 가입 의무화, 휴폐업 때 정산계획 제출
#      → SBS Biz 2026.9.26, 위키트리 2026.9.27
#  - 공정거래위원회 요가·필라테스 표준약관 2026.7.20: 휴폐업 14일 전 고지, 보증보험 가입 시 종류·보장 내용 사전 고지, 환급은 실제 결제금액 기준,
#      위약금 이용료의 10%, 기간형·횟수형 구분, 사용 권장(강제 아님). 2025년 실태조사 폐업 미환급 경험 필라테스 9.9%·요가 11.5%, 평균 25만원
#      → 세계일보 2026.7.20, SBS Biz 2026.7.20 두 곳 교차 확인
#  - 할부항변권: 20만원 이상, 할부 3개월 이상이면 신용카드사에 남은 할부금 지급 거절, 20만원 이하면 카드대금 이의 신청서 서면 제출
#      → 공정거래위원회 '헬스장이 폐업했다면?'(정책브리핑 2022.4.28), 이투데이 2022.5.30(금감원 민원 안내, 상행위 목적·완납 거래 제외)
# 넣지 않은 것: 피해 추산액 2910억원(신고율 10% 가정 추산이라 공식 손실액이 아님), 카드사 항변 수용률(출처 1곳), 업체·지역명
from kit import bino
from covers import cover, layout_for

SERIES = "보험회사 몰래 적어둔 노트"
LABEL = "돈 지키는 노트 ③"
TOPIC = "헬스장·필라테스 선결제 폐업 피해구제 838건 중 환급 17.9%·처리불능 36.3%·결제 방법별 세 갈래(카드 할부 20만원 3개월 항변권·일시불 이의신청·현금 직접 청구)·표준약관(14일 전 고지·보증보험 고지·실제 결제금액·위약금 10%)·보증보험 의무화 법안 계류·등록 전 질문"
SOURCES = ["https://biz.sbs.co.kr/amp/article/20000336777 (SBS Biz 2026.9.26, 한국소비자원 자료)",
           "https://wikitree.co.kr/articles/1162280 (위키트리 2026.9.27)",
           "https://www.segye.com/newsView/20260720510834 (세계일보 2026.7.20 공정위 표준약관)",
           "https://biz.sbs.co.kr/amp/article/20000323380 (SBS Biz 2026.7.20 공정위 표준약관)",
           "https://m.korea.kr/news/visualNewsView.do?newsId=148901161 (공정거래위원회 정책브리핑 2022.4.28 헬스장이 폐업했다면?)",
           "https://www.etoday.co.kr/news/view/2138902 (이투데이 2022.5.30 금감원 할부항변권 요건)",
           "https://v.daum.net/v/QUcwmxyOgh (세계일보 2026.9.24, 커뮤니티 말투·수법 참고)"]

STY = """<style>
.yr{display:flex;align-items:flex-end;gap:16px;height:330px;margin-top:24px;padding:0 6px;border-bottom:3px solid #3A3A3A}
.yr .c{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%}
.yr .v{font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:34px;color:#fff;margin-bottom:8px}
.yr .bar{width:100%;border-radius:10px 10px 0 0;background:#5A5A5A;transform-origin:bottom}
.yr .bar.hi{background:#FF6B6B}
.yrl{display:flex;gap:16px;padding:0 6px;margin-top:10px}
.yrl span{flex:1;text-align:center;font-size:24px;color:#9E9E9E;font-weight:700}
.res{display:flex;flex-direction:column;gap:20px;margin-top:34px}
.res .r1{display:flex;align-items:center;gap:18px}
.res .k{width:220px;flex:none;font-size:32px;font-weight:800;color:#fff}
.res .tr{flex:1;height:64px;background:#1E1E1E;border-radius:12px;overflow:hidden}
.res .fill{height:100%;border-radius:12px;display:flex;align-items:center;padding-left:16px;font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:32px;color:#121212;white-space:nowrap}
.res .n{width:120px;flex:none;text-align:right;font-size:26px;color:#BDBDBD;font-weight:700}
.way{display:flex;flex-direction:column;gap:16px;margin-top:26px}
.way .box{display:flex;gap:22px;padding:30px 30px;align-items:flex-start}
.way .lb{flex:none;width:200px}
.way .lb .t{font-size:34px;font-weight:900;line-height:1.2}
.way .lb .sb{font-size:23px;color:#9E9E9E;font-weight:700;margin-top:6px;line-height:1.35}
.way h3{font-size:35px;font-weight:800;color:#fff;line-height:1.3}
.way p{font-size:29px;color:#C8C8C8;line-height:1.45;margin-top:6px}
.rule{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:26px}
.rule .box{padding:32px 28px}
.rule .k{font-size:24px;color:#9E9E9E;font-weight:700}
.rule .v{font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:72px;color:#FFE45C;line-height:1.1;margin-top:4px}
.rule .d{font-size:28px;color:#D6D6D6;line-height:1.4;margin-top:6px}
.ask{display:flex;flex-direction:column;gap:18px;margin-top:30px}
.ask .box{padding:28px 30px}
.ask .q{font-size:35px;font-weight:800;color:#fff;line-height:1.35}
.ask .q:before{content:"“";color:#FFE45C;margin-right:4px}
.ask .q:after{content:"”";color:#FFE45C;margin-left:2px}
.ask .w{font-size:29px;color:#BDBDBD;line-height:1.45;margin-top:6px}
</style>"""

S = []
# 1 표지 (B2 큰 숫자 + 비노 옆, 숫자형)
S.append(cover(layout_for(20),
               "1년 치 끊은<br>헬스장이<br><span class=\"r\">문을 닫으면</span>",
               big="17.9%", big_label="폐업 피해 신청 중 실제로 돌려받은 비율",
               pose="wow", accent="r",
               source="헬스장·필라테스 등 선결제 폐업 피해구제 838건 중 150건 (한국소비자원 자료, 2021~2026.7)"))

# 2 숫자로 보는 현실 (움직이는 장)
yrs = [("2021", 37), ("2022", 96), ("2023", 133), ("2024", 264), ("2025", 204), ("2026", 104)]
bars = "".join(f'<div class="c"><div class="v">{v}</div><div class="bar{" hi" if y == "2024" else ""}" style="height:{v / 264 * 260:.0f}px"></div></div>' for y, v in yrs)
labs = "".join(f'<span>{y}{"<br>7월까지" if y == "2026" else ""}</span>' for y, _ in yrs)
S.append(STY + f"""
 <h2 style="margin-top:22px">문 닫은 곳에 미리 낸 돈,<br><span class="r">신청해도 10건 중 2건</span>도 안 돌아왔어요</h2>
 <p style="font-size:27px;color:#BDBDBD;margin-top:14px">폐업 때문에 소비자원에 피해구제를 신청한 선결제 사건 (건)</p>
 <div class="yr" id="yr">{bars}</div>
 <div class="yrl">{labs}</div>
 <p style="font-size:27px;color:#BDBDBD;margin-top:20px">5년 반 동안 838건 · 필라테스 325건, 헬스장 291건으로 둘이 70%가 넘어요</p>
 <div class="res" id="res">
  <div class="r1"><span class="k">처리불능</span><div class="tr"><div class="fill" style="width:36.3%;background:#FF6B6B">36.3%</div></div><span class="n">304건</span></div>
  <div class="r1"><span class="k">돈 돌려받음</span><div class="tr"><div class="fill" style="width:17.9%;background:#FFE45C">17.9%</div></div><span class="n">150건</span></div>
  <div class="r1"><span class="k">수업 이어 받음</span><div class="tr"><div class="fill" style="width:8%;background:#7FB2FF;padding-left:10px;font-size:26px">4.8%</div></div><span class="n">40건</span></div>
 </div>
 <div class="src">출처: 한국소비자원 자료(국회 박성훈 의원실 공개), SBS Biz(2026.9.26), 위키트리(2026.9.27). 838건 중 위 세 가지 결과만 옮겼어요.</div>""")

# 3 왜 못 돌려받나 (비노 생각)
S.append(STY + f"""
 {bino('think', 170, 'position:absolute;right:56px;top:128px;transform:rotate(5deg)')}
 <h2 style="margin-top:22px;margin-right:180px">신청까지 했는데<br><span class="y">왜 못 받았을까</span></h2>
 <div class="rows" style="margin-top:36px;gap:28px">
  <div class="row"><span class="num">1</span><div><h3>사장님과 연락이 끊겨요</h3><p>처리불능으로 끝난 사건은 사업자 연락 두절, 돌려줄 돈이 없는 경우가 주된 이유였어요</p></div></div>
  <div class="row"><span class="num">2</span><div><h3>큰 할인으로 몇 달 치를 한 번에 받아요</h3><p>장기 회원권·PT를 싸게 팔아 선결제를 모은 뒤 문을 닫는 수법이 보도됐어요</p></div></div>
  <div class="row"><span class="num">3</span><div><h3>헬스장 보증보험은 아직 의무가 아니에요</h3><p>미리 받는 곳에 보증보험을 의무로 하자는 법안이 나왔지만 국회에 머물러 있어요</p></div></div>
 </div>
 <div class="stat" style="margin-top:44px">
  <div class="box"><div class="k">요가·필라테스 피해 상담</div><div class="v" style="font-size:60px">818→1,919건</div><div class="d">2021년 → 2023년</div></div>
  <div class="box" style="border-color:#FF6B6B"><div class="k">폐업으로 못 돌려받은 돈</div><div class="v r" style="font-size:60px">평균 25만원</div><div class="d">필라테스 이용자 9.9% 경험</div></div>
 </div>

 <div class="src">출처: 위키트리(2026.9.27), 세계일보(2026.9.24), SBS Biz(2026.9.26·7.20, 2025년 소비자원 실태조사). 법안은 2026년 12월 기준 계류 중이에요.</div>""")

# 4 결제 방법별 세 갈래
S.append(STY + """
 <p style="font-size:26px;color:#9E9E9E;font-weight:800;margin-top:22px">같은 폐업, 결제 방법에 따라 다른 길</p>
 <h2 style="margin-top:8px">카드 할부·일시불·현금<br><span class="y">뭘로 냈는지</span>부터 보세요</h2>
 <div class="way">
  <div class="box" style="border-color:#FFE45C"><div class="lb"><div class="t y">카드 할부</div><div class="sb">20만원 이상<br>할부 3개월 이상</div></div>
   <div><h3>남은 할부금, 카드사에 안 낼 수 있어요</h3><p>할부항변권이에요. 문을 닫아 서비스를 못 받게 되면 카드사에 남은 할부금 지급을 거절할 수 있어요</p></div></div>
  <div class="box" style="border-color:#7FB2FF"><div class="lb"><div class="t b">카드 일시불</div><div class="sb">또는 20만원 미만</div></div>
   <div><h3>카드사에 이의 신청서를 서면으로</h3><p>항변권처럼 지급을 거절할 권리는 없어요. 공정위는 이의 신청서를 내 두고 가게 쪽에서 돌려받는 데 힘쓰라고 안내해요</p></div></div>
  <div class="box"><div class="lb"><div class="t" style="color:#BDBDBD">현금·이체</div><div class="sb">계좌로 보낸 돈</div></div>
   <div><h3>사업자에게 직접 청구해야 해요</h3><p>중간에 막아 줄 카드사가 없어요. 소비자원 피해구제나 소송으로 사업자를 상대해야 해요</p></div></div>
 </div>
 <div class="src">출처: 공정거래위원회 '헬스장이 폐업했다면?'(정책브리핑 2022.4.28), 이투데이(2022.5.30, 금감원 안내). 할부거래법 기준이에요.</div>""")

# 5 할부항변권 쓰는 순서
S.append(STY + """
 <h2 style="margin-top:22px">할부로 냈다면<br><span class="y">다음 결제일 전에</span> 이렇게</h2>
 <div class="rows" style="margin-top:32px;gap:22px">
  <div class="row"><span class="num">1</span><div><h3>폐업 증거부터 남기기</h3><p>폐업 문자, 문 앞 안내문, 단톡방 공지를 캡처하고 사진으로 찍어 두세요</p></div></div>
  <div class="row"><span class="num">2</span><div><h3>계약 내용 모으기</h3><p>계약서, 카드 매출전표, 남은 기간이나 횟수를 확인할 수 있는 화면</p></div></div>
  <div class="row"><span class="num">3</span><div><h3>카드사에 항변 신청</h3><p>카드사 앱·홈페이지·고객센터의 철회·항변 신청 창구로 접수해요. 결과가 나올 때까지 진행 상황을 확인하세요</p></div></div>
  <div class="row"><span class="num">4</span><div><h3>이미 낸 할부금은 따로</h3><p>항변권은 남은 할부금만 멈춰요. 이미 빠져나간 돈은 사업자에게 청구해야 해요</p></div></div>
  <div class="row"><span class="num">5</span><div><h3>소비자원 피해구제 신청</h3><p>1372 소비자상담센터에서 상담·접수할 수 있어요</p></div></div>
 </div>
 <div class="note" style="margin-top:30px;font-size:30px;padding:20px 30px;margin-right:70px">신청한 뒤에도 결제일에 돈이 빠져나가면<br>카드사에 바로 다시 물어보세요</div>
 <div class="src">출처: 공정거래위원회(정책브리핑 2022.4.28), 이투데이(2022.5.30). 할부금을 다 낸 거래, 사업 목적 거래는 항변권 대상이 아니에요. 신청 방법은 카드사마다 달라요.</div>""")

# 6 표준약관에 생긴 것
S.append(STY + """
 <p style="font-size:26px;color:#9E9E9E;font-weight:800;margin-top:22px">2026년 7월 공정위 요가·필라테스 표준약관</p>
 <h2 style="margin-top:8px">계약서에 이 네 줄이<br><span class="y">있는지</span> 보세요</h2>
 <div class="rule">
  <div class="box"><div class="k">문 닫기 전 미리 알림</div><div class="v">14일 전</div><div class="d">휴업·폐업 예정일 14일 전까지 회원에게 알려야 해요</div></div>
  <div class="box"><div class="k">중도 해지 위약금</div><div class="v">10%</div><div class="d">이용료의 10%로 정했어요</div></div>
  <div class="box"><div class="k">환불 계산 기준</div><div class="v" style="font-size:46px;line-height:1.35">실제 낸 돈</div><div class="d">할인 전 정가가 아니라 실제 결제금액으로 셈해요</div></div>
  <div class="box"><div class="k">보증보험</div><div class="v" style="font-size:46px;line-height:1.35">미리 고지</div><div class="d">들었다면 종류와 보장 내용을 계약 전에 알려야 해요</div></div>
 </div>
 <div class="box" style="margin-top:22px;padding:28px 30px">
  <p style="font-size:31px;color:#fff;font-weight:800">기간형인지 횟수형인지도 따로 적어요</p>
  <p style="font-size:28px;color:#C8C8C8;line-height:1.45;margin-top:6px">3개월권인지 30회권인지에 따라 환불 계산이 달라서 신청서를 나눠 쓰게 했어요.</p>
 </div>
 <div class="src">출처: 공정거래위원회 발표, 세계일보·SBS Biz(2026.7.20). 표준약관은 쓰도록 권하는 것이라 모든 곳이 쓰는 건 아니에요. 헬스장은 다른 계약서를 쓸 수 있어요.</div>""")

# 7 1월 등록 전에 물어볼 것 (비노 콕)
S.append(STY + f"""
 {bino('point', 160, 'position:absolute;right:60px;top:126px;transform:rotate(-4deg)')}
 <h2 style="margin-top:22px;margin-right:170px">새해 등록 전에<br><span class="y">이 질문 네 개</span></h2>
 <div class="ask">
  <div class="box"><div class="q">보증보험 들어 있나요? 증권 볼 수 있을까요?</div><div class="w">표준약관을 쓰는 곳이라면 계약 전에 알려 줘야 하는 내용이에요</div></div>
  <div class="box"><div class="q">중간에 그만두면 얼마 돌려받나요?</div><div class="w">실제 결제금액 기준인지, 위약금이 몇 %인지 숫자로 받아 두세요</div></div>
  <div class="box"><div class="q">3개월 할부로 결제해도 될까요?</div><div class="w">20만원 이상이면 3개월 이상 할부일 때 항변권을 쓸 수 있어요</div></div>
  <div class="box"><div class="q">기간권인가요, 횟수권인가요?</div><div class="w">남은 몫을 셀 기준이라 계약서에 적혀 있어야 해요</div></div>
 </div>
 <p style="font-size:28px;color:#BDBDBD;margin-top:24px;line-height:1.45">할인 폭이 클수록 한 번 더 물어보세요. 대답을 피하면 그것도 답이에요.</p>
 <div class="src">출처: 공정거래위원회 표준약관(2026.7.20), 공정거래위원회(정책브리핑 2022.4.28). 할부 수수료는 따로 붙을 수 있어요.</div>""")

# 8 Q&A
S.append(STY + """
 <h2 style="margin-top:22px">많이 헷갈려 하는<br><span class="y">질문 4개</span></h2>
 <div class="qa" style="gap:20px;margin-top:36px">
  <div class="box" style="padding:28px 30px"><div class="q" style="font-size:35px">할부가 이미 끝났으면요?</div><div class="a" style="font-size:30px">다 낸 거래는 항변권 대상이 아니에요. 사업자를 상대로 피해구제나 소송을 거쳐야 해요.</div></div>
  <div class="box" style="padding:28px 30px"><div class="q" style="font-size:35px">19만원짜리 3개월 할부는요?</div><div class="a" style="font-size:30px">20만원이 안 되면 항변권 요건에 못 미쳐요. 카드사에 이의 신청서를 서면으로 내 둘 수 있어요.</div></div>
  <div class="box" style="padding:28px 30px"><div class="q" style="font-size:35px">헬스장도 보증보험이 의무인가요?</div><div class="a" style="font-size:30px">아직 아니에요. 1개월 이상 미리 받는 체육시설에 의무로 하자는 법안이 국회에 계류 중이에요.</div></div>
  <div class="box" style="padding:28px 30px"><div class="q" style="font-size:35px">할인가로 냈는데 정가로 빼고 준대요</div><div class="a" style="font-size:30px">표준약관을 쓰는 곳이라면 실제 결제금액이 기준이에요. 계약서에 어떻게 적혔는지 먼저 보세요.</div></div>
 </div>
 <div class="src">출처: 공정거래위원회(정책브리핑 2022.4.28·표준약관 2026.7.20), 이투데이(2022.5.30), SBS Biz(2026.9.26), 위키트리(2026.9.27)</div>""")

# 9 마무리
S.append("""
 <h2 style="margin-top:36px">운동은 1년 치로 끊어도<br><span class="y">결제는 할부로</span> 나눠 두기</h2>
 <p class="lead" style="margin-top:16px">문 닫은 뒤보다 결제하는 날이 더 중요해요.</p>
 <div class="note" style="margin-top:36px;padding:34px 40px 38px;margin-right:60px">
  <div style="font-size:32px;margin-bottom:10px">등록하는 날 확인할 것</div>
  <div class="ck" style="font-size:48px"><span>20만원 이상, 3개월 이상 할부</span><span>보증보험 들었는지 묻기</span><span>환불 기준, 위약금 몇 %</span><span>기간권인지 횟수권인지</span><span>계약서·영수증 사진 남기기</span></div>
 </div>
 <p style="font-size:30px;margin-top:36px;color:#BDBDBD">새해에 운동 등록하려는 가족·친구에게 보내 주세요</p>
 <p style="font-size:30px;margin-top:14px;color:#BDBDBD">주제별 보험·돈 노트 더 보기 <b class="y" style="font-size:38px;font-weight:900">insusecretnote.com</b></p>
 <div class="src">일반 정보예요. 실제 환불과 항변 신청 결과는 계약 내용과 카드사 심사에 따라 달라요.</div>""")

SLIDES = S

MOTION = {
    "2": {"dur": 5, "still_t": 4.8, "js": """
window.setT=function(t){
 document.querySelectorAll('#yr .c').forEach((e,k)=>{
  const a=c((t-0.2-k*0.18)/0.5);const b=e.querySelector('.bar');b.style.transform='scaleY('+eo(a)+')';
  const v=e.querySelector('.v');v.style.opacity=c((t-0.5-k*0.18)/0.3);
 });
 document.querySelectorAll('#res .r1').forEach((e,k)=>{
  const a=c((t-2.0-k*0.35)/0.6);const f=e.querySelector('.fill');f.style.transform='scaleX('+eo(a)+')';f.style.transformOrigin='left';
  e.style.opacity=0.2+0.8*c((t-1.9-k*0.35)/0.3);
 });
};"""},
}

CAPTION = """1년 끊었는데
갑자기 폐업했다는 글
요즘 정말 많죠

폐업 피해로 신청해도
실제로 돌려받은 건
838건 중 150건이에요

그래서 결제 방법이
더 크게 갈라요

20만원 이상이면
3개월 이상 할부로
남은 할부금은 카드사에
안 낼 수 있어요

새해 등록 전에
가족·친구에게 보내 주세요

#헬스장폐업 #필라테스환불
#할부항변권 #새해운동
#보험비밀노트"""
