# 캐러셀 c15 · 몰라서 못 받는 보험금 ④ 귀찮아서 묵혀 둔 실비 영수증, 몇 년 전 것까지 될까 (미청구 실손 1조원과 3년)
# 배정: 주간 plan week-2026-11-30 캐러셀 2번(9점), 수요일(12/2) 배정. 월요일 릴스 ep34(같은 발표)의 캐러셀 확장판
# 커뮤니티 키워드: "귀찮아서 묵혀놨더니", "실비 청구 몇 년 전 것도 되나요"
#   (클리앙 모두의공원 '실손보험 청구했는데요' 2026.5.20 글과 댓글의 "번거로워요", 지식iN·블로그의 지난 영수증 청구 질문, 2026.12 조사)
# 점수: 미청구 실손 3년 9점 (모르면 돈을 잃음 2, 커뮤니티 반복 2, 부모님께 보낼 내용 2, 공식 발표 2, 깊이 1)
# 공식·교차 출처:
#  - 금융위원회 2026.11.19 실손보험 점검회의(KDI 경제정보센터 자료): 미청구 보험금 찾기 서비스 2027년 1분기, 과거 3년, 카드 결제기록과 청구이력 결합, 실손24 연계율 54.2%
#  - 비즈니스워치·CEO스코어데일리·파이낸셜뉴스 2026.11.19: 최근 3년(2024~2026년) 미청구 최대 1조원 추산, 소멸시효 3년,
#      카드 결제정보(요양기관명·결제일·금액)와 한국신용정보원 청구·지급정보 대조, 연계율 54.2%(10만5643곳 중 5만7258곳, 11월 18일),
#      미청구 이유(병원 이름 기억 못 함, 소액이라 번거로움), 현금 결제는 빠질 수 있음·미연계 기관은 가능성만 안내(비즈니스워치),
#      출시 전 시스템 개발과 법령 개정 필요, 2026.10.7부터 네이버 지도·네이버페이·토스에서 청구
#  - 법제처 2015.3.4(정책브리핑): 상법 개정으로 보험금 청구 기간 2년에서 3년, 2015.3.12 시행
#  - 보험금청구권 소멸시효 기산점: 보험사고가 발생해 권리를 행사할 수 있게 된 때(대법원 2009다14340 등, korea.legal 정리), Daum 2026.5.30 기사
#  - 금융위원회 2025.10.24: 실손24 의원·약국 확대, 네이버지도·카카오맵 '실손24' 검색, '참여 요청하기', 고령 부모·미성년 자녀 대리청구(가족관계는 공공마이데이터), 콜센터 1811-3000
#  - 정책브리핑 정책기자단 2026.10: 실손24는 영수증·진료비 세부 산정 내역서·처방전을 전송, 청구 완료가 지급 확정은 아님, 추가 서류는 보험사 안내 확인
#  - 확인이 1곳뿐인 내용(금액대별 서류 기준, 가입자 596만 명, 피보험자 4035만 명)은 화면에서 뺌
from kit import bino
from covers import cover, layout_for

SERIES = "보험회사 몰래 적어둔 노트"
LABEL = "몰라서 못 받는 보험금 ④"
TOPIC = "미청구 실손보험금 최대 1조원·청구 기한 3년(진료일부터)·2023년 12월 진료분 이번 달부터 마감·찾기 서비스 2027년 1분기(카드 결제기록 대조, 현금 결제 빠짐)·직접 찾는 순서·대리청구"
SOURCES = ["https://eiec.kdi.re.kr/policy/materialView.do?num=289819 (금융위원회 2026.11.19 실손보험 점검회의)",
           "https://news.bizwatch.co.kr/article/finance/2026/11/19/0015 (비즈니스워치 2026.11.19)",
           "https://ceoscoredaily.com/page/view/2026111912513957522 (CEO스코어데일리 2026.11.19)",
           "https://www.fnnews.com/news/202611191337239520 (파이낸셜뉴스 2026.11.19)",
           "https://www.korea.kr/briefing/policyBriefingView.do?newsId=148791936 (법제처 2015.3.4 소멸시효 3년)",
           "https://korea.legal/wiki/보험금청구권의-소멸시효/ (기산점 판례 정리)",
           "https://v.daum.net/v/KWIGM5UZv8 (Daum 2026.5.30 청구 기한)",
           "https://www.fsc.go.kr/no040101?cnId=2920 (금융위원회 2025.10.24 실손24 이용 안내)",
           "https://www.korea.kr/news/reporterView.do?newsId=148974239 (정책브리핑 정책기자단 실손24)",
           "https://www.clien.net/service/board/park/19193453 (클리앙, 커뮤니티 말투 참고)"]

S = []
# 1 표지 (A2: 사진 위 + 제목 아래, 질문형)
S.append(cover(layout_for(15),
               "실비 청구 안 한 거,<br><span class=\"y\">몇 년 전 것</span>까지 돼요?",
               chip="귀찮아서 묵혀 둔 병원 영수증",
               sub="3년 동안 안 찾아간 실손보험금, 최대 1조원으로 추산돼요",
               photo="photos/documents/pixabay_273857.jpg", accent="y"))

# 2 숫자 (움직이는 장)
S.append(f"""
 <h2>안 찾아간 실손보험금<br><span class="y">최대 1조원</span>이래요</h2>
 <p class="lead" style="margin-top:14px">금융위원회가 2024~2026년 3년 동안 청구되지 않은 돈을 이만큼으로 봤어요.</p>
 <div class="stat" style="margin-top:24px">
  <div class="box" id="k1" style="opacity:0"><div class="k">미청구 추산</div><div class="v y">1조원</div><div class="d">최대, 최근 3년</div></div>
  <div class="box" id="k2" style="opacity:0"><div class="k">청구 기한</div><div class="v r">3년</div><div class="d">지나면 청구 못 해요</div></div>
  <div class="box" id="k3" style="opacity:0"><div class="k">실손24 연계</div><div class="v b"><span id="cnt">54.2</span>%</div><div class="d">병원·약국<br>11월 18일 기준</div></div>
 </div>
 <div class="box" style="margin-top:26px;padding:26px 32px">
  <p style="font-size:33px;color:#fff;font-weight:800">왜 안 찾아갔을까요</p>
  <div class="rows" style="gap:10px;margin-top:14px">
   <div class="row"><div class="num" style="width:52px;height:52px;font-size:28px">1</div><div><h3 style="font-size:33px">다녀온 병원·약국 이름이 기억 안 나서</h3></div></div>
   <div class="row"><div class="num" style="width:52px;height:52px;font-size:28px">2</div><div><h3 style="font-size:33px">병원비가 적어서, 절차가 번거로워서</h3></div></div>
  </div>
 </div>
 <div class="note" id="kz" style="margin-top:34px;font-size:36px;opacity:0">몇천 원 약국 영수증도 3년이면 끝나요.</div>
 <div class="src">출처: 금융위원회 실손보험 점검회의(2026.11.19), 비즈니스워치·CEO스코어데일리·파이낸셜뉴스(2026.11.19)</div>""")

# 3 3년은 언제부터
S.append(f"""
 <h2>3년은<br><span class="r">진료받은 날</span>부터 세요</h2>
 <p class="lead" style="margin-top:14px">보험금을 청구할 권리는 3년 동안 쓰지 않으면 사라져요. 실손은 보통 병원비를 낸 진료일이 시작점이에요.</p>
 <table style="margin-top:28px;font-size:31px">
  <thead><tr><th style="width:42%">진료받은 때</th><th class="new">3년이 차는 때</th></tr></thead>
  <tbody>
   <tr><td style="color:#fff;font-weight:800">2023년 12월</td><td><b style="color:#FF6B6B">2026년 12월, 이번 달</b>부터 차례로</td></tr>
   <tr><td style="color:#fff;font-weight:800">2024년 1~3월</td><td>2027년 1~3월</td></tr>
   <tr><td style="color:#fff;font-weight:800">2024년 6월</td><td>2027년 6월</td></tr>
   <tr><td style="color:#fff;font-weight:800">오늘 진료</td><td>2029년 12월</td></tr>
  </tbody>
 </table>
 <div class="box" style="margin-top:28px;padding:24px 30px">
  <p style="font-size:30px;color:#E0E0E0;line-height:1.5">원래는 2년이었어요. 상법이 바뀌어 <b style="color:#fff">2015년 3월 12일부터 3년</b>으로 늘었어요.</p>
 </div>
 <div class="note" style="margin-top:30px;font-size:36px;margin-right:80px">진료받은 날 + 3년 = 마지막 날</div>
 <div class="src">출처: 상법 제662조, 법제처(2015.3.4), 대법원 판례(보험사고가 생겨 청구할 수 있게 된 때부터). 입원처럼 치료가 이어진 경우 등 시작점은 사안마다 달라질 수 있어요.</div>""")

# 4 내년 1분기 찾기 서비스
S.append(f"""
 <h2>내년 1분기 '찾아 주는' 기능은<br><span class="y">카드 기록</span>으로 찾아요</h2>
 <div class="rows" style="gap:12px;margin-top:22px">
  <div class="row box" style="padding:20px 28px"><div class="num" style="background:#7FB2FF">1</div><div><h3>실손24 앱에서 동의</h3><p>금융 마이데이터 조회에 동의해요.</p></div></div>
  <div class="row box" style="padding:20px 28px"><div class="num" style="background:#7FB2FF">2</div><div><h3>카드 결제로 진료일을 추정</h3><p>병원 이름, 결제일, 금액으로 최근 3년 병·의원 방문을 찾아요.</p></div></div>
  <div class="row box" style="padding:20px 28px"><div class="num" style="background:#7FB2FF">3</div><div><h3>청구 기록과 맞춰 보기</h3><p>한국신용정보원의 청구·지급 기록과 대조해 안 한 건을 알려 줘요.</p></div></div>
 </div>
 <table style="margin-top:16px;font-size:29px">
  <thead><tr><th style="width:34%">이런 건</th><th>이렇게 돼요</th></tr></thead>
  <tbody>
   <tr><th style="color:#fff;font-weight:800">현금으로 낸 병원비</th><td>카드 기록이 없어 <b style="color:#FF6B6B">안내에서 빠질 수</b> 있어요</td></tr>
   <tr><th style="color:#fff;font-weight:800">연계 안 된 병원</th><td>가능성만 안내해요. 서류는 병원에서 직접 받아요</td></tr>
  </tbody>
 </table>
 <div class="box" style="margin-top:16px;padding:20px 30px;border-color:#FFE45C"><p style="font-size:30px;color:#E0E0E0;line-height:1.5">실손24에 연계된 병원·약국은 <b style="color:#fff">54.2%</b>예요. 금융위원회는 연말까지 80~90%를 목표로 잡았어요.</p></div>
 <div class="src">출처: 금융위원회(2026.11.19), 비즈니스워치·파이낸셜뉴스(2026.11.19). 출시 전에 시스템 개발과 법령 개정이 필요한 계획 단계예요.</div>""")

# 5 기다리면 놓치는 것 (움직이는 장)
S.append(f"""
 <h2>기다리는 사이에도<br><span class="r">3년은 지나가요</span></h2>
 <p class="lead" style="margin-top:14px">찾기 기능이 보는 건 2024~2026년 진료분이에요. 그 앞의 영수증은 직접 챙겨야 해요.</p>
 <div style="display:flex;flex-direction:column;gap:14px;margin-top:26px">
  <div class="box" style="padding:18px 28px;border-color:#FF6B6B">
   <p style="font-size:34px;color:#fff;font-weight:900">2023년 진료분</p>
   <div style="height:22px;background:#2A2A2A;border-radius:11px;margin-top:14px;overflow:hidden"><div id="b1" style="height:100%;width:0;background:#FF6B6B;border-radius:11px"></div></div>
   <p style="font-size:29px;color:#C8C8C8;line-height:1.45;margin-top:12px">올해 안에 차례로 기한이 차요. 찾기 기능 범위 밖이에요.</p>
  </div>
  <div class="box" style="padding:18px 28px;border-color:#FFE45C">
   <p style="font-size:34px;color:#fff;font-weight:900">2024년 1~3월 진료분</p>
   <div style="height:22px;background:#2A2A2A;border-radius:11px;margin-top:14px;overflow:hidden"><div id="b2" style="height:100%;width:0;background:#FFE45C;border-radius:11px"></div></div>
   <p style="font-size:29px;color:#C8C8C8;line-height:1.45;margin-top:12px">2027년 1~3월에 끝나요. 기능이 나오는 시기와 겹쳐요.</p>
  </div>
  <div class="box" style="padding:18px 28px;border-color:#7FB2FF">
   <p style="font-size:34px;color:#fff;font-weight:900">2024년 4월 이후 진료분</p>
   <div style="height:22px;background:#2A2A2A;border-radius:11px;margin-top:14px;overflow:hidden"><div id="b3" style="height:100%;width:0;background:#7FB2FF;border-radius:11px"></div></div>
   <p style="font-size:29px;color:#C8C8C8;line-height:1.45;margin-top:12px">찾기 기능으로 볼 수 있어요. 현금 결제 건은 빠질 수 있어요.</p>
  </div>
 </div>
 <div class="note" style="margin-top:26px;font-size:36px;margin-right:80px">빨간 줄부터 먼저 청구하세요.</div>
 <div class="src">출처: 금융위원회(2026.11.19), 비즈니스워치(2026.11.19). 출시 시기는 2027년 1분기 목표로, 계획이 바뀔 수 있어요.</div>""")

# 6 지금 직접 찾는 순서
S.append(f"""
 <h2>지금 내가 찾는다면<br><span class="y">이 순서로</span></h2>
 <div class="rows" style="gap:16px;margin-top:30px">
  <div class="row box" style="padding:24px 28px"><div class="num">1</div><div><h3>카드 앱에서 병원 결제 검색</h3><p>'의원', '병원', '약국'으로 최근 3년 결제를 찾고, 가장 오래된 것부터 적어요.</p></div></div>
  <div class="row box" style="padding:24px 28px"><div class="num">2</div><div><h3>네이버 지도에서 '실손24' 검색</h3><p>그 병원이 연계됐는지 봐요. 예전에 없던 곳도 새로 연계됐을 수 있어요.</p></div></div>
  <div class="row box" style="padding:24px 28px"><div class="num">3</div><div><h3>연계된 곳은 앱에서 바로</h3><p>실손24 앱, 네이버 지도·네이버페이·토스에서 병원과 진료일만 고르면 서류 없이 보내져요.</p></div></div>
  <div class="row box" style="padding:24px 28px"><div class="num">4</div><div><h3>안 된 곳은 서류를 받아서</h3><p>영수증과 진료비 세부내역서를 받아 보험사 앱에 사진으로 내요. 실손24의 '참여 요청하기'로 연계를 요청할 수도 있어요.</p></div></div>
 </div>
 <div class="src">출처: 금융위원회(2025.10.24 실손24 안내·2026.11.19), 정책브리핑 정책기자단(2026.10). 필요한 서류는 보험사·청구 금액에 따라 달라요.</div>""")

# 7 부모님 몫 (비노 콕)
S.append(f"""
 <h2>부모님 영수증은<br><span class="y">자녀가 대신</span> 보낼 수 있어요</h2>
 {bino('point', 180, 'position:absolute;right:56px;top:150px;transform:rotate(6deg)')}
 <p class="lead" style="margin-top:14px;margin-right:170px">실손24는 가족이 대신 청구하는 기능이 있어요.</p>
 <table style="margin-top:28px;font-size:30px;line-height:1.45">
  <tbody>
   <tr><th style="color:#fff;font-weight:800;font-size:30px;width:30%;padding:20px 18px">누구 것을</th><td>나이 드신 부모님, 미성년 자녀</td></tr>
   <tr><th style="color:#fff;font-weight:800;font-size:30px;padding:20px 18px">가족 확인</th><td>공공 마이데이터로 가족관계를 확인해요. 서류를 따로 떼지 않아도 돼요</td></tr>
   <tr><th style="color:#fff;font-weight:800;font-size:30px;padding:20px 18px">막히면</th><td>실손24 전용 콜센터 1811-3000</td></tr>
  </tbody>
 </table>
 <div class="box" style="margin-top:26px;padding:26px 30px;border-color:#FFE45C">
  <p style="font-size:32px;color:#fff;font-weight:800">부모님께 전화로 물어볼 세 가지</p>
  <p style="font-size:30px;color:#C8C8C8;line-height:1.55;margin-top:10px">올해 다니신 병원·약국 이름<br>약국 영수증을 버리시는지<br>병원비를 현금으로 내시는지</p>
 </div>
 <div class="src">출처: 금융위원회(2025.10.24 실손24 이용 안내). 콜센터 운영 시간은 실손24 누리집에서 확인하세요.</div>""")

# 8 청구 전에 알아 둘 것
S.append(f"""
 <h2>몰아서 청구할 때<br><span class="b">알아 둘 것 네 가지</span></h2>
 <div class="qa" style="gap:16px;margin-top:28px">
  <div class="box" style="padding:24px 30px"><p style="font-size:33px;font-weight:800;color:#fff">보냈다고 받은 건 아니에요</p><p class="a" style="font-size:29px">청구 완료는 접수까지예요. 심사와 지급은 가입한 보험사가 해요.</p></div>
  <div class="box" style="padding:24px 30px"><p style="font-size:33px;font-weight:800;color:#fff">추가 서류를 요청받을 수 있어요</p><p class="a" style="font-size:29px">실손24는 영수증, 세부 산정 내역서, 처방전을 보내요. 그 밖의 서류는 보험사 안내를 따로 봐요.</p></div>
  <div class="box" style="padding:24px 30px"><p style="font-size:33px;font-weight:800;color:#fff">영수증 금액이 그대로 나오진 않아요</p><p class="a" style="font-size:29px">실손은 가입 시기와 상품에 따라 진료 한 번에 빼는 금액이 있어요. 아주 적은 건은 받을 돈이 없을 수도 있어요.</p></div>
  <div class="box" style="padding:24px 30px"><p style="font-size:33px;font-weight:800;color:#fff">현금 영수증은 따로 모아요</p><p class="a" style="font-size:29px">카드 기록으로 찾는 방식에서 빠질 수 있어서, 종이 영수증이 유일한 기록이 돼요.</p></div>
 </div>
 <div class="src">출처: 정책브리핑 정책기자단(2026.10), 비즈니스워치(2026.11.19). 보험사·상품에 따라 다를 수 있어요.</div>""")

# 9 마무리 (표지 질문의 답을 한 문장으로)
S.append(f"""
 <h2 style="margin-top:36px">진료받은 날부터<br><span class="y">3년까지</span> 돼요</h2>
 <p class="lead" style="margin-top:16px">2023년 12월 진료분은 <b>이번 달부터</b> 차례로 끝나요. 오래된 것부터 보내세요.</p>
 <div class="note" style="margin-top:40px;padding:36px 40px 40px;margin-right:60px">
  <div style="font-size:32px;margin-bottom:10px">올해 가기 전에 할 것</div>
  <div class="ck"><span>카드 앱에서 병원·약국 결제 찾기</span><span>네이버 지도에서 '실손24' 확인</span><span>2023년 진료분부터 청구</span><span>현금 영수증 따로 모으기</span><span>부모님 것도 대신 청구</span></div>
 </div>
 <p style="font-size:32px;margin-top:44px;color:#BDBDBD">주제별 보험·돈 노트 더 보기<br><b class="y" style="font-size:42px;font-weight:900">insusecretnote.com</b></p>
 <div class="src">일반 정보이며, 실제 지급 여부와 금액은 가입한 상품과 보험사 심사에 따라 달라요.</div>""")

SLIDES = S

MOTION = {
    "2": {"dur": 5, "still_t": 4.8, "js": """
window.setT=function(t){
 const a=c((t-0.2)/0.5), b=c((t-0.7)/0.5), d=c((t-1.2)/0.5), z=c((t-2.6)/0.5), n=c((t-1.2)/1.2);
 [['#k1',a],['#k2',b],['#k3',d]].forEach(([s,v])=>{$(s).style.opacity=v;$(s).style.transform='translateY('+((1-eo(v))*30)+'px)';});
 $('#cnt').textContent=(54.2*eo(n)).toFixed(1);
 $('#kz').style.opacity=z; $('#kz').style.transform='rotate(-2deg) scale('+(0.92+0.08*eb(z))+')';
};"""},
    "5": {"dur": 5, "still_t": 4.8, "js": """
window.setT=function(t){
 const a=c((t-0.3)/1.0), b=c((t-0.9)/1.0), d=c((t-1.5)/1.0);
 $('#b1').style.width=(97*eo(a))+'%'; $('#b2').style.width=(80*eo(b))+'%'; $('#b3').style.width=(40*eo(d))+'%';
};"""},
}

CAPTION = """"귀찮아서 묵혀 둔
병원 영수증 있으세요?"

3년 동안 안 찾아간
실손보험금이
최대 1조원이래요

청구 기한은 진료일부터 3년
2023년 12월 진료분은
이번 달부터 끝나요

찾아 주는 기능은
내년 1분기 계획이라
그 앞의 것은 직접 챙겨요

카드 앱에서 병원 결제 찾고
오래된 것부터 보내세요
부모님 것도 함께요

#실손보험 #실손24
#보험금청구 #병원비
#보험비밀노트"""
