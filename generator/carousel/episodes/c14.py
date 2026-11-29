# 캐러셀 c14 · 돈 지키는 노트 ① 보이스피싱 당한 돈, 은행이 물어 준다던데? (환급과 책임분담 두 갈래)
# 배정: 주간 plan 없음(week-2026-11-30 미작성, 07시 기준). 직접 선정, 총괄 지침 4장 "아직 안 써 본 영역" 금융사기 피해
# 커뮤니티 키워드: "보이스피싱 당했어요 돌려받을 수 있나요", "은행이 물어 준다던데"
#   (블라인드 '보이스피싱 사기' 글, 로톡 상담 "피해금액 돌려받을 수 있나요", 다음 카페 자율배상 문의, 2026.11 조사)
# 점수: 보이스피싱 두 갈래 9점 / 겨울 동파·누수 배상 8점 / 독감 수액 실손 8점
# 공식·교차 출처:
#  - 금융위원회 2023.11.16 보도자료: 피해구제 흐름 지급정지 → 서면 피해구제 신청 3영업일 → 금감원 채권소멸 개시공고 2개월 → 환급금 지급 결정 2주
#  - KB Think 2024.5.3·2026.7.1: 3영업일 안 사건사고사실확인원·신분증 제출, 미제출 시 문자 안내 후 14일 지나면 지급정지 해제,
#      공고 2개월, 소멸일부터 14일 안 환급금 결정, 사기이용계좌 잔액 범위 안에서 환급
#  - SBS Biz 2024.6.18: 2024.1.1부터 비대면 금융사고 책임분담기준, 제3자가 동의 없이 이체·대출 실행한 경우, 직접 이체·출금 전달은 제외,
#      은행 예방 노력과 소비자 주의 정도를 함께 따짐
#  - 서울신문(twig24) 2026.5.12·시사경제 2026.9.26: 2024.1~2025.4 신청 433건, 배상 41건, 배상까지 평균 116일·최대 307일
#  - 금융위원회 2025.8.28 종합방안: 기존 자율배상은 제3자 송금·이체에 제한적, 무과실 배상책임 법제화 추진 / 머니투데이 2026.9.16: 정무위 계류
#  - 금융위원회 2026.3.13 보도자료·위키트리 2026.11.1·SBS Biz 2026.7.29: 통신사기피해환급법 개정 2026.3.12 본회의 통과, 공포 6개월 뒤 10월 시행,
#      거래소 지급정지·환급 의무, 가상자산도 구제 대상, 원하면 매도대금 현금 지급
#  - 정책브리핑 2024.8.23(금융위)·정책기자단 2026.11.5: 여신거래 안심차단, 비대면 계좌개설·오픈뱅킹 안심차단, 해제는 영업점 방문
#  - 시사경제 2026.9.26·머니투데이 2026.9.16: ASAP 의심정보 46만3천건 공유, 663억6천만원 사전 차단
#  - 확인이 1곳뿐인 내용(은행 무료 피해보상 보험 70%·1천만원, 환급률 28%, 첫 배상 15% 사례)은 화면에서 뺌
from kit import bino
from covers import cover, layout_for

SERIES = "보험회사 몰래 적어둔 노트"
LABEL = "돈 지키는 노트 ①"
TOPIC = "보이스피싱 피해금 두 갈래(직접 송금은 피해구제 환급·몰래 빠져나간 돈은 은행 책임분담)·3영업일·2개월·14일·433건 중 41건·코인 개정법·안심차단 3종"
SOURCES = ["https://www.fsc.go.kr/edu/news/81097 (금융위원회 2023.11.16 피해구제 절차)",
           "https://kbthink.com/fraud/voice-phishing-recovery.html (KB Think 2026.7.1, 보험사명 화면 미표기)",
           "https://kbthink.com/content/tam-dcp-cms/main/living-finance/talk-cardnews/2024/consumerprotection2.html (KB Think 2024.5.3)",
           "https://biz.sbs.co.kr/amp/article/20000176903 (SBS Biz 2024.6.18 책임분담기준)",
           "https://www.twig24.com/news/finance/2026/05/12/20260512500255 (서울신문 2026.5.12)",
           "https://sateconomy.co.kr/news/view/1065612985251011 (시사경제 2026.9.26)",
           "https://fsc.go.kr/po010105/85187 (금융위원회 2025.8.28 보이스피싱 근절 종합방안)",
           "https://www.mt.co.kr/finance/2026/09/16/2026091516533820771 (머니투데이 2026.9.16)",
           "https://fsc.go.kr/po010106/86446 (금융위원회 2026.3.13 통신사기피해환급법 개정 통과)",
           "https://www.wikitree.co.kr/articles/1170762 (위키트리 2026.11.1)",
           "https://biz.sbs.co.kr/amp/article/20000325282 (SBS Biz 2026.7.29)",
           "https://www.korea.kr/news/policyNewsView.do?newsId=148932996 (정책브리핑 2024.8.23 여신거래 안심차단)",
           "https://www.korea.kr/news/reporterView.do?newsId=148974933 (정책기자단 2026.11.5)",
           "https://www.teamblind.com/kr/post/보이스피싱-사기-JJH3SHGR (블라인드, 커뮤니티 말투 참고)"]

S = []
# 1 표지 (B1: 제목 위 + 비노 가운데, 반전형)
S.append(cover(layout_for(14),
               "보이스피싱 당한 돈<br><span class=\"r\">은행이 물어 준다</span>던데?",
               chip="433명 신청, 41명 받았어요",
               pose="wow", accent="y"))

# 2 갈림길 (움직이는 장)
S.append(f"""
 <h2>돌려받는 길은<br><span class="y">어떻게 빠져나갔나</span>로 갈려요</h2>
 <p class="lead" style="margin-top:14px">은행에 전화하기 전에 이것부터 떠올려 보세요.</p>
 <div style="display:flex;gap:22px;margin-top:34px">
  <div class="box" id="g1" style="flex:1;opacity:0;padding:28px 28px;border-color:#7FB2FF">
   <p style="font-size:30px;color:#7FB2FF;font-weight:800">A</p>
   <p style="font-size:38px;color:#fff;font-weight:900;line-height:1.3;margin-top:6px">속아서<br>내가 직접 보냈어요</p>
   <p style="font-size:28px;color:#BDBDBD;line-height:1.45;margin-top:14px">"검찰인데요", "아들인데 폰 고장" 같은 말에 이체</p>
   <div style="margin-top:22px;border-top:2px solid #2E2E2E;padding-top:18px"><p style="font-size:30px;color:#fff;font-weight:800">피해구제 신청</p><p style="font-size:27px;color:#BDBDBD;line-height:1.45;margin-top:6px">사기 계좌에 남은 돈을 돌려받는 길</p></div>
  </div>
  <div class="box" id="g2" style="flex:1;opacity:0;padding:28px 28px;border-color:#FFE45C">
   <p style="font-size:30px;color:#FFE45C;font-weight:800">B</p>
   <p style="font-size:38px;color:#fff;font-weight:900;line-height:1.3;margin-top:6px">나도 모르게<br>빠져나갔어요</p>
   <p style="font-size:28px;color:#BDBDBD;line-height:1.45;margin-top:14px">문자 링크·악성 앱 뒤에 남이 내 명의로 이체·대출</p>
   <div style="margin-top:22px;border-top:2px solid #2E2E2E;padding-top:18px"><p style="font-size:30px;color:#fff;font-weight:800">피해구제 + 은행 배상 신청</p><p style="font-size:27px;color:#BDBDBD;line-height:1.45;margin-top:6px">은행이 손해를 나눠 지는 기준이 있어요</p></div>
  </div>
 </div>
 <div class="note" id="gz" style="margin-top:44px;font-size:36px;opacity:0">은행이 물어 주는 건 B일 때예요.<br>A는 은행 배상 대상에서 빠져요.</div>
 <div class="src">출처: SBS Biz(2024.6.18), 서울신문(2026.5.12), 금융위원회(2025.8.28 종합방안). 사건마다 판단은 달라질 수 있어요.</div>""")

# 3 지금 바로 할 순서
S.append(f"""
 <h2>보낸 걸 안 순간,<br><span class="r">이 순서로</span></h2>
 <div class="rows" style="gap:20px;margin-top:34px">
  <div class="row box" style="padding:26px 28px"><div class="num" style="background:#FF6B6B">1</div><div><h3>지금 바로 지급정지</h3><p>경찰 112나 돈을 보낸 은행 고객센터에 전화해요. 사기 계좌에 돈이 남아 있을 때 묶는 게 핵심이에요.</p></div></div>
  <div class="row box" style="padding:26px 28px"><div class="num">2</div><div><h3>경찰서에서 서류 한 장</h3><p>사건사고사실확인원을 발급받아요. 신분증도 챙기세요.</p></div></div>
  <div class="row box" style="padding:26px 28px"><div class="num">3</div><div><h3>3영업일 안에 피해구제 신청</h3><p>지급정지를 신청한 은행에 서류를 내요. 늦으면 문자가 오고, 그 뒤 14일이 지나도록 안 내면 지급정지가 풀려요.</p></div></div>
  <div class="row box" style="padding:26px 28px"><div class="num">4</div><div><h3>돈이 다른 계좌로 넘어갔다면</h3><p>그 은행에도 지급정지를 따로 요청해요.</p></div></div>
 </div>
 <div class="src">출처: 금융위원회(2023.11.16 보도자료), KB Think(2024.5.3·2026.7.1). 영업일은 주말·공휴일을 빼고 세요.</div>""")

# 4 환급까지 걸리는 시간
S.append(f"""
 <h2>돌려받기까지<br><span class="y">약 두 달 반</span>이 걸려요</h2>
 <div class="stat" style="margin-top:30px">
  <div class="box"><div class="k">서류 제출</div><div class="v r">3영업일</div><div class="d">지급정지 뒤</div></div>
  <div class="box"><div class="k">금감원 공고</div><div class="v y">2개월</div><div class="d">이의 없으면<br>계좌 권리 소멸</div></div>
  <div class="box"><div class="k">환급금 결정</div><div class="v b">14일</div><div class="d">소멸한 날부터</div></div>
 </div>
 <div class="box" style="margin-top:36px;padding:30px 32px">
  <p style="font-size:33px;color:#fff;font-weight:800">돌려받는 돈의 한계</p>
  <p style="font-size:32px;color:#C8C8C8;line-height:1.5;margin-top:10px">환급은 <b style="color:#FFE45C">사기 계좌에 남아 있던 돈 안에서만</b> 나와요. 이미 빼 간 돈은 이 절차로 돌아오지 않아요. 몇 분 차이로 금액이 달라지는 이유예요.</p>
 </div>
 <div class="box" style="margin-top:22px;padding:30px 32px">
  <p style="font-size:33px;color:#fff;font-weight:800">2개월 공고는 누가 하나요</p>
  <p style="font-size:32px;color:#C8C8C8;line-height:1.5;margin-top:10px">은행이 요청하면 금감원이 공고하고 사기 계좌 주인에게 알려요. 그동안 이의가 없으면 그 계좌 돈에 대한 권리가 사라지고 환급으로 넘어가요.</p>
 </div>
 <div class="src">출처: 금융위원회(2023.11.16), KB Think(2024.5.3·2026.7.1)</div>""")

# 5 은행 책임분담 (B일 때)
S.append(f"""
 <h2>B라면, 은행 배상은<br><span class="r">이만큼 좁아요</span></h2>
 <div class="stat" style="margin-top:28px">
  <div class="box"><div class="k">배상 신청</div><div class="v">433건</div></div>
  <div class="box"><div class="k">실제 배상</div><div class="v y">41건</div></div>
  <div class="box"><div class="k">배상까지</div><div class="v b">116일</div><div class="d">평균, 최대 307일</div></div>
 </div>
 <p style="font-size:25px;color:#9E9E9E;margin-top:12px">2024년 1월~2025년 4월 은행권 집계</p>
 <table style="margin-top:20px;font-size:29px">
  <thead><tr><th style="width:24%"></th><th class="new">대상이 될 수 있어요</th><th>빠져요</th></tr></thead>
  <tbody>
   <tr><th>방식</th><td>남이 내 동의 없이 인터넷·모바일뱅킹으로 이체하거나 대출을 받은 경우</td><td>속아서 내가 직접 이체하거나 돈을 뽑아 건넨 경우</td></tr>
   <tr><th>시기</th><td>2024년 1월 1일 이후 사고</td><td>그 전에 난 사고</td></tr>
   <tr><th>금액</th><td colspan="2">정해진 비율이 없어요. 은행의 예방 노력과 내 주의 정도를 함께 따져 정해요.</td></tr>
  </tbody>
 </table>
 <div class="box" style="margin-top:26px;padding:22px 28px;border-color:#FFE45C"><p style="font-size:31px;color:#E0E0E0;line-height:1.5">B여도 <b style="color:#fff">피해구제 신청은 같이</b> 해요. 은행 배상은 따로 심사라 몇 달이 걸릴 수 있어요.</p></div>
 <div class="src">출처: SBS Biz(2024.6.18), 서울신문(2026.5.12), 시사경제(2026.9.26), 금융위원회(2025.8.28)</div>""")

# 6 코인으로 넘어간 돈
S.append(f"""
 <h2>코인으로 넘어간 돈도<br><span class="b">올해 10월부터</span> 길이 생겼어요</h2>
 <p class="lead" style="margin-top:14px">통신사기피해환급법이 올해 3월 국회를 통과해 10월에 시행됐어요.</p>
 <div class="rows" style="gap:16px;margin-top:28px">
  <div class="row box" style="padding:22px 28px"><div class="num" style="background:#7FB2FF">1</div><div><h3>거래소도 은행처럼</h3><p>의심 계정을 바로 지급정지하고 피해자 환급을 도울 의무가 생겼어요.</p></div></div>
  <div class="row box" style="padding:22px 28px"><div class="num" style="background:#7FB2FF">2</div><div><h3>가상자산도 구제 대상</h3><p>예전에는 돈(금전)만 대상이었어요. 이제 코인도 피해구제 범위에 들어가요.</p></div></div>
  <div class="row box" style="padding:22px 28px"><div class="num" style="background:#7FB2FF">3</div><div><h3>원하면 현금으로</h3><p>피해자가 원하면 거래소가 그 코인을 팔아 현금으로 줄 수 있어요.</p></div></div>
 </div>
 <div class="box" style="margin-top:22px;padding:22px 28px;border-color:#FFE45C"><p style="font-size:31px;color:#E0E0E0;line-height:1.5">자동으로 돌려주는 게 아니에요. 112 신고와 함께 <b style="color:#fff">거래소 고객센터에 출금 중지</b>를 직접 요청해야 해요.</p></div>
 <div class="src">출처: 금융위원회(2026.3.13 보도자료), 위키트리(2026.11.1), SBS Biz(2026.7.29). 세부 절차는 하위 규정에 따라 달라질 수 있어요.</div>""")

# 7 미리 막는 3종 (비노 쉿)
S.append(f"""
 <h2>부모님 명의는<br><span class="y">미리 잠가 둘 수</span> 있어요</h2>
 {bino('shh', 180, 'position:absolute;right:56px;top:150px;transform:rotate(6deg)')}
 <p class="lead" style="margin-top:14px;margin-right:170px">이름은 '안심차단'. 본인이 신청해요.</p>
 <table style="margin-top:30px;font-size:33px;line-height:1.45">
  <thead><tr><th style="width:34%">서비스</th><th>막아 주는 것</th></tr></thead>
  <tbody>
   <tr><th style="color:#fff;font-weight:800;font-size:31px;padding:20px 18px">여신거래<br>안심차단</th><td>내 이름으로 새 신용대출·카드론·할부금융 등이 실행되는 것</td></tr>
   <tr><th style="color:#fff;font-weight:800;font-size:31px;padding:20px 18px">비대면 계좌개설<br>안심차단</th><td>앱·인터넷으로 내 이름 새 계좌를 여는 것</td></tr>
   <tr><th style="color:#fff;font-weight:800;font-size:31px;padding:20px 18px">오픈뱅킹<br>안심차단</th><td>다른 앱에 내 계좌를 새로 연결해 돈을 빼 가는 것</td></tr>
  </tbody>
 </table>
 <div class="box" style="margin-top:24px;padding:22px 28px"><p style="font-size:30px;color:#E0E0E0;line-height:1.5">신청은 거래하는 금융회사에서 해요. <b style="color:#fff">풀 때는 영업점에 직접 가야</b> 해서 사기범이 대신 풀기 어려워요.</p></div>
 <div class="src">출처: 정책브리핑(금융위원회 2024.8.23), 정책브리핑 정책기자단(2026.11.5). 신청 방법은 금융회사마다 다를 수 있어요.</div>""")

# 8 헷갈리는 질문
S.append(f"""
 <h2>가족이 당했을 때<br>가장 많이 묻는 <span class="y">질문 4개</span></h2>
 <div class="qa" style="gap:14px;margin-top:24px">
  <div class="box"><p class="q">은행이 다 물어 주는 법이 생겼다던데요?</p><p class="a">은행 잘못이 없어도 배상하게 하는 법안은 정부가 추진 중이에요. 올해 9월 기준 국회에 계류 중이었어요. 지금 난 피해는 지금 제도로 바로 신청하세요.</p></div>
  <div class="box"><p class="q">사기 계좌 돈이 벌써 빠졌대요</p><p class="a">피해구제는 남은 돈 안에서만 돌려줘요. 다른 계좌로 넘어간 흔적이 있으면 그 계좌도 지급정지를 요청하세요.</p></div>
  <div class="box"><p class="q">서류 3영업일, 놓쳤어요</p><p class="a">은행이 문자로 알려 줘요. 그 뒤 14일 안에도 안 내면 지급정지가 풀려요. 문자를 받은 날 바로 내세요.</p></div>
  <div class="box"><p class="q">내 보험으로도 되나요?</p><p class="a">전자금융사기 피해를 보상하는 담보가 들어 있는 보험도 있어요. 증권의 특약 이름을 확인해 보세요. 보험사·상품마다 달라요.</p></div>
 </div>
 <div class="src">출처: 금융위원회(2025.8.28), 머니투데이·시사경제(2026.9), KB Think(2024.5.3·2026.7.1)</div>""")

# 9 마무리 (표지 질문의 답을 한 문장으로)
S.append(f"""
 <h2 style="margin-top:36px">은행이 물어 주는 건<br><span class="y">몰래 빠져나간 돈</span>이에요</h2>
 <p class="lead" style="margin-top:16px">속아서 보낸 돈은 은행 배상보다 <b>3영업일 안 피해구제 신청</b>이 먼저예요.</p>
 <div class="note" style="margin-top:40px;padding:36px 40px 40px;margin-right:60px">
  <div style="font-size:32px;margin-bottom:10px">부모님 휴대폰 옆에 붙여 둘 것</div>
  <div class="ck"><span>보냈다면 112·은행에 바로 전화</span><span>사건사고사실확인원 발급</span><span>3영업일 안 피해구제 신청</span><span>코인이면 거래소에도 연락</span><span>안심차단 3종 미리 신청</span></div>
 </div>
 <p style="font-size:32px;margin-top:44px;color:#BDBDBD">주제별 보험·돈 노트 더 보기<br><b class="y" style="font-size:42px;font-weight:900">insusecretnote.com</b></p>
 <div class="src">일반 정보이며, 실제 환급·배상 여부는 사건 경위와 금융회사 심사에 따라 달라요.</div>""")

SLIDES = S

MOTION = {
    "2": {"dur": 5, "still_t": 4.8, "js": """
window.setT=function(t){
 const a=c((t-0.2)/0.5), b=c((t-1.0)/0.5), z=c((t-2.2)/0.5);
 $('#g1').style.opacity=a; $('#g1').style.transform='translateX('+((1-eo(a))*-40)+'px)';
 $('#g2').style.opacity=b; $('#g2').style.transform='translateX('+((1-eo(b))*40)+'px)';
 $('#gz').style.opacity=z; $('#gz').style.transform='rotate(-2deg) scale('+(0.92+0.08*eb(z))+')';
};"""},
}

CAPTION = """"보이스피싱 당했는데
은행이 물어 준다던데요?"

433명이 신청했고
41명이 받았어요

은행이 나눠 지는 건
나 몰래 빠져나간 돈일 때
속아서 직접 보낸 돈은
피해구제 신청이 먼저예요

보냈다면 바로 112·은행
3영업일 안에 서류
코인이면 거래소에도

부모님께 꼭 보내 두세요

#보이스피싱 #피해구제
#안심차단 #부모님
#보험비밀노트"""
