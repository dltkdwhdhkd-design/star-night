import {T,QA} from './casekit.js?v=12';
import {asks} from './content.js?v=12';
import {svg,pic,figs} from './views.js?v=12';
// 2단계 막이 내린 극장
export const PEOPLE=[['act','차강우','배우, 32세'],['actr','한소영','배우, 29세'],['light','구본철','조명 담당, 40세'],['wife','윤정애','대표의 처, 54세'],['young','임동수','막내 단원, 22세']];
export const DOC={
casefile:{t:'사건 기록',r:'로비',p:'form',pages:[
 ['의뢰',`<h3>재조사 의뢰</h3>`+T(0,[['사건번호','1991-507'],['변사자','마태식 (남, 58세), 극단 은하 대표'],['발생','1991. 10. 26. 저녁 8시 47분, 은하극장'],['당시 처리','배우 차강우의 과실치사. 징역 2년 6개월'],['공소시효','2006. 10. 25. 24:00 만료']])+`<img class="vic" src="img/p2_boss.webp" alt="마태식 증명사진"><p>형을 다 살고 나온 차강우의 요청으로 다시 조사함. 극장은 사건 뒤 문을 닫았고 안에 있던 물건은 그대로 있음. 조사하는 동안 작업등만 켜 둠.</p><p>현장 확인 후 수사 보고서를 제출할 것. 제출은 5회까지 받음.</p><p class="r">2006. 10. 2.</p>`],
 ['발생 보고',`<h3>사건 발생 보고</h3>`+T(0,[['공연','고별 공연 ‘마지막 종’ 마지막 날. 관객 280명'],['경위','3막에서 불이 모두 꺼지고, 어둠 속에서 차강우가 소품 권총을 쏘는 장면. 총소리 한 번. 불이 켜진 뒤 공연은 그대로 이어져 9시에 끝남'],['발견','9시 5분. 뒷정리하던 임동수가 2층 특별석에서 대표를 발견함'],['특별석','대표 혼자 앉아 있었음. 표를 팔지 않는 자리임'],['총','차강우가 쏜 소품 권총 1번. 화약 냄새가 남. 총구 안은 따로 살피지 않음'],['기록 영화','무대 옆에서 공연을 찍고 있었음. 필름은 현상소에 맡긴 상태라 확인하지 못함'],['의견','공포탄 사이에 실탄이 섞여 들어갔고, 무대에서 쏜 총알이 특별석까지 날아간 것으로 판단됨']])+`<p class="r">1991. 10. 27.</p>`],
 ['검안서',`<h3>시체검안서</h3>`+T(0,[['사망 원인','총상'],['상처','가슴 앞에서 등으로 지나감. 총알은 의자 등받이에 박혀 있었음'],['총알이 지나간 길','거의 수평'],['사망 시각','저녁 8시 40분부터 9시 사이']])],
 ['진술',`<h3>진술 요지 <small>1991. 10. 27.</small></h3>`+
 QA('p2_act','차강우','배우',[['총은 어디로 쐈나.','저는 대본대로 천장을 보고 쐈습니다. 빈 총이었습니다. 사흘 내내 그랬습니다.'],['변사자와는.','출연료가 밀려서 그날 낮에도 언성이 높았습니다. 그래도 사람을 쏘다니요.']])+
 QA('p2_actr','한소영','배우',[['불이 꺼졌을 때는.','저는 무대 바닥에 쓰러져 있는 역이었어요. 불이 켜질 때까지 꼼짝하지 않았어요.'],['이상한 일은.','어둠이 좀 길었어요. 불이 안 켜지는 줄 알고 식은땀이 났어요.']])+
 QA('p2_light','구본철','조명 담당',[['불은 어떻게 끄나.','암전은 제 손으로 내리고 제 손으로 올렸습니다. 조명실에서 한 발짝도 안 나갔습니다.'],['그걸 본 사람은.','불이 꺼졌다 켜진 걸 이백여든 명이 봤습니다. 저 말고 누가 합니까.']])+
 QA('p2_wife','윤정애','대표의 처',[['그 시간에는.','로비 매표소에서 혼자 표를 세고 있었어요.'],['총소리는.','들었지만 연극 소리인 줄 알았지요.']])+
 QA('p2_young','임동수','막내 단원',[['불이 꺼졌을 때는.','어둠 속에서 의자 둘하고 탁자를 무대에 들여놓았습니다. 제 일입니다.'],['소품 권총은.','제가 챙깁니다. 공포탄만 넣었습니다. 정말입니다.']])]]},
group:{t:'극단 단체 사진',r:'로비',v:'group',h:`<p>액자 뒷면에 적혀 있다.</p><p class="q">91. 10. 24. 첫날 공연 마치고.<br>왼쪽부터 대표님, 강우, 소영, 본철이 형, 정애 씨, 동수</p>`},
poster:{t:'공연 포스터',r:'로비',v:'poster',h:`<p>매표소 옆에 걸린 고별 공연 포스터.</p>`},
plaque:{t:'극장 안내판',r:'로비',p:'brass',h:`<h3>은하극장</h3><p>1987년 9월 15일 문을 열다</p><p>1층: 로비, 객석, 무대, 분장실, 대표실<br>2층: 조명실, 영사실, 특별석<br>객석 400석</p>`},
takings:{t:'매표 장부',r:'로비',p:'note',h:T(['날짜','판 표','받을 돈','들어온 돈'],[['10. 24.','291장','1,164,000','1,004,000'],['10. 25.','263장','1,052,000','902,000'],['10. 26.','280장','1,120,000','960,000']])+`<p class="q">사흘에 47만 원이 빈다. 동수가 뺐다. 월요일에 파출소에 말할 것. 마</p>`},
offkey:{t:'매표소 서랍의 열쇠',r:'로비',key:'office',h:`<p>표 묶음 밑에 열쇠가 있다. 꼬리표는 <b>대표실</b>.</p>`},
phonelog:{t:'공중전화 통화 기록',r:'로비',p:'form',a:'전화기 선반에 끼워 둔 종이. 차강우 쪽 변호사가 나중에 전화국에서 떼어 온 것이다.',h:`<h3>발신 기록, 은하극장 로비 공중전화</h3>`+T(['날짜','시작','통화 시간','상대'],[['10. 25.','18:12','2분 05초','시내'],['10. 26.','20:44','6분 20초','(주)태평개발'],['10. 26.','21:09','0분 48초','119']],'log')+`<p class="q">태평개발 직원 말: 전화한 사람은 윤정애. 극장 파는 이야기였음</p>`},
exit:{t:'객석 비상구',r:'객석',a:'손잡이에 쇠사슬이 감겨 있고 자물쇠가 채워져 있다.',p:'form',h:`<h3>소방 시정 명령</h3><p>은하극장 대표 마태식 귀하</p><p>객석 비상구를 쇠사슬로 잠가 둔 것이 두 번째 적발되었습니다. 즉시 풀고 다시는 잠그지 마십시오.</p><p class="r">1991. 9. 3. 소방서장</p>`},
mic:{t:'무대 앞 마이크',r:'객석',h:`<p>무대 바로 앞에 세워 둔 녹음용 마이크. 줄이 무대 옆 촬영기로 이어져 있다. 극장에서 소리를 담은 마이크는 이것 하나뿐이다.</p><p>받침대에 종이가 붙어 있다. <i>기록 영화용. 옮기지 말 것.</i></p>`},
seat:{t:'대표가 앉아 있던 의자',r:'특별석',v:'seat',h:`<p>난간에서 두 걸음 뒤, 무대를 보고 놓인 의자. 등받이에 총알 자국이 있다. 바닥에서 78 cm 높이다.</p>`},
rail:{t:'특별석 난간',r:'특별석',h:`<p>두꺼운 널로 막은 난간. 높이는 1 m다. 의자에 앉으면 가슴 위까지 널에 가린다.</p><p>안팎을 다 훑어보았지만 구멍도 긁힌 자국도 없다.</p>`},
soot:{t:'휘장의 그을음',r:'특별석',h:`<p>난간 왼쪽 끝에 늘어진 휘장. 안쪽 주름에 손바닥만 한 검은 얼룩이 있다. 손끝으로 문지르니 화약 냄새가 난다.</p><p>사람 하나가 뒤에 숨을 만하다. 대표가 앉았던 의자까지는 세 걸음이다.</p>`},
boothkey:{t:'대표실 서랍의 열쇠',r:'대표실',key:'booth',h:`<p>서류 밑에 열쇠가 있다. 꼬리표는 <b>조명실 여벌</b>.</p>`},
console:{t:'조명 조작반',r:'조명실',v:'console',h:`<p>손잡이 여덟 개로 무대와 객석의 불을 올리고 내린다. 빨간 8번이 전체다.</p><p>8번 뒤쪽 단자 두 개가 까맣게 그을렸다. 나사 홈도 새로 긁혀 있다. 전선 두 가닥을 물렸다가 떼어 낸 자국이다.</p>`},
flasher:{t:'공구함 속 점멸기',r:'조명실',v:'flasher',h:`<p>가게 간판을 깜빡이게 하는 부품. 안에 든 쇠붙이가 전류로 달아오르면 휘면서 회로를 끊고, 식으면 펴지면서 다시 잇는다.</p><p>전선 끝 두 가닥이 까맣게 그을렸다.</p>`},
girl:{t:'서랍 속 그림과 기사',r:'조명실',v:'girl',p:'news',h:`<h3>은하극장 불, 어린이 등 4명 사망</h3><p>20일 저녁 7시 40분께 옛 은하극장에서 불이 나 관객 3명과 이 극장 조명 담당 구본철 씨(35)의 딸 은지 양(7)이 숨졌다. 경찰은 조명기가 과열된 것으로 보고 구 씨를 업무상 실화 혐의로 구속했다. 마태식 대표는 “비상구는 모두 열려 있었다”고 말했다.</p><p class="r">1986. 12. 21.</p>`},
delay:{t:'음향 주의문',r:'조명실',p:'sign',h:`<h3>음향 주의</h3><p>소리는 1초에 340 m를 간다.<br>뒷자리 스피커는 그만큼 늦게 울리게 맞출 것.<br>맞추지 않으면 소리가 두 번 들린다.</p>`},
filmkey:{t:'벽에 걸린 열쇠',r:'조명실',key:'film',h:`<p>못에 열쇠가 하나 걸려 있다. 나무패에 적혀 있다.</p><p class="q">영사실. 하나뿐임. 구본철 보관</p>`},
projector:{t:'영사기',r:'영사실',v:'projector',h:`<p>기록 영화를 볼 때 쓰던 영사기. 옆구리의 명판에 <b>1초에 24칸</b>이라고 새겨져 있다.</p>`},
film:{t:'기록 영화의 3막',r:'영사실',v:'film',h:`<p>영사기에 걸린 필름통에 쪽지가 붙어 있다. <i>현상소에서 찾아옴. 91. 11. 18. 극단 앞으로 온 것인데 받을 사람이 없어 여기 둠.</i></p>`},
sound:{t:'필름의 소리 띠',r:'영사실',v:'sound',h:`<p>필름 가장자리에는 소리가 물결무늬로 찍힌다. 편집기에 건 것은 불이 꺼져 있는 동안의 토막이다. 숫자는 불이 꺼진 뒤부터 센 칸이다.</p>`},
can:{t:'바닥의 필름통',r:'영사실',v:'can',h:`<p>하나는 열려 있고 하나는 닫혀 있다. 닫힌 통이 훨씬 무겁다. 열어서 필름을 들추니 권총이 나온다. 총열에 <b>2</b>라고 찍혀 있다. 막혀 있어야 할 총구가 뚫려 있고 화약 찌꺼기가 끼어 있다.</p><p>손잡이는 미끄러지지 않게 전기 절연 테이프로 감아 놓았다.</p>`},
lamp:{t:'떨어진 조명등',r:'무대',v:'lamp',h:`<p>쪽지가 붙어 있다.</p><p class="q">10/25 연습 때 떨어짐. 대표님이 서 계시던 데서 한 뼘. 조임쇠가 풀려 있었음. 내가 덜 조인 것 같다. 동수</p>`},
cue:{t:'진행표',r:'무대',p:'form',h:`<h3>진행표, 마지막 종 3막 (기록 임동수)</h3>`+T(['차례','할 일','맡은 사람'],[['21','종 세 번','임동수'],['22','암전 20초. 손으로 내리고 손으로 올림','구본철'],['23','암전 동안 의자 둘, 탁자 들여놓기','임동수'],['24','암전 9초. “잘 가게” 하고 총을 쏨','차강우'],['25','불 켜짐. 한소영 그대로 쓰러져 있음','한소영']],'log')+`<p class="q">24일 20초. 25일 20초.<br>26일은 너무 길었음. 혼자 속으로 센 것이 스물일곱</p>`},
actpay:{t:'출연료 각서',r:'분장실',p:'form',h:`<h3>각서</h3><p>본인은 차강우에게 밀린 출연료 320만 원을 1991년 10월 26일 공연이 끝나는 대로 지급하겠습니다.</p><p class="r">극단 은하 대표 마태식</p>`,z:'뒷면에 볼펜으로 꾹꾹 눌러쓴 글씨가 있다. ‘또 거짓말. 이번에는 가만 안 있는다.’'},
actrlet:{t:'영화사에서 온 편지',r:'분장실',p:'letter',h:`<p>한소영 씨께</p><p>이번 배역은 다른 분께 드리게 되었습니다. 마태식 대표가 전속 계약서를 들고 찾아와 위약금 이천만 원을 먼저 내라고 합니다. 저희로서는 어쩔 수 없었습니다.</p><p>계약은 1995년까지라고 들었습니다.</p><p class="r">1991. 10. 14.</p>`},
propbook:{t:'소품 대장',r:'소품실',p:'note',h:`<h3>소품 대장 (임동수)</h3>`+T(['물건','수','적은 말'],[['탁상종','1',''],['의자, 탁자','3','3막'],['권총 1번','1','공포탄용. 총구 막혀 있음. 차강우'],['권총 2번','1','예비. 10월 19일부터 안 보임. 조명실에서 전구 갈던 날까지는 있었는데'],['촛대','4','']],'log')},
gun1:{t:'소품 권총 1번',r:'소품실',v:'gun1',h:`<p>경찰이 돌려준 권총. 차강우가 무대에서 쏜 것이다.</p><p>총구 안쪽이 쇠막대로 막혀 용접돼 있다. 공포탄을 쏘면 연기는 위쪽의 작은 구멍으로 빠진다. 총알은 나갈 수 없다.</p>`},
accuse:{t:'고발장 초안',r:'대표실',p:'form',h:`<h3>고발장</h3><p>피고발인: 임동수 (22세, 단원)</p><p>매표 대금 47만 원을 사흘에 걸쳐 빼돌림. 어머니 병원비라고 하나 봐줄 수 없음.</p><p class="r">1991. 10. 28. 자로 낼 것</p>`},
sale:{t:'극장 매매 가계약서',r:'대표실',p:'form',h:`<h3>부동산 매매 가계약서</h3>`+T(0,[['사는 이','(주)태평개발'],['파는 이','마태식 (서명 없음)'],['중간에 선 이','윤정애'],['대금','7억 원. 백화점 터로 씀'],['기한','1991. 10. 31.']])+`<p class="q">정애, 내 눈 뜨고 있는 동안은 안 돼. 이혼 서류도 가져가.</p>`},
safe:{t:'대표실 금고 속 서류',r:'대표실',p:'form',pages:[
 ['1986년 점검표',`<h3>옛 은하극장 소방 점검표 (원본)</h3>`+T(0,[['점검일','1986. 12. 12.'],['비상구','두 곳 모두 쇠사슬로 잠겨 있음. 대표가 표 없이 드는 사람을 막는다고 함'],['전기','조명기 이상 없음'],['조치','즉시 풀 것'],['확인','대표 마태식 (서명)']])+`<p class="q">경찰에는 잃어버렸다고 했음</p>`],
 ['편지',`<p>대표님</p><p>창고를 치우다가 점검표 사본을 봤습니다. 오 년 동안 제 조명기 때문인 줄 알고 살았습니다. 감옥에서도 그렇게 빌었습니다.</p><p>그날 비상구가 열려 있었으면 은지는 제 발로 걸어 나왔을 겁니다.</p><p>마지막 공연 전에 사람들 앞에서 말씀해 주십시오. 그거면 됩니다.</p><p class="r">91. 10. 17. 구본철</p>`]]},
plan:{t:'극장 단면도',r:'대표실',v:'plan',h:`<p>벽에 걸린 준공 도면. 빨간 연필로 거리를 적어 놓았다.</p>`}
};
export const GIST={casefile:'경찰 보고, 검안서, 다섯 사람의 진술',group:'첫날 공연을 마친 여섯 사람',poster:'고별 공연 ‘마지막 종’',plaque:'1987년 9월 15일 문을 엶',takings:'사흘에 47만 원이 빔. 임동수를 의심함',offkey:'대표실 열쇠',phonelog:'20:44부터 6분 20초, 윤정애가 태평개발에',exit:'비상구를 쇠사슬로 잠가 둠. 두 번째 적발',mic:'소리를 담은 마이크는 무대 앞 하나뿐',seat:'총알 자국은 바닥에서 78 cm',rail:'높이 1 m. 구멍도 긁힌 자국도 없음',soot:'화약 냄새. 의자에서 세 걸음',boothkey:'조명실 열쇠',console:'8번 단자에 전선을 물렸다 뗀 자국',flasher:'켜짐 40초, 꺼짐 27초',girl:'1986년 화재로 딸을 잃고 구속된 구본철',delay:'소리는 1초에 340 m',filmkey:'영사실 열쇠는 하나뿐. 구본철 보관',projector:'필름은 1초에 24칸',film:'암전 648칸. 216번째 칸에서 두 곳이 번쩍',sound:'216칸과 218칸에 큰 소리',can:'총구가 뚫린 소품 권총 2번',lamp:'10월 25일, 대표 옆에 떨어짐',cue:'암전은 20초, 손으로. 26일만 길었음',actpay:'차강우의 밀린 출연료 320만 원',actrlet:'한소영, 대표 때문에 영화를 놓침',propbook:'권총 2번이 10월 19일부터 안 보임',gun1:'총구가 막혀 총알이 나갈 수 없음',accuse:'임동수를 고발하려던 서류',sale:'윤정애가 극장을 팔려 했고 대표는 거절',safe:'1986년 비상구는 잠겨 있었다. 구본철의 편지',plan:'무대 앞 마이크에서 특별석까지 28 m'};
export const BOX={tic0:['매표소 책상','고무줄과 도장.'],tic1:['매표소 책상',''],tic2:['매표소 책상','남은 표 묶음.'],tic3:['매표소 책상','비어 있다.'],tic4:['매표소 책상','사탕 봉지.'],tic5:['매표소 책상',''],boo0:['조명실 책상','전구 상자.'],boo1:['조명실 책상',''],boo2:['조명실 책상','전기 절연 테이프 여러 개.'],boo3:['조명실 책상','비어 있다.'],boo4:['조명실 책상','석면 장갑.'],boo5:['조명실 책상','공연 기념 재떨이.'],fil0:['영사실 책상','필름 자르는 칼.'],fil1:['영사실 책상','비어 있다.'],fil2:['영사실 책상','돋보기.'],fil3:['영사실 책상','필름 이어 붙이는 풀.'],fil4:['영사실 책상','어린이극 사진.'],fil5:['영사실 책상','비어 있다.'],
dra0:['차강우의 화장대','대본.'],dra1:['차강우의 화장대','비어 있다.'],dra2:['차강우의 화장대',''],dra3:['차강우의 화장대','분과 솔.'],dra4:['차강우의 화장대','가짜 콧수염.'],dra5:['차강우의 화장대','아내에게 쓰다 만 엽서.'],drb0:['한소영의 화장대','비어 있다.'],drb1:['한소영의 화장대','실핀과 머리 그물.'],drb2:['한소영의 화장대','대본. 자기 대사에 줄을 그어 놓았다.'],drb3:['한소영의 화장대','스타킹.'],drb4:['한소영의 화장대',''],drb5:['한소영의 화장대','기차표.'],
off0:['대표의 책상',''],off1:['대표의 책상','봉투와 우표.'],off2:['대표의 책상','담배와 성냥.'],off3:['대표의 책상',''],off4:['대표의 책상','명함 한 통.'],off5:['대표의 책상','']};
export const DOORN={hall1:'객석 왼쪽 문',hall2:'객석 오른쪽 문',booth:'조명실',film:'영사실',box:'특별석',side:'무대 옆문',dress:'분장실',prop:'소품실',office:'대표실'};
export const LOCK={booth:1,film:1,office:1};
const f=(s,...a)=>a.every(x=>s.found[x]),after=s=>s.ded.where||s.lock[0]||f(s,'casefile')&&Object.keys(s.found).length>=20;
export const DED=[
 {id:'shot',q:'차강우가 무대에서 쏜 총알이 특별석의 대표를 맞혔을까?',n:2,open:s=>s.found.casefile,ok:['rail','seat','gun1','soot','plan'],any:['rail','gun1','soot'],end:'아니다. 차강우의 총은 총구가 막혀 있었다. 무대는 특별석보다 한참 아래라서, 거기서 날아온 총알이 앉은 사람의 가슴에 닿으려면 난간 널을 뚫어야 한다. 널에는 구멍이 없고 총알은 수평으로 날아왔다. 누가 특별석 안에서 쏘았다.'},
 {id:'two',q:'관객은 총소리가 한 번이었다고 했다. 정말 한 번이었을까?',n:1,open:s=>s.found.sound||s.found.film||s.ded.shot,ok:['sound'],near:['film','mic'],nt:'불빛은 보인다. 소리가 몇 번 났는지 보여 주는 증거가 필요하다.',end:'두 번이다. 소리 띠에는 216칸과 218칸에 큰 소리가 따로 찍혔다. 0.1초도 안 되는 사이라 사람 귀에는 한 번으로 들렸다.'},
 {id:'where',q:'두 번째 총은 마이크에서 얼마나 떨어진 곳에서 쏘았을까?',n:3,open:s=>s.ded.two,ok:['sound','delay','projector','film','plan'],must:['sound','delay'],fill:'dist_e',put:['sound','delay'],end:'28 m쯤이다. 무대에서 불꽃이 솟은 칸에 특별석 안도 함께 밝아졌으니 같은 때 쏘았다. 그런데 소리는 두 칸 늦게 왔다. 1초에 24칸이니 두 칸은 12분의 1초, 소리는 그동안 340 ÷ 12 = 약 28 m를 간다. 무대 앞 마이크에서 특별석까지의 거리와 같다.'},
 {id:'dark',q:'암전은 언제나 20초였다. 마지막 날에는 누가, 아니면 무엇이 불을 껐다 켰을까?',n:2,open:s=>s.found.cue||s.found.flasher||s.ded.where,ok:['flasher','console','film','cue'],must:'flasher',fill:'dark_e',end:'점멸기다. 필름에서 암전은 648칸, 꼭 27초였다. 공구함의 점멸기도 27초 꺼졌다가 저절로 켜진다. 조작반의 8번 단자에 물려 두면 사람이 없어도 불이 꺼졌다 켜진다.'},
 {id:'gun',q:'대표를 쏜 총은 어디로 갔을까?',n:2,open:s=>s.found.propbook||s.found.can,ok:['can','propbook','filmkey'],must:'can',end:'영사실의 필름통 속에 있다. 10월 19일에 사라진 소품 권총 2번이고, 누가 총구를 뚫어 놓았다. 영사실 열쇠는 하나뿐이었고 구본철이 갖고 있었다.'},
 {id:'old',q:'1986년 불에서 네 사람이 죽은 것은 정말 조명기 탓이었을까?',n:2,open:s=>s.found.girl||s.found.safe,ok:['safe','girl','exit'],must:'safe',end:'아니다. 조명기에는 이상이 없었고 비상구가 쇠사슬로 잠겨 있었다. 대표는 점검표를 숨기고 구본철에게 죄를 씌웠다. 구본철은 다섯 해가 지나서야 그것을 알았다.'},
 {id:'act',who:'act',q:'“저는 대본대로 천장을 보고 쐈습니다. 빈 총이었습니다.”',n:2,ok:['gun1','film','rail'],any:['gun1','film'],end:'참말이다. 총구가 막힌 총이었고, 필름에서도 무대의 불꽃은 위로 솟았다. 그는 하지 않은 일로 벌을 받았다.'},
 {id:'actr',who:'actr',q:'“저는 무대 바닥에 쓰러져 있는 역이었어요. 불이 켜질 때까지 꼼짝하지 않았어요.”',n:2,ok:['film','plan'],end:'참말이다. 암전 앞뒤 장면에서 그대로 누워 있다. 27초 안에 어둠 속을 달려 2층 특별석까지 갔다가 돌아올 수는 없다.'},
 {id:'young',who:'young',q:'“어둠 속에서 의자 둘하고 탁자를 무대에 들여놓았습니다.”',n:2,ok:['film','cue'],end:'참말이다. 불이 꺼지기 전에는 비어 있던 자리에 불이 켜지자 의자와 탁자가 놓여 있다. 진행표에도 그의 일로 적혀 있다.'},
 {id:'wife',who:'wife',q:'“로비 매표소에서 혼자 표를 세고 있었어요.”',n:1,ok:['phonelog'],near:['sale','takings'],nt:'숨기는 것이 있기는 하다. 8시 47분에 무엇을 하고 있었는지 알려 주는 증거가 필요하다.',end:'거짓말이다. 8시 44분부터 6분 20초 동안 로비 공중전화로 극장을 파는 이야기를 했다. 그 시간에 특별석에는 갈 수 없었다.'},
 {id:'light',who:'light',q:'“암전은 제 손으로 내리고 제 손으로 올렸습니다. 조명실에서 한 발짝도 안 나갔습니다.”',n:2,ok:['cue','film','flasher','console'],any:['cue','film'],end:'거짓말이다. 손으로 할 때는 사흘 가운데 이틀 모두 20초였다. 그날만 꼭 27초였다. 불이 저절로 꺼졌다 켜지는 동안 조명실은 비어 있었다.'}];
for(const d of DED)if(d.who)d.open=after;
export function goal(s){const F=s.found,K=s.keys;if(s.res)return'';if(!F.casefile)return'매표소 책상 위의 사건 기록을 읽는다';if(!F.rail||!F.seat||!F.soot)return'2층 특별석으로 올라가 현장을 살핀다';if(!F.gun1)return'소품실에서 배우가 쏜 권총을 본다. 무대 뒤에 있다';if(!K.office)return'대표실 열쇠를 찾는다. 매표소 서랍을 열어 본다';if(!K.booth)return'대표실에서 조명실 열쇠를 찾는다';if(!F.console||!F.flasher)return'2층 조명실을 살핀다';if(!K.film)return'영사실 열쇠를 찾는다. 조명실 벽을 본다';if(!F.film||!F.sound||!F.can)return'2층 영사실에서 필름을 본다';if(!F.cue)return'무대 옆 탁자의 진행표를 본다';if(!F.safe)return'대표실 금고를 연다. 번호는 극장이 문을 연 날';const n=asks(s).length;return n?`수첩의 추리에서 남은 의문 ${n}개를 푼다`:'수사 보고서를 써서 낸다'}
export const PART=['두 발의 총소리','27초의 어둠','범인'];
export const REP=[
 {id:'src',g:0,q:'대표를 맞힌 총을 쏜 곳',ty:'sel',o:['무대 위','객석 가운데 통로','특별석 안','조명실 창가','로비'],a:2},
 {id:'dist_e',g:0,open:s=>s.ded.two||s.rep.src!=null,q:'소리로 그 거리를 셈한 근거 두 가지',ty:'ev',n:2,ok:['sound','delay','projector','film','plan'],any:['sound']},
 {id:'dark',g:1,open:s=>s.ded.where||s.found.cue||s.found.flasher,q:'그날 불이 27초 동안 꺼졌다 켜진 까닭',ty:'sel',o:['조명 담당이 손으로 내리고 올렸다','극장 전기가 잠깐 나갔다','조작반에 점멸기를 물려 놓았다','임동수가 대신 손잡이를 잡았다','배전반의 시계 장치가 고장 났다'],a:2},
 {id:'dark_e',g:1,open:s=>s.ded.where||s.found.cue||s.found.flasher,q:'그렇게 본 근거 두 가지',ty:'ev',n:2,ok:['flasher','console','film','cue'],must:'flasher'},
 {id:'who',g:2,q:'범인',ty:'who',a:'light'},
 {id:'gun',g:2,open:s=>s.ded.shot||s.found.can,q:'범인이 쏜 총이 숨겨져 있던 곳',ty:'ev',n:1,ok:['can']},
 {id:'why',g:2,q:'대표를 죽인 까닭',ty:'sel',o:['밀린 출연료를 받지 못해서','영화에 나갈 길을 막아서','극장을 팔지 못하게 해서','돈을 빼돌린 일로 고발하려고 해서','1986년 화재의 책임을 숨기고 죄를 씌워서'],a:4}];
export const HINT=[
 [s=>f(s,'casefile'),'매표소 안쪽 책상에 있는 사건 기록부터 읽으세요.'],
 [s=>f(s,'rail','seat'),'2층 특별석으로 올라가세요. 총알 자국의 높이와 난간의 높이를 견주어 보세요.'],
 [s=>f(s,'soot'),'특별석 난간 왼쪽 끝의 휘장을 살펴보세요.'],
 [s=>f(s,'gun1'),'차강우가 쏜 권총은 무대 뒤 소품실에 있습니다. 총구를 보세요.'],
 [s=>s.ded.shot,'추리의 첫 의문에 난간과 권총을 놓아 보세요.'],
 [s=>s.keys.office,'대표실 열쇠는 매표소 책상 서랍에 있습니다.'],
 [s=>s.keys.booth,'조명실 열쇠는 대표의 책상 서랍에 있습니다.'],
 [s=>s.keys.film,'영사실 열쇠는 조명실 벽의 못에 걸려 있습니다.'],
 [s=>f(s,'film','sound'),'영사실의 영사기와 편집기를 보세요. 경찰이 보지 못한 필름입니다.'],
 [s=>s.ded.two,'소리 띠에서 크게 튄 곳이 몇 군데인지 세어 보세요.'],
 [s=>f(s,'delay','projector'),'필름이 1초에 몇 칸인지, 소리가 1초에 몇 m를 가는지 알아야 합니다. 영사기 명판과 조명실 벽을 보세요.'],
 [s=>s.ded.where||s.rep.src===2,'두 칸은 24분의 2초입니다. 그동안 소리는 몇 m를 갈까요?'],
 [s=>f(s,'cue','flasher','console'),'암전이 얼마나 길었는지 보세요. 무대 옆 진행표와 조명실 공구함을 살피세요.'],
 [s=>s.ded.dark||s.rep.dark===2,'648칸은 몇 초일까요? 그만큼만 꺼졌다가 저절로 켜지는 물건이 있습니다.'],
 [s=>f(s,'can','propbook'),'영사실 바닥의 필름통과 소품실의 소품 대장을 견주어 보세요.'],
 [s=>f(s,'phonelog'),'다섯 사람이 8시 47분에 어디 있었는지 하나씩 확인하세요. 로비 공중전화도 보세요.'],
 [s=>f(s,'safe'),'대표실 금고 번호는 극장이 문을 연 월일입니다. 로비 안내판에 있습니다.'],
 [s=>f(s,'girl'),'조명실 책상 서랍을 끝까지 열어 보세요.'],
 [s=>s.ded.old||s.rep.why===4,'1986년 신문 기사와 금고 속 점검표를 견주어 보세요. 비상구에 대한 말이 다릅니다.'],
 [s=>!asks(s).length||s.tries>0,'증거는 거의 다 모였습니다. 수첩의 추리에서 남은 의문에 증거를 끼워 보세요.'],
 [()=>false,'필요한 것은 다 나왔습니다. 수첩에서 보고서를 채우세요.']];
export const TRUTH=`<h3>사건의 전말</h3>
<p><b>1986년 12월 20일.</b> 옛 은하극장에 불이 났다. 대표가 비상구를 쇠사슬로 잠가 놓아 네 사람이 빠져나오지 못했다. 조명 담당 구본철의 일곱 살 딸도 있었다. 대표는 점검표를 숨기고 조명기 탓이라고 했다. 구본철은 두 해 동안 감옥에 있었고, 나온 뒤에는 대표가 미안하다며 준 일자리로 돌아왔다. 그는 제 잘못인 줄 알았다.</p>
<p><b>1991년 10월 17일.</b> 창고에서 점검표 사본을 본 구본철이 대표에게 편지를 썼다. 사람들 앞에서 말해 달라고 했다. 대표는 답하지 않았다. 이틀 뒤 소품 권총 2번이 사라졌다.</p>
<ol class="tl"><li><b>20:40</b>구본철이 조작반 8번 단자에 점멸기를 물린다.</li><li><b>20:47:00</b>종이 세 번 울리고 점멸기가 불을 끊는다. 구본철은 이미 특별석 휘장 뒤에 서 있다.</li><li><b>20:47:09</b>무대에서 “잘 가게”라는 대사가 끝난다. 차강우와 구본철이 같은 때 방아쇠를 당긴다. 관객은 총소리를 한 번으로 듣는다.</li><li><b>20:47:20</b>손으로 했다면 불이 켜졌을 때. 아직 어둡다.</li><li><b>20:47:27</b>점멸기가 식어 불이 다시 켜진다. 구본철은 조명실로 돌아와 있다. 40초 안에 전선을 떼고 손잡이를 잡는다.</li><li><b>21:00</b>공연이 끝난다. 구본철은 권총을 영사실 필름통에 숨긴다.</li><li><b>21:05</b>임동수가 대표를 발견한다.</li></ol>
<div id="replay"></div>
<h3>어떻게 알 수 있나</h3>
<p><b>1. 무대에서 날아온 총알이 아니다.</b> 차강우의 총은 총구가 막혀 있었다. 난간은 1 m, 총알 자국은 78 cm 높이다. 아래에서 올라오는 총알이라면 난간을 뚫어야 하는데 구멍이 없다.</p>
<p><b>2. 총소리는 두 번이었다.</b> 소리 띠에 216칸과 218칸, 두 번 찍혔다.</p>
<p><b>3. 소리가 늦은 만큼이 거리다.</b> 빛은 바로 닿으므로 무대와 특별석이 같은 칸에서 번쩍였다. 소리는 두 칸, 12분의 1초 늦었다. 340 ÷ 12 = 약 28 m. 마이크에서 특별석까지다.</p>
<p><b>4. 불은 저절로 꺼졌다 켜졌다.</b> 648 ÷ 24 = 27초. 손으로 하던 20초가 아니라 점멸기의 27초다.</p>
<p><b>5. 네 사람은 갈 수 없었다.</b> 차강우와 한소영은 무대 위에 있었고, 임동수는 그동안 탁자를 들여놓았고, 윤정애는 로비에서 전화 중이었다.</p>
<p><b>6. 까닭.</b> 금고 속 점검표에는 비상구가 잠겨 있었고 조명기에는 이상이 없다고 적혀 있다.</p>
<h3>다른 사람들이 숨긴 것</h3>
<p>차강우는 출연료를 떼였고, 한소영은 대표 때문에 영화를 놓쳤다. 윤정애는 남편 몰래 극장을 팔려고 했다. 임동수는 어머니 병원비로 매표 돈에 손을 댔다. 넷 다 대표를 미워할 만했지만 범인은 아니다.</p>`;
export const EPI=`<h3>그 뒤</h3>
<p>2006년 10월 20일, 구본철이 마태식을 죽인 죄로 재판에 넘겨졌다. 그는 조사받는 동안 한 가지만 물었다고 한다.</p>
<p>“강우한테는 누가 말해 줍니까.”</p>
<p>이듬해 봄, 차강우의 재심에서 무죄가 나왔다. 법원은 1986년 화재 기록도 다시 펴 보라고 했다.</p>
<div class="bd pp p-news"><h3>21년 만에 바로잡힌 기록</h3><p>옛 은하극장 화재로 숨진 네 사람의 사망 원인이 ‘조명기 과열’에서 ‘비상구 폐쇄’로 고쳐졌다. 유족 명단에는 구은지 양(당시 7세)의 아버지 이름이 처음으로 올랐다.</p><p class="r">2007. 5. 11.</p></div>`;
export const SCI=[['소리의 속력','소리는 공기 속에서 1초에 약 340 m를 간다. 빛은 거의 바로 닿는다. 번개를 보고 천둥을 들을 때까지의 시간으로 거리를 아는 것과 같다.'],['칸과 시간','필름은 1초에 24칸이 지나간다. 칸 수를 24로 나누면 몇 초인지 알 수 있다.'],['전기 회로와 스위치','회로가 끊기면 전류가 흐르지 않아 불이 꺼진다. 스위치는 사람 손이 아니어도 된다.'],['열팽창','금속은 뜨거워지면 늘어난다. 늘어나는 정도가 다른 두 금속을 붙인 바이메탈은 달아오르면 한쪽으로 휘어 회로를 끊고, 식으면 다시 붙는다.']];
export const ALIAS={film:'영사기에 걸린 필름',sound:'편집기에 걸린 필름',can:'바닥의 필름통',flasher:'공구함',filmkey:'못에 걸린 열쇠',offkey:'열쇠',boothkey:'열쇠',seat:'가운데 의자',soot:'난간 옆 휘장',cue:'진행 탁자의 종이',phonelog:'전화기 옆 종이',gun1:'탁자 위의 권총',propbook:'탁자 위의 장부',safe:'금고',exit:'비상구 문',girl:'서랍 속 그림',plan:'벽에 걸린 도면',group:'벽에 걸린 사진',delay:'벽에 붙은 주의문'};
const hand='font-family="Nanum Pen Script,cursive"',H=Math.PI/180;
const person=(x,y,c,k=1,r=0)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${k})"><rect x="-13" y="-62" width="26" height="44" rx="9" fill="${c}"/><circle cy="-73" r="10" fill="#d2a584"/><rect x="-11" y="-20" width="9" height="22" fill="#22222a"/><rect x="2" y="-20" width="9" height="22" fill="#22222a"/></g>`;
const meter=(x0,x1,y,t,c='#c23a26')=>`<path d="M${x0} ${y}H${x1}M${x0} ${y-8}v16M${x1} ${y-8}v16" stroke="${c}" stroke-width="3"/><text x="${(x0+x1)/2}" y="${y-10}" text-anchor="middle" font-size="24" ${hand} fill="${c}">${t}</text>`;
export const VIEWS={
 group:e=>pic(e,'g2_1991','무대 위에 나란히 선 극단 사람 여섯'),
 poster:e=>{e.innerHTML=svg(420,600,`<rect width="420" height="600" fill="#60161c"/><circle cx="210" cy="170" r="112" fill="#e2c478"/><path d="M154 280L172 150 210 112 248 150 266 280Z" fill="#28141a"/><rect x="134" y="272" width="152" height="18" fill="#28141a"/><circle cx="210" cy="300" r="17" fill="#28141a"/><g fill="#f6e2b4" text-anchor="middle"><text x="210" y="402" font-size="62" font-weight="700">마지막 종</text><text x="210" y="446" font-size="24">극단 은하 고별 공연</text><text x="210" y="498" font-size="20">1991. 10. 24. ~ 10. 26. 저녁 7시 30분</text><text x="210" y="530" font-size="20">종이 세 번 울리면 불이 꺼진다</text><text x="210" y="562" font-size="20">은하극장</text></g>`,'mid')},
 seat:e=>{e.innerHTML=svg(640,360,`<rect width="640" height="360" fill="#5a2a28"/><rect y="310" width="640" height="50" fill="#451418"/><rect x="430" y="110" width="26" height="200" fill="#7a4a36"/><rect x="420" y="100" width="46" height="14" fill="#a42430"/><rect x="170" y="120" width="34" height="160" rx="12" fill="#a42430"/><rect x="180" y="220" width="110" height="40" rx="10" fill="#a42430"/><rect x="190" y="260" width="12" height="50" fill="#3a2018"/><rect x="270" y="260" width="12" height="50" fill="#3a2018"/><circle cx="196" cy="154" r="7" fill="#100808"/><path d="M196 154H410" stroke="#ffd873" stroke-width="3" stroke-dasharray="9 7"/><path d="M130 154V310M122 154h16M122 310h16M520 110V310M512 110h16M512 310h16" stroke="#f0e2c4" stroke-width="3"/><g font-size="24" fill="#f0e2c4"><text x="60" y="240">78 cm</text><text x="534" y="220">1 m</text><text x="238" y="100">난간</text></g><path d="M292 94L418 100" stroke="#f0e2c4" stroke-width="2"/><text x="560" y="342" text-anchor="end" font-size="20" fill="#d8c4a4">무대 쪽</text>`,'wide')},
 plan:e=>{e.innerHTML=`<div class="scr">${svg(900,420,`<rect width="900" height="420" fill="#eceadc"/><g fill="none" stroke="#2c3c78" stroke-width="4"><path d="M40 330V60H190V330Z"/><path d="M40 196H190"/><path d="M190 330L640 372V330H860V50H190"/><path d="M640 50V96"/><path d="M190 196v-26"/></g><g font-size="24" fill="#2c3c78" text-anchor="middle"><text x="115" y="272">로비</text><text x="115" y="104">특별석</text><text x="410" y="250">객석</text><text x="750" y="250">무대</text><text x="450" y="406">은하극장 단면도 (오른쪽이 무대)</text></g><circle cx="150" cy="172" r="7" fill="#c23a26"/><path d="M612 372V300" stroke="#444" stroke-width="5"/><circle cx="612" cy="294" r="8" fill="#444"/><text x="612" y="280" text-anchor="middle" font-size="20" fill="#444">마이크</text><path d="M150 172L612 294" stroke="#c23a26" stroke-width="3" stroke-dasharray="10 7"/><text x="396" y="216" text-anchor="middle" font-size="30" ${hand} fill="#c23a26" transform="rotate(15 396 216)">28 m</text>${meter(640,700,318,'3 m')}<path d="M214 196V330M206 196h16M206 330h16" stroke="#c23a26" stroke-width="3"/><text x="230" y="290" font-size="24" ${hand} fill="#c23a26">4 m</text>`,'wide')}</div>`},
 console:e=>figs(e,[['o2_cons','조작반 앞면'],['o2_term','8번 뒤쪽 단자']]),
 flasher:e=>{figs(e,[['o2_flash','공구함에서 나온 점멸기']]);e.firstChild.insertAdjacentHTML('beforeend',`<figure>${svg(360,240,`<rect width="360" height="240" fill="#1d2027"/><g transform="translate(0 26)"><rect x="40" y="60" width="16" height="36" fill="#a9adb4"/><path d="M56 74H250" stroke="#d08a4a" stroke-width="8"/><path d="M56 82H250" stroke="#aeb4bc" stroke-width="8"/><rect x="236" y="92" width="26" height="12" fill="#c8a24a"/><text x="180" y="44" text-anchor="middle" font-size="19" fill="#e9e4d8">식었을 때: 붙는다 (켜짐)</text></g><g transform="translate(0 112)"><rect x="40" y="60" width="16" height="36" fill="#a9adb4"/><path d="M56 74Q160 72 250 34" stroke="#d08a4a" stroke-width="8" fill="none"/><path d="M56 82Q160 80 252 42" stroke="#aeb4bc" stroke-width="8" fill="none"/><rect x="236" y="92" width="26" height="12" fill="#c8a24a"/><text x="150" y="118" text-anchor="middle" font-size="19" fill="#e9e4d8">달아올랐을 때: 휜다 (꺼짐)</text></g>`)}<figcaption>안에 든 두 겹 쇠붙이</figcaption></figure>`)},
 girl:e=>{const C='fill="none" stroke-linecap="round" stroke-linejoin="round" filter="url(#cr)"',r=(x,y,w,h,c)=>{let d='';for(let i=0;i<=h;i+=7)d+=`${i?'L':'M'}${x+(i%3)} ${y+i}L${x+w-(i%4)} ${y+i+3}`;return`<path d="${d}" stroke="${c}" stroke-width="8" opacity=".85"/>`};
  e.innerHTML=svg(560,400,`<defs><filter id="cr" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence baseFrequency=".55" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5" result="d"/><feColorMatrix in="n" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -4.2 3.1" result="a"/><feComposite in="d" in2="a" operator="in"/></filter></defs><rect width="560" height="400" fill="#f3ecda"/><g ${C}>${r(40,60,60,230,'#c8343a')}${r(460,56,62,234,'#c8343a')}<path d="M34 58Q280 28 528 54" stroke="#c8343a" stroke-width="16"/><path d="M30 296L532 292" stroke="#8a5a34" stroke-width="12"/><path d="M150 80L128 288M150 80L250 288" stroke="#f2c230" stroke-width="9"/><path d="M160 100L150 280M165 104L190 282M168 100L222 280" stroke="#f7d968" stroke-width="7"/><path d="M132 70L176 64 180 88 136 92Z" stroke="#2c2c34" stroke-width="9"/><circle cx="196" cy="186" r="22" stroke="#2c2c34" stroke-width="6"/><path d="M196 208V262M196 222L160 200M196 222L232 236M196 262L176 292M196 262L216 292" stroke="#2f55a8" stroke-width="9"/><path d="M176 172q18 -18 40 0" stroke="#2c2c34" stroke-width="8"/><path d="M188 192q8 8 18 0" stroke="#c8343a" stroke-width="5"/><circle cx="262" cy="222" r="16" stroke="#2c2c34" stroke-width="5"/><path d="M246 214q-10 12 -8 22M278 214q10 12 8 22" stroke="#2c2c34" stroke-width="7"/><path d="M262 240L244 278H282Z" stroke="#e8729a" stroke-width="8"/><path d="M252 280v14M272 280v14M250 250L232 238M274 250L292 262" stroke="#e8729a" stroke-width="6"/><path d="M256 226q6 6 12 0" stroke="#c8343a" stroke-width="4"/><path d="M360 110l9 20 21 2 -16 15 5 21 -19 -11 -19 11 5 -21 -16 -15 21 -2ZM410 190l6 13 14 1 -10 10 3 14 -13 -7 -12 7 3 -14 -11 -10 14 -1Z" stroke="#f2b430" stroke-width="6"/></g><g ${hand} fill="#33405e"><text x="126" y="352" font-size="44">아빠가 불 켜는 극장</text><text x="400" y="386" font-size="30">1학년 구은지</text></g>`,'mid')},
 projector:e=>figs(e,[['o2_proj','영사기'],['o2_plate','옆구리의 명판']]),
 lamp:e=>pic(e,'o2_lamp','유리가 깨진 무대 조명등'),
 can:e=>figs(e,[['o2_reel','바닥에 있던 필름통 두 개'],['o2_gun2','닫힌 통을 열고 필름을 들춘 모습']]),
 gun1:e=>figs(e,[['o2_gun1','소품 권총 1번'],['o2_muzzle','총구. 막아서 용접해 놓았다']]),
 film:e=>{figs(e,[['f2_0','0칸. 불이 꺼지기 바로 앞'],['f2_1','216칸. 어둠 속'],['f2_2','648칸. 불이 다시 켜짐']]);e.insertAdjacentHTML('beforeend','<p class="s">무대 옆에서 객석 쪽을 보고 찍었습니다. 왼쪽 위가 2층 특별석입니다.</p>')},
 sound:e=>{const W=1000,x=k=>40+(k-204)*46,R=(s=>()=>(s=(s*1103515245+12345)&0x7fffffff)/0x7fffffff)(7);let g='',p='';for(let k=204;k<=224;k++)g+=`<path d="M${x(k)} 40V240" stroke="#b9b09a" stroke-width="${k%4?.8:2}"/><text x="${x(k)}" y="268" text-anchor="middle" font-size="${k%4?15:20}" fill="#3a3630">${k}</text><rect x="${x(k)-9}" y="12" width="18" height="16" rx="3" fill="#2a2622"/>`;for(let q=204;q<=224;q+=.02){let a=4+R()*3;for(const [c,h] of [[216,88],[218,62]])if(q>=c)a+=h*Math.exp(-(q-c)*2.2)*(.55+.45*Math.cos((q-c)*40));p+=`${p?'L':'M'}${x(q).toFixed(1)} ${(140+(Math.round((q-204)/.02)%2?-a:a)).toFixed(1)}`}e.innerHTML=`<div class="scr">${svg(W,290,`<rect width="${W}" height="290" fill="#e9e0c8"/>${g}<path d="${p}" fill="none" stroke="#1f2a4a" stroke-width="1.6"/>`,'wide')}</div>`}
};
/* 전말: 27초 동안 불, 사람, 소리가 어떻게 움직였는지 */
export function replay(el){el.innerHTML='<h3>27초 동안 일어난 일</h3>'+svg(700,400,'','big')+'<div class="row"><button>처음부터 보기</button><button>총소리만 천천히</button><input type="range" min="-3" max="30" step=".01" value="-3" aria-label="초"><b class="tm"></b></div><p class="s">막대를 밀어 때를 바꿔 보세요.</p>';const g=el.querySelector('svg'),[b1,b2]=el.querySelectorAll('button'),r=el.querySelector('input'),t=el.querySelector('.tm');
 const dr=()=>{const s=+r.value,dark=s>=0&&s<27,boom=s-9,fl=boom>=0&&boom<.05,px=s<9.6?1:s<21?1-(s-9.6)/11.4:0,mx=560,bx=112,k=14.9*0+16,rad=Math.max(0,boom)*340*k;let w='';if(boom>0&&boom<.16)w=`<circle cx="616" cy="250" r="${rad}" fill="none" stroke="#ffb35c" stroke-width="4"/><circle cx="${bx}" cy="128" r="${rad}" fill="none" stroke="#8fd0ff" stroke-width="4"/>`;const h1=boom>.011,h2=boom>28/340;
  g.innerHTML=`<defs><clipPath id="rc"><rect width="700" height="330"/></clipPath></defs><rect width="700" height="400" fill="${dark?'#0c0e14':'#3a332c'}"/><g clip-path="url(#rc)"><path d="M20 300V40H170V300ZM20 170H170M170 300L540 322V296H690V40H170" fill="none" stroke="#8f97a8" stroke-width="3"/><g font-size="17" fill="#c8c2b2" text-anchor="middle"><text x="50" y="66">조명실</text><text x="130" y="66">특별석</text><text x="95" y="240">로비</text><text x="350" y="70">객석</text><text x="620" y="70">무대</text></g><path d="M88 40V170" stroke="#8f97a8" stroke-width="2"/>${dark?'':'<circle cx="430" cy="56" r="9" fill="#ffe9a8"/><circle cx="620" cy="100" r="10" fill="#ffe9a8"/>'}${person(616,292,'#1c1c22',.62)}${person(130,168,'#5a4038',.55)}${person(44+px*60,168,'#3f4a6a',.55)}<path d="M${mx} 318V262" stroke="#ddd" stroke-width="4"/><circle cx="${mx}" cy="256" r="7" fill="#ddd"/>${fl?`<circle cx="616" cy="236" r="26" fill="#ffd873"/><circle cx="${bx}" cy="126" r="26" fill="#ffd873"/>`:''}${w}</g><rect y="330" width="700" height="70" fill="#14161c"/><text x="20" y="360" font-size="20" fill="#e9e4d8">마이크에 닿은 소리</text><rect x="200" y="342" width="200" height="26" rx="4" fill="${h1?'#ffb35c':'#2a2e39'}"/><text x="300" y="361" text-anchor="middle" font-size="17" fill="${h1?'#241c0c':'#777'}">무대 총 216칸</text><rect x="414" y="342" width="200" height="26" rx="4" fill="${h2?'#8fd0ff':'#2a2e39'}"/><text x="514" y="361" text-anchor="middle" font-size="17" fill="${h2?'#0c1a26':'#777'}">특별석 총 218칸</text><text x="350" y="390" text-anchor="middle" font-size="17" fill="#a9a598">${s<0?'종이 세 번 울린다':s<9?'불이 꺼졌다. 휘장 뒤에서 기다린다':boom<.2?'두 총이 같은 때 불을 뿜었다':s<20?'어둠 속을 돌아간다':s<27?'손으로 했다면 벌써 켜졌을 때':'점멸기가 식어 불이 켜졌다'}</text>`;t.textContent=s<0?'암전 전':`${s.toFixed(boom>-.05&&boom<.3?2:1)}초`};r.oninput=dr;let on=0;const run=(a,b,v)=>{const n=++on,t0=performance.now();const f=()=>{if(n!==on||!el.isConnected)return;const s=a+(performance.now()-t0)/1000*v;r.value=Math.min(b,s);dr();if(s<b)requestAnimationFrame(f)};f()};b1.onclick=()=>run(-3,30,3);b2.onclick=()=>run(8.98,9.16,.03);dr()}
const TEACH='<h3>번호와 열쇠</h3><p>대표실 금고는 0915(1987년 9월 15일 개관). 대표실 열쇠는 매표소 책상 오른쪽 맨 위 서랍, 조명실 열쇠는 대표 책상 오른쪽 맨 아래 서랍, 영사실 열쇠는 조명실 벽의 못에 있다. 매표 장부는 매표소 책상 왼쪽 가운데 서랍, 딸이 그린 그림과 기사는 조명실 책상 왼쪽 가운데 서랍, 출연료 각서는 차강우 화장대 왼쪽 맨 위 서랍, 영화사 편지는 한소영 화장대 오른쪽 가운데 서랍, 고발장은 대표 책상 왼쪽 맨 아래 서랍, 가계약서는 오른쪽 맨 위 서랍에 있다.</p>';
export const CFG={map:'theater',face:k=>'p2_'+k,look:{sky:'night',fog:[0x141217,60,220]},day:[],dark:[],start:[1.3,8.6,0,.6],yaw:-Math.PI/2,back:[2.0,5.0],intro:'2006년 10월 2일 오후 2시, 은하극장',first:'매표소의 사건 기록',view:[34.5,2.4,5.0,1.72,.06],
 rub:[],code:{safe:'0915'},codeUI:{safe:['대표실 금고','네 자리 번호 금고. 문짝에 색 바랜 쪽지가 붙어 있다.<p class="q">우리 극장 생일</p>']},
 steel:['side','dress','prop'],swing:{hall1:-1,hall2:-1,booth:1,film:1,box:1,side:1,dress:1,prop:1,office:1},airs:[],
 lock:(i,s,n)=>({office:'대표실 문이 잠겨 있다. 돈을 만지는 매표소에서도 드나들었을 것이다.',booth:'조명실 문이 잠겨 있다. 여벌 열쇠는 대표가 갖고 있었을 것이다.',film:'영사실 문이 잠겨 있다. 문에 적혀 있다. “열쇠는 조명실에.”'})[i]||`${n} 문이 잠겨 있다.`,
 solve:{must:['who','dark'],n:6},know:{src:'shot',dist_e:'where',dark:'dark',gun:'gun',why:'old'},grid:[1230,1280],hours:[19,22],teach:TEACH,imgs:['p2_boss','form','letter','note','news','brass'],rv:{lobby:'hall',up:'small',booth:'small',film:'small',box:'small',hall:'hall',stage:'hall',back:'hard',dress:'hard',prop:'small',office:'small'},bed:{},
 floors:[{t:'1층',id:['lobby','hall','stage','back','dress','prop','office'],r:[-.6,-2.4,51.6,17],y:[-3,3.4]},{t:'2층',id:['up','booth','film','box'],r:[-.6,-2.4,8.2,17],y:[3.4,9]}],
 touch:{casefile:'case',group:'photo',girl:'paper',film:'plastic',sound:'plastic',can:'metal',gun1:'metal',flasher:'ebox',console:'ebox',safe:'safe',offkey:'plastic',boothkey:'plastic',filmkey:'plastic',mic:'metal',seat:'cloth',soot:'cloth',rail:'',exit:'metal',lamp:'metal',plan:'page',plaque:'',poster:'',delay:'',projector:'metal',propbook:'bookO',takings:'bookO',cue:'paper'}};
