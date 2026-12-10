# 캐러셀 c19 · 집 돈 노트 ① "이사 나온 전셋집, 보증보험료는 돌려받으셨나요" 전세가 일찍 끝나면 남은 기간 보험료 환급
# 배정: week-2026-12-07.json carousels 2번(자동 선택, 금요일 배정). c18 마지막 장에서 예고한 주제
# 커뮤니티 키워드: "보증보험료는 한 번 내면 끝인 줄", "만기 전에 이사 나왔는데 보증보험 해지 안 했어요"
#   (비즈니스워치 [보푸라기] 2026.12.5 '전세계약 일찍 끝났다면 이 보험료 꼭 환급받으세요', 금감원이 짚은 '가입 때 한 번 내는 비용으로 인식',
#    블로그·안전집 Q&A '중도해지 보증료 환급' 글 다수, 여성시대 카페 전세보증 이행 후기 댓글 말투, 2026.12.11 조사)
# 구조 실험: 직전 3편(c16 판정표, c17 달력, c18 월급명세서 해부)과 다르게 '타임라인 계산' 전개.
#   2장에서 2년 계약 막대를 보여 주고 이사한 날 뒤쪽을 돈으로 바꾼 뒤, 3~8장에서 왜 놓치는지·내 건 어느 쪽인지·신청 순서로 풀기
# 공식·교차 출처:
#  - 금융감독원 보도자료 2026.11.30(KDI 경제정보센터 2026.12.1 게재): 12월부터 상품설명서·연 1회 이상 계약 현황 안내문에 환급 사유·절차 안내,
#      협약사 동의를 받아 계약자 정보 정기 대조, 이미 끝난 계약도 환급 가능, 환급을 받으려면 조기 종료 사실을 알려야 함, 보증보험은 피보험자(채권자) 확인서 필요
#  - 비즈니스워치 2026.12.5: 보증금 4억원·2년 보험료 160만원 예시, 1년 만에 끝나면 약 80만원, 자동 환급 아님, 남은 기간 일할 계산,
#      이미 보장받은 기간은 환급 없음, 금액·서류는 상품·약관마다 다름, 신용보험은 세입자가 계약자이자 피보험자라 확인서 불필요
#  - 헤럴드경제 2026.11.30, 시사경제(sateconomy) 2026.11.30: 연평균 보험료 약 81만원, 160만원 → 약 80만원 예시,
#      전세 신용보험 중도해지율 4.8%(2022년~2026년 8월), 사내대출·사택 협약 회사 2,200곳 이상, 홈페이지·앱·고객센터 신청
#  - 서울시 주거포털 전세보증금 반환보증 안내(공공 보증기관 기준): 신규 계약은 잔금일과 전입신고일 중 늦은 날부터 계약기간 1/2 지나기 전까지,
#      보증료 = 보증금액 × 보증료율 × 기간/365, 정산 사유가 생기면 보증료 계산 기간은 시작일부터 정산 사유 발생일까지,
#      사회배려계층 할인 60%·40%, 전자계약 3% 할인
#  - KB Think 2026.5.11: 계약기간 절반이 지나기 전 가입(1/2 기한 교차 확인)
# 넣지 않은 것: 빌라 한도 공시가격 126%(정부가 담보인정비율 하향을 추진 중이라 지금 기준을 두 곳에서 다시 확인하지 못함), 보험사 이름·전화번호
from kit import bino
from covers import cover, layout_for

SERIES = "보험회사 몰래 적어둔 노트"
LABEL = "집 돈 노트 ①"
TOPIC = "전세 계약이 일찍 끝나면 보증보험료 남은 기간 일할 환급·자동 아님·4억 2년 160만원이면 1년 뒤 약 80만원·연평균 81만원·신용보험과 보증보험 구분(확인서)·이미 끝난 계약도 신청·사내대출 사택·새 전셋집 가입 기한 1/2"
SOURCES = ["https://eiec.kdi.re.kr/policy/materialView.do?num=290405 (금융감독원 보도자료 2026.11.30, KDI 경제정보센터)",
           "https://news.bizwatch.co.kr/article/finance/2026/12/01/0024 (비즈니스워치 2026.12.5 보푸라기)",
           "https://mbiz.heraldcorp.com/article/10953912 (헤럴드경제 2026.11.30)",
           "https://sateconomy.co.kr/news/view/1065613259193996 (시사경제 2026.11.30)",
           "https://housing.seoul.go.kr/site/main/content/sh01_060400 (서울시 주거포털 전세보증금 반환보증 안내)",
           "https://kbthink.com/realestate/basics/blog/260511.html (KB Think 2026.5.11)",
           "https://m.cafe.daum.net/subdued20club/LxCT/335548 (카페 전세보증 후기, 말투 참고)"]

STY = """<style>
.tl{margin-top:26px;position:relative}
.tl .cap{display:flex;justify-content:space-between;font-size:24px;color:#9E9E9E;font-weight:700;margin-bottom:10px}
.tl .bar{display:grid;grid-template-columns:repeat(24,1fr);gap:5px;height:96px}
.tl .bar i{display:block;border-radius:6px;background:#3A3A3A}
.tl .bar i.used{background:#6B6B6B}
.tl .bar i.back{background:#2A2A2A;border:2px dashed #555}
.tl .pinm{position:absolute;top:28px;bottom:-18px;width:6px;background:#FF6B6B;left:calc(50% - 3px);border-radius:3px}
.tl .pinm b{position:absolute;top:-46px;left:50%;transform:translateX(-50%);white-space:nowrap;font-size:26px;color:#FF6B6B;font-weight:900}
.tl .lab{display:grid;grid-template-columns:1fr 1fr;margin-top:30px;text-align:center}
.tl .lab div{font-size:28px;font-weight:800;line-height:1.35}
.tl .lab span{display:block;font-size:24px;color:#9E9E9E;font-weight:600}
.big{font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:150px;line-height:1;color:#FFE45C;letter-spacing:-.03em}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:24px}
.cmp .box{padding:30px 30px}
.cmp .hd{font-size:38px;font-weight:900;line-height:1.25}
.cmp .sm{font-size:24px;color:#9E9E9E;font-weight:700;margin-top:4px}
.cmp dl{margin-top:16px}
.cmp dt{font-size:25px;color:#8C8C8C;font-weight:700;margin-top:18px}
.cmp dd{font-size:32px;color:#fff;font-weight:700;line-height:1.35;margin-top:2px}
.case{display:flex;gap:20px;align-items:flex-start;padding:26px 30px}
.case .ic{flex:none;font-family:Kkakdugi,Paperlogy;font-weight:700;font-size:30px;width:84px;height:56px;border-radius:14px;display:flex;align-items:center;justify-content:center}
.case h3{font-size:36px;font-weight:800;color:#fff;line-height:1.3}
.case p{font-size:29px;color:#BDBDBD;line-height:1.45;margin-top:4px}
</style>"""

S = []
# 1 표지 (A2 사진 위 + 제목 아래, 질문형)
S.append(cover(layout_for(19),
               "이사 나온 전셋집,<br>보증보험료는<br><span class=\"y\">돌려받으셨나요?</span>",
               chip="만기 전에 이사한 세입자라면",
               sub="한 번 내면 끝인 줄 알았던 돈, 남은 기간만큼은 내 몫이에요",
               photo="photos/housing/pixabay_2481718.jpg", accent="y"))

# 2 타임라인 계산 (움직이는 장)
cells = "".join(f'<i class="{"used" if k < 12 else "back"}"></i>' for k in range(24))
S.append(STY + f"""
 <h2 style="margin-top:22px">2년 치 내고 1년 살았다면<br>뒤쪽 1년은 <span class="y">돌려받는 돈</span></h2>
 <p style="font-size:27px;color:#BDBDBD;margin-top:14px">예시: 보증금 4억원, 2년 계약, 보험료 160만원을 한 번에 낸 경우</p>
 <div class="tl">
  <div class="cap"><span>입주</span><span>원래 만기 24개월</span></div>
  <div class="bar" id="bar">{cells}</div>
  <div class="pinm" id="pin"><b>12개월째 이사</b></div>
  <div class="lab"><div>산 기간<span>이미 보장받아서 환급 없음</span></div><div class="y">남은 기간<span>일할 계산해서 환급</span></div></div>
 </div>
 <div style="display:flex;align-items:flex-end;gap:16px;margin-top:34px">
  <div class="big" id="cnt">800,000</div><div style="font-size:44px;font-weight:900;color:#FFE45C;padding-bottom:14px">원쯤</div>
 </div>
 <div class="box" style="margin-top:24px;padding:22px 30px;border-color:#FF6B6B" id="warn">
  <p style="font-size:31px;color:#fff;font-weight:800">그런데 이 돈, <span class="r">알아서 안 돌아와요</span></p>
  <p style="font-size:27px;color:#C8C8C8;line-height:1.5;margin-top:6px">전세가 일찍 끝난 걸 보험 든 곳이 모르면 그대로 남아요. 내가 먼저 알려야 환급 절차가 시작돼요.</p>
 </div>
 <div class="stat" style="margin-top:18px">
  <div class="box" style="padding:16px 10px"><div class="k">6개월 살고 이사</div><div class="v" style="font-size:50px">약 120만원</div></div>
  <div class="box" style="padding:16px 10px"><div class="k">1년 6개월 살고 이사</div><div class="v" style="font-size:50px">약 40만원</div></div>
 </div>
 <div class="src">출처: 금융감독원(2026.11.30), 비즈니스워치(2026.12.5), 헤럴드경제(2026.11.30). 같은 예시를 남은 기간으로 나눈 금액이에요. 실제 환급액과 계산은 상품·약관마다 달라요.</div>""")

# 3 왜 놓치나 (비노 쉿)
S.append(STY + f"""
 {bino('shh', 170, 'position:absolute;right:56px;top:128px;transform:rotate(5deg)')}
 <h2 style="margin-top:22px;margin-right:180px">이사 나간 사람 대부분이<br><span class="y">그냥 두는 이유</span></h2>
 <div class="rows" style="margin-top:36px;gap:28px">
  <div class="row"><span class="num">1</span><div><h3>가입할 때 한 번 내는 비용인 줄 알았어요</h3><p>보증금 지키려고 낸 돈이라 끝나면 사라지는 돈으로 생각하기 쉬워요. 금감원도 이 인식을 짚었어요</p></div></div>
  <div class="row"><span class="num">2</span><div><h3>설명서에 환급 안내가 흐릿했어요</h3><p>금감원이 설명서에서 환급 절차가 잘 안 보였다고 짚었어요. 이번 달부터 설명서와 안내문에 적기로 했어요</p></div></div>
  <div class="row"><span class="num">3</span><div><h3>보험 든 곳은 내가 이사한 걸 몰라요</h3><p>집주인에게 보증금 받고 나가도 그 소식이 자동으로 가지 않아요</p></div></div>
 </div>
 <div class="stat" style="margin-top:40px">
  <div class="box" style="border-color:#FFE45C"><div class="k">세입자 전세 신용보험<br>한 건 연평균 보험료</div><div class="v y">약 81만원</div></div>
  <div class="box"><div class="k">2022년~2026년 8월<br>중간에 끝난 비율</div><div class="v">4.8%</div><div class="d">100건 중 약 5건</div></div>
 </div>
 <div class="src">출처: 금융감독원(2026.11.30), 헤럴드경제·시사경제(2026.11.30). 중간에 끝난 계약이 모두 환급을 놓쳤다는 뜻은 아니에요.</div>""")

# 4 내 건 어느 쪽 (비교)
S.append(STY + """
 <p style="font-size:26px;color:#9E9E9E;font-weight:800;margin-top:22px">상품 이름보다 증권의 이 두 칸</p>
 <h2 style="margin-top:8px">계약자가 <span class="y">나</span>인가요<br><span class="b">집주인</span>인가요</h2>
 <div class="cmp">
  <div class="box" style="border-color:#FFE45C">
   <div class="hd y">내가 계약자</div><div class="sm">세입자가 직접 든 신용보험 구조</div>
   <dl><dt>계약자 · 피보험자</dt><dd>둘 다 나</dd>
   <dt>환급 신청</dt><dd>내가 바로</dd>
   <dt>상대방 확인서</dt><dd>필요 없어요</dd></dl>
  </div>
  <div class="box" style="border-color:#7FB2FF">
   <div class="hd b">집주인이 계약자</div><div class="sm">집주인이 든 보증보험 구조</div>
   <dl><dt>계약자 · 피보험자</dt><dd>집주인 · 세입자</dd>
   <dt>환급 신청</dt><dd>계약자인 집주인</dd>
   <dt>상대방 확인서</dt><dd>세입자 확인서 필요</dd></dl>
  </div>
 </div>
 <div class="box" style="margin-top:22px;padding:22px 30px">
  <p style="font-size:30px;color:#fff;font-weight:800">공공 보증기관 반환보증이라면</p>
  <p style="font-size:27px;color:#C8C8C8;line-height:1.5;margin-top:6px">보증료를 시작일부터 정산 사유가 생긴 날까지로 다시 셈해요. 그래서 해지 신청을 해야 정산이 돼요.</p>
 </div>
 <p style="font-size:28px;color:#BDBDBD;margin-top:22px;line-height:1.45">집주인이 계약자인데 환급 서류를 부탁받았다면, 확인서 한 장이 그쪽 돈을 찾아 주는 셈이에요.</p>
 <div class="src">출처: 금융감독원(2026.11.30), 비즈니스워치(2026.12.5), 서울시 주거포털 전세보증금 반환보증 안내. 이름은 같아도 구조가 다를 수 있어요.</div>""")

# 5 나도 해당되나
S.append(STY + """
 <h2 style="margin-top:22px">이런 적 있으면<br><span class="y">한 번 찾아보세요</span></h2>
 <div class="qa" style="gap:14px;margin-top:28px">
  <div class="box case"><span class="ic" style="background:#FFE45C;color:#121212">해당</span><div><h3>만기 전에 이사했어요</h3><p>집주인과 합의해서 일찍 나왔거나, 새집으로 먼저 옮긴 경우</p></div></div>
  <div class="box case"><span class="ic" style="background:#FFE45C;color:#121212">해당</span><div><h3>이미 끝나 버린 계약이에요</h3><p>보증보험 기간이 다 지나 버렸어도 신청할 수 있어요</p></div></div>
  <div class="box case"><span class="ic" style="background:#FFE45C;color:#121212">해당</span><div><h3>회사 사택에서 나왔거나 사내대출을 갚았어요</h3><p>회사가 보험 든 곳에 알리지 않으면 환급이 빠질 수 있어요. 2,200곳 넘는 협약 회사와 정보를 맞춰 보기로 했어요</p></div></div>
  <div class="box case"><span class="ic" style="background:#3A3A3A;color:#BDBDBD">아님</span><div><h3>만기까지 다 살고 나왔어요</h3><p>남은 기간이 없으니 돌려받을 보험료도 없어요</p></div></div>
 </div>
 <div class="note" style="margin-top:34px;font-size:31px;padding:22px 30px;margin-right:70px">애매하면 가입한 곳에 한 줄로 물어보세요. 제 계약, 조기 종료 환급 대상인가요?</div>
 <div class="src">출처: 금융감독원(2026.11.30), 헤럴드경제·시사경제(2026.11.30). 사택·사내대출 보험은 회사와 보험 든 곳이 맺은 협약에 따라 달라요.</div>""")

# 6 지금 할 순서
S.append(STY + """
 <h2 style="margin-top:22px">찾는 순서<br><span class="y">오늘 바로 해 보세요</span></h2>
 <div class="rows" style="margin-top:30px;gap:18px">
  <div class="row"><span class="num">1</span><div><h3>어디서 들었는지 찾기</h3><p>가입 때 받은 문자·이메일·증권을 찾아보세요. 전세대출과 같이 들었다면 대출받은 곳에 물어봐도 돼요</p></div></div>
  <div class="row"><span class="num">2</span><div><h3>계약자 칸 확인</h3><p>내가 계약자면 내가 신청하고, 집주인이면 집주인에게 알려요</p></div></div>
  <div class="row"><span class="num">3</span><div><h3>계약이 끝난 날 정리</h3><p>집주인에게 보증금 돌려받은 날, 이사한 날을 적어 두세요. 어떤 서류를 내야 하는지는 가입한 곳에 먼저 물어보세요</p></div></div>
  <div class="row"><span class="num">4</span><div><h3>홈페이지·앱·고객센터로 신청</h3><p>조기 종료 사실을 알리고 남은 기간 보험료 환급을 요청해요</p></div></div>
  <div class="row"><span class="num">5</span><div><h3>환급액 확인</h3><p>산 기간을 뺀 나머지가 맞는지 날짜로 계산해 보세요</p></div></div>
 </div>
 <div class="note" style="margin-top:30px;font-size:31px;padding:20px 30px;margin-right:80px">이사 나갈 때 할 일 목록에 한 줄 더: 보증보험 해지·환급 신청</div>
 <div class="src">출처: 금융감독원(2026.11.30), 비즈니스워치(2026.12.5). 필요한 서류는 상품마다 달라요.</div>""")

# 7 Q&A
S.append(STY + """
 <h2 style="margin-top:22px">많이 헷갈려 하는<br><span class="y">질문 4개</span></h2>
 <div class="qa" style="gap:14px">
  <div class="box"><div class="q">환급액은 어떻게 계산하나요?</div><div class="a">계약이 끝난 날을 기준으로 남은 기간을 일 단위로 나눠 셈해요. 정확한 금액은 상품과 약관에 따라 달라요.</div></div>
  <div class="box"><div class="q">낸 돈 전부 돌려받나요?</div><div class="a">아니요. 이미 보장받은 기간 몫은 빠지고, 남은 기간 몫만 돌아와요.</div></div>
  <div class="box"><div class="q">계약자가 집주인이면 저는 할 게 없나요?</div><div class="a">집주인이 환급을 받으려면 피보험자인 세입자의 확인서가 필요해요. 부탁이 오면 도와주시면 돼요.</div></div>
  <div class="box"><div class="q">이번 달부터 뭐가 달라졌나요?</div><div class="a">새로 드는 분은 설명서에, 이미 든 분은 1년에 한 번 이상 오는 안내문에 환급 사유와 절차가 적혀요.</div></div>
 </div>
 <div class="src">출처: 금융감독원(2026.11.30), 비즈니스워치(2026.12.5), 헤럴드경제(2026.11.30)</div>""")

# 8 새 전셋집 들어갈 때 + 다음 편
S.append(STY + """
 <p style="font-size:26px;color:#9E9E9E;font-weight:800;margin-top:22px">돌려받았으면 이제 새집 차례</p>
 <h2 style="margin-top:8px">새 전셋집 보증은<br><span class="r">계약기간 절반</span> 지나면 늦어요</h2>
 <div class="box" style="margin-top:26px;padding:24px 30px;border-color:#FF6B6B">
  <p style="font-size:30px;color:#fff;font-weight:800">가입 기한 (공공 보증기관 기준)</p>
  <p style="font-size:28px;color:#C8C8C8;line-height:1.5;margin-top:6px">잔금 낸 날과 전입신고 한 날 중 늦은 날부터 계약기간의 1/2이 지나기 전까지예요. 2년 계약이면 1년 안이에요.</p>
 </div>
 <div class="box" style="margin-top:18px;padding:24px 30px">
  <p style="font-size:30px;color:#fff;font-weight:800">보증료는 이렇게 셈해요</p>
  <p style="font-size:30px;color:#FFE45C;font-weight:800;margin-top:8px">보증금 × 보증료율 × 기간 ÷ 365</p>
  <p style="font-size:26px;color:#C8C8C8;line-height:1.5;margin-top:6px">요율은 보증금 크기, 아파트인지, 집에 걸린 빚 비율에 따라 달라요.</p>
 </div>
 <div class="stat" style="margin-top:18px">
  <div class="box"><div class="k">저소득·한부모 등</div><div class="v y" style="font-size:66px">60%</div><div class="d">보증료 할인</div></div>
  <div class="box"><div class="k">신혼·다자녀 등</div><div class="v y" style="font-size:66px">40%</div><div class="d">보증료 할인</div></div>
  <div class="box"><div class="k">전자계약으로 계약</div><div class="v y" style="font-size:66px">3%</div><div class="d">보증료 할인</div></div>
 </div>
 <p style="font-size:26px;color:#BDBDBD;margin-top:14px">할인은 겹쳐 받을 수 없고, 대상 조건은 가입 전에 꼭 확인하세요.</p>
 <div class="src">출처: 서울시 주거포털 전세보증금 반환보증 안내, KB Think(2026.5.11). 보증기관마다 기준이 달라요.</div>""")

# 9 마무리
S.append("""
 <h2 style="margin-top:36px">보증금 받고 나왔으면<br><span class="y">보증보험료도</span> 챙겨서 나와요</h2>
 <p class="lead" style="margin-top:16px">이미 끝난 계약도 신청할 수 있어요.</p>
 <div class="note" style="margin-top:36px;padding:34px 40px 38px;margin-right:60px">
  <div style="font-size:32px;margin-bottom:10px">이사 나온 날 확인할 것</div>
  <div class="ck" style="font-size:48px"><span>보증보험 어디서 들었나</span><span>계약자가 나인지 집주인인지</span><span>계약 끝난 날짜 적어 두기</span><span>조기 종료 알리고 환급 신청</span><span>새집 보증 기한 1/2 확인</span></div>
 </div>
 <p style="font-size:30px;margin-top:36px;color:#BDBDBD">최근 이사한 친구·자녀에게 보내 주세요</p>
 <p style="font-size:30px;margin-top:14px;color:#BDBDBD">주제별 보험·돈 노트 더 보기 <b class="y" style="font-size:38px;font-weight:900">insusecretnote.com</b></p>
 <div class="src">일반 정보예요. 실제 환급액과 서류는 가입한 상품의 약관과 가입한 곳 안내를 따라요.</div>""")

SLIDES = S

MOTION = {
    "2": {"dur": 5, "still_t": 4.8, "js": """
window.setT=function(t){
 const cells=document.querySelectorAll('#bar i');
 cells.forEach((e,k)=>{
  if(k<12){const a=c((t-0.2-k*0.06)/0.15);e.style.opacity=0.25+0.75*a;}
  else{const a=c((t-1.6-(k-12)*0.08)/0.2);e.style.background=a>0.5?'#FFE45C':'#2A2A2A';e.style.borderColor=a>0.5?'#FFE45C':'#555';e.style.transform='scaleY('+(0.7+0.3*eb(a))+')';}
 });
 const p=$('#pin');const pa=c((t-1.0)/0.4);p.style.opacity=pa;p.style.transform='translateY('+(-20*(1-eo(pa)))+'px)';
 const n=Math.round(800000*eo(c((t-1.6)/1.4))/1000)*1000;$('#cnt').textContent=n.toLocaleString('ko-KR');
 const w=$('#warn');const wa=c((t-3.4)/0.5);w.style.opacity=0.1+0.9*wa;w.style.transform='translateY('+(20*(1-eo(wa)))+'px)';
};"""},
}

CAPTION = """보증보험료는
한 번 내면 끝인 줄 알았죠

전세가 만기 전에 끝나면
남은 기간 보험료는
돌려받을 수 있어요

2년 치 160만원 내고
1년 만에 이사했다면
약 80만원이에요

다만 자동으로 안 와요
보험 든 곳에 먼저
알려야 시작돼요

이미 끝난 계약도
신청할 수 있어요

최근 이사한 가족·친구에게
보내 주세요

#전세보증보험 #보증보험료환급
#전세이사 #이사체크리스트
#보험비밀노트"""
