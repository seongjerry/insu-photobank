# 캐러셀 c17 · 직장인 돈 노트 ① "작년에 토해냈다면" 연말정산 미리보기 12월 18일 마감과 12월 31일 전에 할 일
# 배정: 이번 주 plan 없음(12/7 07시 기준 week-2026-12-07 미생성). 직접 선정. 지난주 plan 캐러셀 예비 6번(연말정산 미리보기)과 같은 갈래
# 커뮤니티 키워드: "연말정산 토해냈다", "13월의 월급이 세금폭탄", "미리보기 해 봤더니 추가 납부"
#   (월부 커뮤니티 연말정산 글, SBS Biz 2025.12.12 '몰라서 매년 토해냈다' 제목, 블로그·위키독스 '내년 2월에 토해내는' 글 다수, 2026.12.7 조사)
# 후보 점수(RESEARCH.md 1장 다섯 질문, 10점 만점)
#   1) 연말정산 미리보기 12/18 마감 + 12/31 전에 할 일 9점 (돈 2, 지금 많이 묻는 2, 직장인 동료·배우자 2, 국세청 자료 2, 깊이 1) → 선택
#   2) 보일러·수도계량기 동파 수리비 누가 내나 (아직 안 써 본 영역: 겨울 집 수리비) 7점. 서울시 계량기 비용 부담 기준이 2022년 자료라 현재 적용 재확인 필요해 보류
#   3) 스키장 충돌 사고 배상과 보험 (아직 안 써 본 영역: 여행·레저) 6점. 공식 숫자 부족
# 구조 실험: 직전 3편(두 갈래·순서·판정표)과 다르게 '달력' 전개. 12월 18일 / 12월 31일 / 내년 1월 세 날짜로 장을 나눔
# 공식·교차 출처:
#  - 정책브리핑(국세청) 2026.10.23 연말정산 미리보기: 10.28~12.18, 4단계, 홈택스 경로, 1~9월 카드 사용액, 예상세액은 확정 아님,
#      카드사 미제출분은 2027년 1월 간소화에서 제공, 성년 자녀 자료 제공 동의, 카드 기본공제 한도(자녀 수별), 교육비 소득요건 폐지,
#      9세 미만·초2 이하 예체능 학원, 고향사랑기부금 10만 초과~20만 이하 40%, 월세 맞벌이 확대·3자녀 면적 완화
#  - 세정일보 2026.10.28: 위 내용 교차 확인 + 신용 15%·체크 현금 30%·대중교통 전통시장 40%, 월세 배우자 다른 시군구, 100㎡, 2008.1.1 이후 출생 미성년 자녀 부모 신청
#  - KB Think 2026.11.19 미리보기 가이드: 총급여 25% 초과분부터 카드 공제, 12월 31일 이전 납입·기부(연금저축·IRP, 주택마련저축, 고향사랑기부금)
#  - KB Think 2026.11.20 보험료 세액공제: 보장성 100만원 한도 13.2%(최대 13만2천원), 장애인전용 별도 100만원 16.5%, 기본공제 대상자 요건(60세 이상·20세 이하·소득 100만원 이하), 의료비 총급여 3% 초과·실손보험금 받은 금액 제외
#  - 뱅크샐러드 보장성 보험 세액공제(최대 12만원, 12%) 교차 확인
#  - SBS Biz 2025.12.12, 토스피드 2025.11.26: 연금저축 600만원·IRP 합산 900만원, 5,500만원 이하 16.5%·초과 13.2%, 최대 148만5천원·118만8천원
from kit import bino
from covers import cover, layout_for

SERIES = "보험회사 몰래 적어둔 노트"
LABEL = "직장인 돈 노트 ①"
TOPIC = "연말정산 미리보기 12월 18일 마감·4단계·카드 25% 문턱과 자녀 수별 한도·올해 바뀐 공제(교육비 소득요건 폐지·예체능 학원·월세·고향사랑 40%)·12월 31일 전 납입(연금저축 IRP 900만원)·보장성 보험료 100만원 12%·실손 받은 의료비 제외"
SOURCES = ["https://www.korea.kr/briefing/policyBriefingView.do?newsId=148974171 (정책브리핑 국세청 연말정산 미리보기 2026.10.23)",
           "https://www.taxtimes.co.kr/news/article.html?no=277497 (세정일보 2026.10.28)",
           "https://kbthink.com/tax/guide/hometax-yearend-preview.html (KB Think 2026.11.19)",
           "https://kbthink.com/year-end-tax/insurance-premium.html (KB Think 2026.11.20 보험료 세액공제)",
           "https://www.banksalad.com/articles/보험료-세액공제-연금저축-연말정산-세액공제-한도 (뱅크샐러드 보장성 보험 세액공제)",
           "https://biz.sbs.co.kr/amp/article/20000278202 (SBS Biz 2025.12.12 연금저축·IRP)",
           "https://toss.im/tossfeed/article/money-skills-5 (토스피드 2025.11.26 연금계좌)",
           "https://weolbu.com/community/3644790 (월부 커뮤니티, 말투 참고)"]

STY = """<style>
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:6px;margin-top:22px;text-align:center}
.cal .h{font-size:24px;color:#8C8C8C;font-weight:700;padding:4px 0}
.cal .d{position:relative;font-family:Kkakdugi,Paperlogy;font-size:36px;color:#BDBDBD;height:62px;line-height:62px}
.cal .d.sun{color:#FF8A8A}
.cal .ring{position:absolute;left:50%;top:50%;width:70px;height:70px;margin:-35px 0 0 -35px;border-radius:50%;border:5px solid}
.when{display:flex;gap:22px;align-items:flex-start;padding:22px 28px}
.when .dt{flex:none;width:150px;text-align:center;border-radius:16px;padding:10px 0;font-weight:900;font-size:30px;line-height:1.2;color:#121212}
.when h3{font-size:33px;font-weight:800;color:#fff;line-height:1.3}
.when p{font-size:27px;color:#BDBDBD;line-height:1.45;margin-top:4px}
.chg{padding:16px 28px}
.chg .k{font-size:26px;color:#FFE45C;font-weight:800}
.chg h3{font-size:33px;font-weight:800;color:#fff;line-height:1.3;margin-top:4px}
.chg p{font-size:26px;color:#BDBDBD;line-height:1.45;margin-top:4px}
</style>"""

DAYS = [None, None] + list(range(1, 32))  # 2026년 12월 1일은 화요일
def calendar():
    cells = "".join(f'<div class="h">{w}</div>' for w in "일월화수목금토")
    for i, d in enumerate(DAYS):
        if d is None:
            cells += '<div class="d"></div>'; continue
        ring = ""
        if d == 18: ring = '<span class="ring" id="r18" style="border-color:#FF6B6B"></span>'
        if d == 31: ring = '<span class="ring" id="r31" style="border-color:#FFE45C"></span>'
        col = "#fff" if d in (18, 31) else ""
        cells += f'<div class="d{" sun" if i % 7 == 0 else ""}" style="{"color:"+col+";font-weight:900" if col else ""}">{d}{ring}</div>'
    return f'<div class="cal">{cells}</div>'

S = []
# 1 표지 (A1 사진 전면 + 하단 제목)
S.append(cover(layout_for(17),
               "작년에 <span class=\"y\">토해냈다면</span><br>12월 18일 전에<br>이것부터",
               chip="연말정산 미리보기 닫히는 날",
               photo="photos/documents/pixabay_1044173.jpg", accent="y"))

# 2 달력 (움직이는 장)
S.append(STY + f"""
 <h2 style="margin-top:24px">연말정산은 1월이 아니라<br><span class="y">12월</span>에 갈려요</h2>
 <p class="lead" style="margin-top:12px;font-size:33px">2026년 12월, 동그라미 친 두 날이 중요해요.</p>
 {calendar()}
 <div style="display:flex;flex-direction:column;gap:12px;margin-top:20px">
  <div class="box when"><span class="dt" style="background:#FF6B6B">12월 18일<br>금</span><div><h3>홈택스 미리보기 닫힘</h3><p>올해 예상 환급·추가 납부를 미리 계산해 볼 수 있는 마지막 날</p></div></div>
  <div class="box when"><span class="dt" style="background:#FFE45C">12월 31일<br>목</span><div><h3>올해 숫자가 정해지는 날</h3><p>카드 결제, 연금저축·IRP 납입, 기부는 이날까지만 올해 몫</p></div></div>
  <div class="box when"><span class="dt" style="background:#7FB2FF">내년<br>1월</span><div><h3>간소화 서비스 열림</h3><p>이때는 이미 쓴 돈을 모으기만 해요. 바꿀 수 있는 건 거의 없어요</p></div></div>
 </div>
 <div class="src">출처: 국세청 정책브리핑(2026.10.23), 세정일보(2026.10.28), KB Think(2026.11.19)</div>""")

# 3 미리보기 4단계
S.append(f"""
 <h2 style="margin-top:28px">미리보기, <span class="y">10분</span>이면 끝나는<br>4단계</h2>
 <p class="lead" style="margin-top:12px;font-size:33px">홈택스 → 장려금·연말정산·기부금 → 편리한 연말정산 → <b>연말정산 미리보기</b></p>
 <div class="rows" style="margin-top:22px;gap:14px">
  <div class="row"><span class="num">1</span><div><h3>예상 총급여 입력</h3><p>작년 지급명세서를 불러오고 올해 월급과 이미 뗀 세금을 넣어요</p></div></div>
  <div class="row"><span class="num">2</span><div><h3>카드 사용액 확인</h3><p>1~9월 쓴 금액은 자동으로 떠요. 10~12월 쓸 돈만 예상해서 넣어요</p></div></div>
  <div class="row"><span class="num">3</span><div><h3>공제 항목 고치기</h3><p>보험료, 의료비, 교육비, 주택자금처럼 올해 쓴 돈을 채워요</p></div></div>
  <div class="row"><span class="num">4</span><div><h3>예상세액 보기</h3><p>돌려받는지 더 내는지, 최근 3년 공제 변화까지 한 화면에</p></div></div>
 </div>
 <div class="box" style="margin-top:22px;padding:20px 30px">
  <p style="font-size:31px;color:#fff;font-weight:800">결과 화면에서 볼 수 있는 것</p>
  <p style="font-size:28px;color:#C8C8C8;line-height:1.55;margin-top:6px">예상 환급액 또는 추가 납부액, 카드를 더 쓰거나 덜 썼을 때 공제 효과, 공제 항목별 절세 정보</p>
 </div>
 <div class="note" style="margin-top:20px;font-size:31px;padding:20px 30px;margin-right:80px">'추가 납부'가 뜨면 12월 31일 전에 바꿀 수 있는 칸부터 봐요.</div>
 <div class="src">출처: 국세청 정책브리핑(2026.10.23). 예상세액은 확정 금액이 아니고 실제 소득·지출에 따라 달라져요.</div>""")

# 4 카드 25% 문턱 + 올해 한도
S.append(f"""
 <h2 style="margin-top:24px">카드는 <span class="y">월급의 25%</span>를<br>넘긴 뒤부터 계산돼요</h2>
 <p class="lead" style="margin-top:12px;font-size:32px">총급여 5천만원이면 1,250만원까지는 공제가 0원이에요. 넘긴 뒤에 쓰는 돈만 아래 비율로 빠져요.</p>
 <div class="stat" style="margin-top:22px">
  <div class="box"><div class="k">신용카드</div><div class="v">15%</div></div>
  <div class="box" style="border-color:#FFE45C"><div class="k">체크·현금영수증</div><div class="v y">30%</div></div>
  <div class="box"><div class="k">대중교통·전통시장</div><div class="v b">40%</div></div>
 </div>
 <table style="margin-top:24px;font-size:29px">
  <thead><tr><th style="width:36%">올해 기본 한도</th><th>총급여 7천만원 이하</th><th>초과</th></tr></thead>
  <tbody>
   <tr><th style="color:#fff;font-weight:700">자녀 없음</th><td>300만원</td><td>250만원</td></tr>
   <tr><th style="color:#fff;font-weight:700">자녀 1명</th><td><b class="y">350만원</b></td><td>275만원</td></tr>
   <tr><th style="color:#fff;font-weight:700">자녀 2명 이상</th><td><b class="y">400만원</b></td><td>300만원</td></tr>
  </tbody>
 </table>
 <p style="font-size:27px;color:#BDBDBD;margin-top:14px">전통시장·대중교통 등은 별도 추가 한도(300만원 / 200만원)가 있어요. 자녀 수별 한도는 올해 새로 생겼어요.</p>
 <div class="box" style="margin-top:22px;padding:22px 30px;border-color:#FFE45C">
  <p style="font-size:30px;color:#fff;font-weight:800">한도를 넘으면 신용카드부터 빠져요</p>
  <p style="font-size:27px;color:#C8C8C8;line-height:1.5;margin-top:6px">한도를 넘긴 금액은 공제율이 낮은 신용카드 사용분부터 제외해요. 그래서 문턱을 넘긴 뒤엔 체크카드·현금영수증이 유리해요.</p>
 </div>
 <div class="src">출처: 국세청 정책브리핑(2026.10.23), 세정일보(2026.10.28), KB Think(2026.11.19)</div>""")

# 5 올해 바뀐 공제
S.append(STY + """
 <h2 style="margin-top:20px">작년엔 안 됐는데<br><span class="y">올해부터 되는 것</span></h2>
 <div style="display:flex;flex-direction:column;gap:10px;margin-top:18px">
  <div class="box chg"><div class="k">교육비</div><h3>알바하는 대학생 자녀 등록금</h3><p>자녀 소득 요건이 없어졌어요. 소득금액이 100만원을 넘어도 부모가 교육비 공제를 받아요</p></div>
  <div class="box chg"><div class="k">교육비</div><h3>9세 미만·초등 2학년 이하 예체능 학원</h3><p>태권도, 피아노, 미술 같은 예능학원·체육시설 수강료도 들어가요</p></div>
  <div class="box chg"><div class="k">월세</div><h3>따로 사는 부부도 월세 공제</h3><p>무주택 세대주의 배우자(총급여 8천만원 이하)가 다른 시·군·구에 살아도 돼요. 부부 합산 연 1천만원까지. 3자녀 이상은 전용 100㎡ 이하까지</p></div>
  <div class="box chg"><div class="k">고향사랑기부금</div><h3>10만원 넘는 부분도 더 돌려받아요</h3><p>10만원 초과~20만원 이하 구간 공제율이 40%로 올랐어요</p></div>
  <div class="box chg"><div class="k">신설 · 투자</div><h3>국민성장 집합투자증권 전용 저축</h3><p>전용 계좌로 3년 이상 투자하면 소득공제가 새로 생겼어요. 3년 전에 팔거나 환매하면 공제받은 세금을 다시 내요</p></div>
 </div>
 <div class="src">출처: 국세청 정책브리핑(2026.10.23), 세정일보(2026.10.28). 2026년 귀속 연말정산 기준이에요.</div>""")

# 6 12월 31일 전에 넣어야 올해 몫
S.append(f"""
 <h2 style="margin-top:24px"><span class="y">12월 31일</span>이 지나면<br>내년 몫이 되는 것</h2>
 <div class="box" style="margin-top:26px;padding:28px 32px;border-color:#FFE45C">
  <p style="font-size:30px;color:#FFE45C;font-weight:800">연금저축·IRP</p>
  <p style="font-size:30px;color:#E0E0E0;line-height:1.5;margin-top:6px">연금저축 600만원, IRP를 합쳐 900만원까지 세액공제</p>
  <table style="margin-top:12px;font-size:30px">
   <thead><tr><th style="width:46%">총급여</th><th>공제율</th><th>900만원 넣으면</th></tr></thead>
   <tbody>
    <tr><th style="color:#fff;font-weight:700">5,500만원 이하</th><td>16.5%</td><td><b class="y">148만5천원</b></td></tr>
    <tr><th style="color:#fff;font-weight:700;border-bottom:none">5,500만원 초과</th><td style="border-bottom:none">13.2%</td><td style="border-bottom:none"><b class="y">118만8천원</b></td></tr>
   </tbody>
  </table>
 </div>
 <div class="rows" style="margin-top:26px;gap:16px">
  <div class="row"><span class="num">2</span><div><h3>고향사랑기부금</h3><p>올해 공제에 넣으려면 12월 31일까지 기부</p></div></div>
  <div class="row"><span class="num">3</span><div><h3>주택청약종합저축</h3><p>무주택 세대주, 총급여 7천만원 이하면 올해 넣은 돈이 소득공제</p></div></div>
  <div class="row"><span class="num">4</span><div><h3>남은 카드 결제</h3><p>25%를 넘겼다면 남은 달은 체크카드·현금영수증으로</p></div></div>
 </div>
 <div class="src">출처: KB Think(2026.11.19), SBS Biz(2025.12.12), 토스피드(2025.11.26). 연금저축은 연금 말고 다른 방식으로 찾으면 15% 세금이 붙어요(세정일보 2026.10.28).</div>""")

# 7 보험료·병원비 칸 (비노 돈)
S.append(f"""
 {bino('money', 190, 'position:absolute;right:50px;top:128px;transform:rotate(6deg)')}
 <h2 style="margin-top:24px;margin-right:190px">보험료·병원비 칸에서<br><span class="r">자주 틀리는 것</span></h2>
 <div style="display:flex;flex-direction:column;gap:14px;margin-top:26px">
  <div class="box" style="padding:24px 30px">
   <p style="font-size:32px;color:#fff;font-weight:800">보장성 보험료</p>
   <p style="font-size:28px;color:#C8C8C8;line-height:1.5;margin-top:6px">연 100만원까지 12%(지방소득세 포함 13.2%), 많아야 13만2천원이에요.</p>
  </div>
  <div class="box" style="padding:24px 30px;border-color:#FF6B6B">
   <p style="font-size:32px;color:#fff;font-weight:800">부모님 보험료를 내 공제로?</p>
   <p style="font-size:28px;color:#C8C8C8;line-height:1.5;margin-top:6px">부모님이 내 기본공제 대상일 때만 돼요. 만 60세 이상, 연 소득금액 100만원 이하(근로소득만 있으면 총급여 500만원 이하)여야 해요.</p>
  </div>
  <div class="box" style="padding:24px 30px">
   <p style="font-size:32px;color:#fff;font-weight:800">장애인 전용 보험</p>
   <p style="font-size:28px;color:#C8C8C8;line-height:1.5;margin-top:6px">일반과 따로 연 100만원, 16.5%(지방소득세 포함). 증권이나 영수증에 장애인 전용 표시가 있어야 해요.</p>
  </div>
  <div class="box" style="padding:24px 30px;border-color:#FFE45C">
   <p style="font-size:32px;color:#fff;font-weight:800">실손으로 돌려받은 병원비</p>
   <p style="font-size:28px;color:#C8C8C8;line-height:1.5;margin-top:6px">의료비 공제는 총급여 3%를 넘긴 부분부터예요. 실손보험금으로 받은 금액은 빼고 내가 실제로 낸 돈만 넣어요.</p>
  </div>
 </div>
 <div class="src">출처: KB Think(2026.11.20), 뱅크샐러드. 보험사·상품에 따라 증권 표기는 다를 수 있어요.</div>""")

# 8 헷갈리는 질문
S.append("""
 <h2 style="margin-top:20px">미리보기 하다가<br><span class="b">많이 묻는 것</span></h2>
 <div class="qa" style="gap:12px;margin-top:22px">
  <div class="box"><div class="q">미리보기에 나온 환급액, 그대로 받나요?</div><div class="a">아니요. 작년 자료와 내가 넣은 예상치로 계산한 값이라 실제 소득·지출에 따라 달라져요.</div></div>
  <div class="box"><div class="q">쓴 카드 내역이 빠져 보여요</div><div class="a">일부 카드사가 자료를 아직 안 낸 경우예요. 내년 1월 간소화 서비스에서 채워져요.</div></div>
  <div class="box"><div class="q">대학생 자녀 자료가 안 보여요</div><div class="a">성년 자녀는 자녀가 자료 제공에 동의해야 보여요. 2008년 1월 1일 이후 태어난 미성년 자녀는 부모가 홈택스에서 신청할 수 있어요.</div></div>
  <div class="box"><div class="q">연금저축, 지금 넣어도 올해 공제되나요?</div><div class="a">12월 31일까지 넣은 돈이 올해 몫이에요. 마지막 날 몰아서 넣기보다 며칠 여유를 두세요.</div></div>
  <div class="box"><div class="q">추가 납부로 나오면 어떡하죠?</div><div class="a">카드 사용 비율, 연금계좌 납입, 빠진 부양가족처럼 12월 안에 손댈 수 있는 칸부터 다시 넣어 봐요.</div></div>
 </div>
 <div class="src">출처: 국세청 정책브리핑(2026.10.23), 세정일보(2026.10.28)</div>""")

# 9 마무리
S.append("""
 <h2 style="margin-top:36px">'토해내는' 연말정산은<br><span class="y">12월에 미리 본 사람</span>이 피해요</h2>
 <p class="lead" style="margin-top:16px">1월에는 이미 쓴 돈을 모으기만 해요.</p>
 <div class="note" style="margin-top:40px;padding:36px 40px 40px;margin-right:60px">
  <div style="font-size:32px;margin-bottom:10px">12월에 끝낼 것</div>
  <div class="ck" style="font-size:50px"><span>18일 전 홈택스 미리보기</span><span>카드 25% 넘겼는지 보기</span><span>연금저축·IRP 남은 한도</span><span>부모님 보험료 공제 대상인지</span><span>실손 받은 병원비 빼 두기</span></div>
 </div>
 <p style="font-size:32px;margin-top:44px;color:#BDBDBD">주제별 보험·돈 노트 더 보기<br><b class="y" style="font-size:42px;font-weight:900">insusecretnote.com</b></p>
 <div class="src">일반 정보이며, 실제 세액은 사람마다 달라요. 정확한 금액은 홈택스나 회사 담당자에게 확인하세요.</div>""")

SLIDES = S

MOTION = {
    "2": {"dur": 5, "still_t": 4.8, "js": """
window.setT=function(t){
 [['#r18',0.5],['#r31',1.4]].forEach(([id,st])=>{
  const e=$(id), a=c((t-st)/0.5);
  e.style.opacity=a>0?1:0;
  e.style.transform='scale('+(a<=0?0:(0.3+0.7*eb(a))*(1+0.15*Math.sin(Math.max(0,t-st-0.5)*4)*Math.exp(-Math.max(0,t-st-0.5))))+')';
 });
 document.querySelectorAll('.when').forEach((e,i)=>{const a=c((t-2.2-i*0.35)/0.4);e.style.opacity=0.15+0.85*eo(a);e.style.transform='translateY('+(20*(1-eo(a)))+'px)';});
};"""},
}

CAPTION = """작년에 연말정산
토해내셨나요

1월엔 이미 쓴 돈을
모으기만 해요
바꿀 수 있는 건 12월이에요

미리보기는 12월 18일에
닫혀요

카드 25% 문턱
연금저축·IRP 900만원
부모님 보험료 공제 조건
실손 받은 병원비 빼기까지
정리했어요

직장인 동료, 배우자에게
보내 주세요

#연말정산 #연말정산미리보기
#13월의월급 #직장인절세
#보험비밀노트"""
