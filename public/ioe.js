/* ===== Luyện thi IOE (Olympic tiếng Anh trên Internet) – câu hỏi tự soạn theo dạng đề IOE, không chép đề gốc =====
   Dùng chung các hàm của index.html: $, buildQ, isRight, fmt, EXAM_LOG, store, TOPIC_CLASS, TOPIC_COLOR.
   Băng lớp: 0 = lớp 1–2, 1 = lớp 3, 2 = lớp 4, 3 = lớp 5, 4 = lớp 6–7, 5 = lớp 8–9, 6 = lớp 10–12. */
(function(){
Object.assign(TOPIC_CLASS,{"Từ vựng":"t-num","Chính tả":"t-comb","Ngữ pháp":"t-geo","Phát âm":"t-logic","Đọc hiểu":"t-logic"});
Object.assign(TOPIC_COLOR,{"Từ vựng":"var(--num)","Chính tả":"var(--comb)","Ngữ pháp":"var(--geo)","Phát âm":"var(--logic)","Đọc hiểu":"#0d9488"});

const BAND=g=>g<=2?0:g===3?1:g===4?2:g===5?3:g<=7?4:g<=9?5:6;
const BAND_LAB=["lớp 1–2","lớp 3","lớp 4","lớp 5","lớp 6–7","lớp 8–9","lớp 10–12"];

/* ---------- Ngân hàng từ vựng: [mã nhóm, băng lớp, nhóm nghĩa, mẫu câu điền từ, "từ:nghĩa|…"] ---------- */
const WB=[
 ["animal",0,"Động vật","Look at the {w}!","cat:con mèo|dog:con chó|bird:con chim|duck:con vịt|cow:con bò|pig:con lợn|frog:con ếch|rabbit:con thỏ|monkey:con khỉ|tiger:con hổ|lion:con sư tử|elephant:con voi|bear:con gấu|horse:con ngựa|goat:con dê"],
 ["color",0,"Màu sắc","My bag is {w}.","red:màu đỏ|blue:màu xanh dương|green:màu xanh lá|pink:màu hồng|black:màu đen|white:màu trắng|yellow:màu vàng|brown:màu nâu|purple:màu tím|grey:màu xám"],
 ["number",0,"Số đếm","I have {w} books.","two:số 2|three:số 3|four:số 4|five:số 5|six:số 6|seven:số 7|eight:số 8|nine:số 9|ten:số 10|eleven:số 11|twelve:số 12|twenty:số 20"],
 ["school",0,"Đồ dùng học tập","This is my {w}.","pen:cái bút|book:quyển sách|bag:cái cặp|ruler:thước kẻ|desk:bàn học|pencil:bút chì|eraser:cục tẩy|crayon:bút sáp màu|notebook:quyển vở|pencil case:hộp bút"],
 ["family",0,"Gia đình","This is my {w}.","mother:mẹ|father:bố|sister:chị / em gái|brother:anh / em trai|grandma:bà|grandpa:ông|uncle:chú / bác / cậu|aunt:cô / dì / bác gái|cousin:anh chị em họ"],
 ["body",0,"Bộ phận cơ thể","Touch your {w}.","eye:mắt|ear:tai|nose:mũi|hand:bàn tay|leg:chân|head:đầu|mouth:miệng|hair:tóc|arm:cánh tay|foot:bàn chân|finger:ngón tay|face:khuôn mặt"],
 ["food",0,"Đồ ăn, thức uống","I like {w}.","cake:bánh ngọt|milk:sữa|rice:cơm|bread:bánh mì|candy:kẹo|juice:nước ép|chocolate:sô-cô-la|noodles:mì sợi|water:nước|tea:trà|soup:canh, súp"],
 ["fruit",0,"Hoa quả","Look at the {w}!","apple:quả táo|banana:quả chuối|mango:quả xoài|grape:quả nho|lemon:quả chanh|pineapple:quả dứa|watermelon:quả dưa hấu|coconut:quả dừa|papaya:quả đu đủ"],
 ["toy",0,"Đồ chơi","This is my {w}.","ball:quả bóng|kite:cái diều|doll:búp bê|robot:người máy|teddy bear:gấu bông|puzzle:trò xếp hình|yo-yo:con quay yo-yo|balloon:quả bóng bay"],
 ["room",1,"Phòng trong nhà","My mother is in the {w}.","kitchen:nhà bếp|bedroom:phòng ngủ|bathroom:phòng tắm|living room:phòng khách|garden:khu vườn|dining room:phòng ăn"],
 ["schplace",1,"Nơi trong trường","Let's go to the {w}.","library:thư viện|playground:sân chơi|classroom:lớp học|gym:phòng thể dục|computer room:phòng máy tính|music room:phòng âm nhạc|art room:phòng mĩ thuật"],
 ["hobby",1,"Sở thích","My hobby is {w}.","swimming:bơi lội|dancing:nhảy múa|singing:ca hát|drawing:vẽ tranh|cooking:nấu ăn|reading:đọc sách|skating:trượt pa-tanh|fishing:câu cá|camping:cắm trại|hiking:đi bộ đường dài"],
 ["clothes",1,"Quần áo","I like this {w}.","shirt:áo sơ mi|skirt:chân váy|hat:cái mũ|jacket:áo khoác|dress:váy liền|T-shirt:áo phông|scarf:khăn quàng|sweater:áo len|coat:áo choàng"],
 ["furniture",1,"Đồ đạc trong nhà","There is a {w} in my room.","table:cái bàn|chair:cái ghế|bed:cái giường|lamp:đèn bàn|sofa:ghế sofa|fan:cái quạt|clock:đồng hồ treo tường|picture:bức tranh|window:cửa sổ|door:cửa ra vào|wardrobe:tủ quần áo|mirror:cái gương"],
 ["weather",1,"Thời tiết","It is {w} today.","sunny:nắng|rainy:mưa|windy:có gió|cloudy:nhiều mây|snowy:có tuyết|hot:nóng|cold:lạnh|warm:ấm áp|cool:mát mẻ|stormy:có bão"],
 ["day",2,"Ngày trong tuần","Today is {w}.","Monday:thứ Hai|Tuesday:thứ Ba|Wednesday:thứ Tư|Thursday:thứ Năm|Friday:thứ Sáu|Saturday:thứ Bảy|Sunday:Chủ nhật"],
 ["month",2,"Tháng","My birthday is in {w}.","January:tháng Một|February:tháng Hai|March:tháng Ba|April:tháng Tư|May:tháng Năm|June:tháng Sáu|July:tháng Bảy|August:tháng Tám|September:tháng Chín|October:tháng Mười|November:tháng Mười Một|December:tháng Mười Hai"],
 ["country",2,"Quốc gia","She is from {w}.","Vietnam:Việt Nam|Japan:Nhật Bản|England:nước Anh|America:nước Mỹ|Australia:nước Úc|Malaysia:Ma-lai-xi-a|Singapore:Xin-ga-po|Thailand:Thái Lan|China:Trung Quốc|France:nước Pháp|Korea:Hàn Quốc"],
 ["job",2,"Nghề nghiệp","My uncle is a/an {w}.","teacher:giáo viên|doctor:bác sĩ|nurse:y tá|farmer:nông dân|driver:tài xế|worker:công nhân|chef:đầu bếp|pilot:phi công|singer:ca sĩ|engineer:kĩ sư|dentist:nha sĩ|police officer:cảnh sát"],
 ["subject",2,"Môn học","My favourite subject is {w}.","Maths:môn Toán|English:môn tiếng Anh|Music:môn Âm nhạc|Art:môn Mĩ thuật|Science:môn Khoa học|Vietnamese:môn tiếng Việt|History:môn Lịch sử|Geography:môn Địa lí|PE:môn Thể dục"],
 ["verb",2,"Hoạt động (động từ)","I can {w}.","run:chạy|jump:nhảy|swim:bơi|read:đọc|write:viết|sing:hát|dance:nhảy múa|climb:leo trèo|draw:vẽ|cook:nấu ăn|ride:cưỡi, đạp (xe)|fly:bay"],
 ["transport",3,"Phương tiện","I go to school by {w}.","bus:xe buýt|train:tàu hỏa|plane:máy bay|motorbike:xe máy|bike:xe đạp|taxi:xe taxi|boat:con thuyền|coach:xe khách|underground:tàu điện ngầm"],
 ["ill",3,"Bệnh thường gặp","I have a/an {w}.","headache:đau đầu|toothache:đau răng|fever:sốt|cough:ho|stomach ache:đau bụng|sore throat:đau họng|earache:đau tai|backache:đau lưng"],
 ["town",3,"Địa điểm trong thành phố","Let's meet at the {w}.","hospital:bệnh viện|post office:bưu điện|supermarket:siêu thị|cinema:rạp chiếu phim|museum:bảo tàng|bus stop:bến xe buýt|pharmacy:hiệu thuốc|bookshop:hiệu sách|bakery:tiệm bánh|stadium:sân vận động"],
 ["feeling",3,"Cảm xúc","I feel {w} now.","happy:vui|sad:buồn|tired:mệt|hungry:đói|thirsty:khát|bored:chán|excited:hào hứng|angry:tức giận|scared:sợ hãi|worried:lo lắng"],
 ["season",3,"Mùa","I like {w} best.","spring:mùa xuân|summer:mùa hè|autumn:mùa thu|winter:mùa đông"],
 ["nature",3,"Thiên nhiên","We visited a beautiful {w}.","mountain:ngọn núi|river:dòng sông|beach:bãi biển|island:hòn đảo|forest:khu rừng|lake:cái hồ|cave:hang động|waterfall:thác nước|valley:thung lũng|desert:sa mạc"],
 ["sport",4,"Thể thao","He often plays {w}.","football:bóng đá|volleyball:bóng chuyền|badminton:cầu lông|chess:cờ vua|tennis:quần vợt|basketball:bóng rổ|table tennis:bóng bàn|baseball:bóng chày|golf:môn gôn"],
 ["tv",4,"Chương trình TV","I watched a {w} last night.","cartoon:phim hoạt hình|documentary:phim tài liệu|comedy:phim hài|game show:trò chơi truyền hình|talent show:chương trình tìm kiếm tài năng|weather forecast:bản tin dự báo thời tiết|horror film:phim kinh dị"],
 ["person",4,"Tính cách","My best friend is very {w}.","friendly:thân thiện|kind:tốt bụng|clever:thông minh|creative:sáng tạo|confident:tự tin|funny:hài hước|shy:nhút nhát|hard-working:chăm chỉ|patient:kiên nhẫn|generous:hào phóng|curious:tò mò|honest:trung thực"],
 ["home",4,"Kiểu nhà ở","They live in a/an {w}.","villa:biệt thự|flat:căn hộ|cottage:nhà nhỏ ở nông thôn|skyscraper:nhà chọc trời|houseboat:nhà thuyền|apartment:căn hộ chung cư|farmhouse:nhà ở trang trại"],
 ["cook",4,"Cách nấu ăn","First, {w} the vegetables.","boil:luộc|fry:rán, chiên|bake:nướng (bằng lò)|steam:hấp|chop:thái, băm|mix:trộn|peel:gọt vỏ|grill:nướng vỉ|stir:khuấy"],
 ["landmark",4,"Kì quan, danh thắng","It is a famous {w}.","temple:ngôi đền|pagoda:ngôi chùa|palace:cung điện|tower:tòa tháp|bridge:cây cầu|statue:bức tượng|castle:lâu đài|square:quảng trường"],
 ["disaster",5,"Thiên tai","The {w} destroyed many houses.","flood:lũ lụt|drought:hạn hán|earthquake:động đất|tornado:lốc xoáy|tsunami:sóng thần|landslide:sạt lở đất|storm:cơn bão|volcanic eruption:núi lửa phun trào"],
 ["env",5,"Vấn đề môi trường","{w} is a serious problem.","pollution:sự ô nhiễm|deforestation:nạn phá rừng|global warming:sự nóng lên toàn cầu|littering:xả rác bừa bãi|climate change:biến đổi khí hậu|overfishing:đánh bắt cá quá mức|acid rain:mưa a-xít"],
 ["tech",5,"Thiết bị công nghệ","I bought a new {w}.","smartphone:điện thoại thông minh|laptop:máy tính xách tay|tablet:máy tính bảng|printer:máy in|keyboard:bàn phím|speaker:cái loa|monitor:màn hình|charger:bộ sạc|webcam:camera máy tính"],
 ["job2",5,"Nghề nghiệp (nâng cao)","She works as a/an {w}.","architect:kiến trúc sư|journalist:nhà báo|mechanic:thợ máy|surgeon:bác sĩ phẫu thuật|lawyer:luật sư|accountant:kế toán|firefighter:lính cứu hỏa|plumber:thợ sửa ống nước|vet:bác sĩ thú y|tour guide:hướng dẫn viên du lịch"],
 ["feeling2",5,"Cảm xúc (nâng cao)","He felt {w} after the match.","frustrated:bực bội|delighted:vui mừng|embarrassed:xấu hổ|anxious:lo âu|relaxed:thư giãn|confused:bối rối|disappointed:thất vọng|proud:tự hào|exhausted:kiệt sức"],
 ["abstract",6,"Danh từ trừu tượng","{w} is very important to us.","independence:sự độc lập|responsibility:trách nhiệm|equality:sự bình đẳng|achievement:thành tựu|knowledge:kiến thức|confidence:sự tự tin|honesty:sự trung thực|freedom:sự tự do|patience:sự kiên nhẫn|creativity:sự sáng tạo"],
 ["edu",6,"Giáo dục","We talked about the {w}.","curriculum:chương trình học|scholarship:học bổng|tuition fee:học phí|degree:bằng đại học|certificate:chứng chỉ|lecture:bài giảng|semester:học kì|campus:khuôn viên trường|graduation:lễ tốt nghiệp"],
 ["work",6,"Việc làm","The {w} was mentioned in the letter.","interview:buổi phỏng vấn|salary:tiền lương|employer:người tuyển dụng|employee:nhân viên|applicant:người nộp đơn|promotion:sự thăng chức|colleague:đồng nghiệp|qualification:bằng cấp, trình độ|experience:kinh nghiệm"],
 ["science",6,"Khoa học – công nghệ","This {w} is changing the world.","invention:phát minh|experiment:thí nghiệm|research:nghiên cứu|satellite:vệ tinh|device:thiết bị|software:phần mềm|artificial intelligence:trí tuệ nhân tạo|discovery:khám phá"],
 ["verb2",6,"Động từ học thuật","","preserve:bảo tồn|reduce:giảm bớt|encourage:khuyến khích|achieve:đạt được|prevent:ngăn chặn|protect:bảo vệ|improve:cải thiện|develop:phát triển|consume:tiêu thụ"],
 ["health",6,"Sức khỏe","Doctors talk about {w} every day.","obesity:bệnh béo phì|nutrition:dinh dưỡng|diet:chế độ ăn|exercise:tập thể dục|hygiene:vệ sinh|stress:căng thẳng|immunity:khả năng miễn dịch|calories:lượng calo"]
];
// nhóm gần nghĩa: không lấy làm "từ khác loại" của nhau
const GRP={animal:"a",color:"c",number:"n",school:"s",schplace:"pl",family:"f",body:"b",food:"fd",fruit:"fd",toy:"t",room:"h",furniture:"h",home:"h",hobby:"act",verb:"act",sport:"act",cook:"act",verb2:"act",clothes:"cl",weather:"w",season:"w",day:"tm",month:"tm",country:"co",job:"j",job2:"j",work:"j",subject:"sb",edu:"sb",transport:"tr",ill:"hl",health:"hl",town:"pl",landmark:"h",feeling:"adj",feeling2:"adj",person:"adj",nature:"nt",disaster:"nt",env:"nt",tv:"tv",tech:"tc",science:"tc",abstract:"ab"};
const CATS=WB.map(([k,b,vi,tpl,s])=>({k,b,vi,tpl,g:GRP[k]||k,w:s.split("|").map(x=>{const i=x.indexOf(":");return{w:x.slice(0,i),m:x.slice(i+1)};})}));

/* ---------- RNG có hạt giống để "Đề số k" luôn cố định ---------- */
function mulberry(a){return function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
const hashS=s=>{let h=2166136261;for(const c of s){h^=c.charCodeAt(0);h=Math.imul(h,16777619);}return h>>>0;};
let rnd=Math.random;
const ri=(a,b)=>a+Math.floor(rnd()*(b-a+1));
const pk=a=>a[Math.floor(rnd()*a.length)];
const shuf=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;};
const mixQ=q=>{if(q.f||!q.o)return q;const ord=shuf(q.o.map((_,i)=>i));return{...q,o:ord.map(i=>q.o[i]),a:ord.indexOf(q.a)};};
const keyOf=q=>q.key||(q.q+"|"+(q.o||[]).join("|"));
const esc=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;");

/* chọn nhóm từ phù hợp băng lớp: ưu tiên nhóm của đúng băng, lẫn nhóm thấp hơn 1–2 băng */
function catsFor(band,lvl){const c=CATS.filter(c=>c.b<=band&&c.b>=band-2);const top=c.filter(c=>c.b===band);return lvl>=3&&top.length?[...top,...top,...c]:c;}
function wordsOf(band,lvl,minLen){const out=[];catsFor(band,lvl).forEach(c=>c.w.forEach(x=>{if(!minLen||x.w.replace(/[^a-z]/gi,"").length>=minLen)out.push({...x,c});}));return out;}

/* ---------- Bộ sinh câu hỏi từ vựng – chính tả ---------- */
const GEN={
 // nghĩa tiếng Việt -> tiếng Anh
 mean(band,lvl){const c=pk(catsFor(band,lvl).filter(c=>c.w.length>=4)),ws=shuf(c.w).slice(0,4),x=ws[0];
  const q=band>=5&&rnd()<.5?{q:`Từ <b>${esc(x.w)}</b> có nghĩa là gì?`,o:ws.map(w=>w.m)}:{q:`“${esc(x.m)}” trong tiếng Anh là:`,o:ws.map(w=>w.w)};
  return mixQ({t:"Từ vựng",d:c.vi,...q,a:0,lv:1,wd:x.w,h:`Nhóm từ “${c.vi.toLowerCase()}”.`,s:[`${x.w} = ${x.m}.`,...ws.slice(1).map(w=>`${w.w} = ${w.m}`)],m:"Học từ theo nhóm chủ đề giúp nhớ lâu và loại trừ đáp án nhanh."});},
 // từ khác loại
 odd(band,lvl){const cs=catsFor(band,lvl).filter(c=>c.w.length>=3);const A=pk(cs),B=pk(cs.filter(c=>c.g!==A.g));if(!B)return null;
  const three=shuf(A.w).slice(0,3),odd=pk(B.w),opts=[odd,...three];
  return mixQ({t:"Từ vựng",d:"Chọn từ khác loại",q:"Choose the odd one out. <i>(Chọn từ khác loại.)</i>",o:opts.map(w=>w.w),a:0,lv:2,key:"odd|"+opts.map(w=>w.w).sort().join("|"),h:"Tìm điểm chung của 3 từ trước.",s:[`${three.map(w=>w.w).join(", ")} đều thuộc nhóm “${A.vi.toLowerCase()}”.`,`${odd.w} (${odd.m}) thuộc nhóm “${B.vi.toLowerCase()}”.`],m:"Dạng “odd one out”: dịch nghĩa từng từ rồi xếp nhóm."});},
 // điền chữ cái còn thiếu
 miss(band,lvl){const L0=band<=1?3:band<=3?4:6;const pool=wordsOf(band,lvl,L0).filter(x=>/^[A-Za-z][A-Za-z -]*$/.test(x.w));const x=pk(pool);if(!x)return null;
  const w=x.w,idx=[...w].map((ch,i)=>/[a-z]/i.test(ch)&&i>0?i:-1).filter(i=>i>=0);
  const nb=Math.min(idx.length-1,(lvl<=1?1:lvl<=3?2:3)+(w.length>=9?1:0));const pos=shuf(idx).slice(0,Math.max(1,nb)).sort((a,b)=>a-b);
  const shown=[...w].map((ch,i)=>pos.includes(i)?"_":ch).join(" ").replace(/   /g,"  /  "),miss=pos.map(i=>w[i]).join("");
  return{wd:w,t:"Chính tả",d:"Điền chữ cái còn thiếu",q:`Điền chữ cái còn thiếu để được từ đúng: <b style="letter-spacing:.08em">${esc(shown)}</b> <i>(${esc(x.m)})</i>`,f:true,ci:true,fl:"Gõ cả từ hoặc chỉ các chữ cái còn thiếu",a:w,alt:[miss],lv:nb>=2?2:1,h:`Từ có ${w.replace(/[^a-z]/gi,"").length} chữ cái, nghĩa là “${x.m}”.`,s:[`Chữ còn thiếu: ${miss.split("").join(", ")}.`,`Từ đúng: ${w}.`],m:"Đọc to từ đó và nghe âm của từng chữ để đoán chữ còn thiếu."};},
 // sắp xếp chữ cái
 ana(band,lvl){const L0=band<=1?3:band<=3?4:5,L1=band<=1?6:band<=3?8:12;const pool=wordsOf(band,lvl,L0).filter(x=>/^[a-z]+$/i.test(x.w)&&x.w.length<=L1);const x=pk(pool);if(!x)return null;
  const w=x.w;let s;for(let k=0;k<9;k++){s=shuf([...w.toLowerCase()]);if(s.join("")!==w.toLowerCase())break;}
  return{wd:w,t:"Chính tả",d:"Sắp xếp chữ cái",q:`Sắp xếp các chữ cái thành từ có nghĩa: <b style="letter-spacing:.06em">${s.join(" / ")}</b> <i>(${esc(x.m)})</i>`,f:true,ci:true,fl:"Gõ từ tiếng Anh",a:w,lv:w.length>=7?3:2,h:`Từ có nghĩa “${x.m}”, bắt đầu bằng chữ “${w[0]}”.`,s:[`Từ đúng: ${w}.`],m:"Tìm chữ cái đầu và các cụm quen thuộc (th, sh, ch, ee, oo…) trước."};},
 // điền từ vào câu
 fill(band,lvl){const c=pk(catsFor(band,lvl).filter(c=>c.tpl&&c.tpl.includes("{w}")));const x=pk(c.w);let tpl=c.tpl;
  if(tpl.includes("a/an {w}"))tpl=tpl.replace("a/an {w}",(/^[aeiou]/i.test(x.w)?"an":"a")+" {w}");
  const sent=tpl.replace("{w}","_____");
  return{wd:x.w,t:"Từ vựng",d:"Hoàn thành câu",q:`Complete the sentence: <b>${esc(sent)}</b> <i>(${esc(x.m)})</i>`,f:true,ci:true,fl:"Gõ từ tiếng Anh còn thiếu",a:x.w,lv:x.w.length>=8?3:2,h:`Từ cần điền nghĩa là “${x.m}”.`,s:[`${tpl.replace("{w}",x.w)}`],m:"Viết đúng chính tả từng chữ cái; không cần viết hoa."};},
 // chọn từ viết đúng chính tả
 spell(band,lvl){const pool=wordsOf(band,lvl,band<=2?4:6).filter(x=>/^[a-z]+$/i.test(x.w));const x=pk(pool);if(!x)return null;const w=x.w,lw=w.toLowerCase(),real=new Set(CATS.flatMap(c=>c.w.map(y=>y.w.toLowerCase())));
  const muts=[s=>{const i=ri(1,s.length-2);return s.slice(0,i)+s[i+1]+s[i]+s.slice(i+2);},s=>{const i=ri(1,s.length-1);return s.slice(0,i)+s.slice(i+1);},s=>{const i=ri(1,s.length-1);return s.slice(0,i)+s[i]+s.slice(i);},s=>{const V="aeiou",i=[...s].map((c,k)=>V.includes(c)&&k>0?k:-1).filter(k=>k>=0);if(!i.length)return s;const k=pk(i);return s.slice(0,k)+pk([...V].filter(v=>v!==s[k]))+s.slice(k+1);}];
  const wr=new Set();for(let t=0;t<40&&wr.size<3;t++){const m=pk(muts)(lw);if(m!==lw&&!real.has(m))wr.add(m);}if(wr.size<3)return null;
  const cap=s=>w[0]===w[0].toUpperCase()?s[0].toUpperCase()+s.slice(1):s;
  return mixQ({wd:w,t:"Chính tả",d:"Chọn từ viết đúng",q:`Which word is spelled correctly? <i>(${esc(x.m)})</i>`,o:[w,...[...wr].map(cap)],a:0,lv:2,h:"Đọc chậm từng từ, so từng chữ cái.",s:[`Từ đúng: ${w} – ${x.m}.`],m:"Lỗi chính tả hay gặp: đảo chữ, thiếu chữ, gấp đôi chữ, sai nguyên âm."});}
};

/* ---------- Ngữ pháp – tình huống: [độ khó 1–3, câu, [đáp án đúng trước], giải thích, ghi nhớ] ---------- */
const GB=[
/* lớp 1–2 */[
[1,"What ___ your name?",["is","are","am"],"Đi với “your name” (số ít) dùng “is”.","What is = What's."],
[1,"How old are you? – I'm ___ .",["seven","fine","Nam"],"Hỏi tuổi thì trả lời bằng số tuổi.","How old…? = Bao nhiêu tuổi?"],
[1,"___ is this? – It's a book.",["What","Who","How"],"Hỏi đồ vật dùng “What”.","Who hỏi người, What hỏi vật."],
[2,"This is ___ apple.",["an","a","two"],"“apple” bắt đầu bằng nguyên âm a nên dùng “an”.","an + từ bắt đầu bằng âm nguyên âm (a, e, i, o, u)."],
[1,"I ___ a cat.",["have","has","am"],"Chủ ngữ “I” đi với “have”.","I/you/we/they have; he/she/it has."],
[1,"How are you? – I'm ___, thank you.",["fine","five","Mai"],"Hỏi thăm sức khỏe: I'm fine.","How are you? = Bạn khỏe không?"],
[1,"Is it a pen? – Yes, it ___ .",["is","isn't","are"],"Trả lời “Yes” thì dùng dạng khẳng định “it is”.","Yes, it is. / No, it isn't."],
[2,"These are my ___ .",["books","book","a book"],"“These are” đi với danh từ số nhiều.","this/that + số ít; these/those + số nhiều."],
[1,"Who is she? – She's my ___ .",["sister","brother","father"],"“She” là nữ, nên chọn “sister”.","he = bạn nam; she = bạn nữ."],
[1,"Can you swim? – Yes, I ___ .",["can","can't","do"],"Câu hỏi với “Can” trả lời bằng “can”.","Yes, I can. / No, I can't."],
[1,"What colour is it? – It's ___ .",["red","a pen","ten"],"Hỏi màu thì trả lời bằng màu sắc.","colour = màu sắc."],
[2,"Let's ___ football.",["play","plays","playing"],"Sau “Let's” dùng động từ nguyên mẫu.","Let's + động từ nguyên mẫu."],
[1,"Good ___ ! (lời chào buổi sáng)",["morning","night","evening"],"Chào buổi sáng: Good morning.","Good night chỉ dùng khi chúc ngủ ngon."],
[1,"How many cats? – ___ cats.",["Three","Red","Big"],"How many hỏi số lượng.","How many = bao nhiêu (đếm được)."],
[2,"I like ___ .",["bananas","banana is","a bananas"],"Nói thích một loại quả nói chung, dùng số nhiều.","I like + danh từ số nhiều."],
[1,"Sit ___ , please.",["down","up","on"],"Sit down = ngồi xuống.","Stand up = đứng lên."],
[1,"Where is the ball? – It's ___ the box.",["in","at","of"],"Ở trong hộp: in the box.","in = trong, on = trên, under = dưới."],
[1,"He ___ my father.",["is","am","are"],"Chủ ngữ “He” đi với “is”.","I am; he/she/it is; we/you/they are."],
[1,"They ___ my friends.",["are","is","am"],"“They” đi với “are”.","They are = They're."],
[1,"Goodbye. – ___ you later.",["See","Look","Meet"],"Câu chào tạm biệt: See you later.","See you = Hẹn gặp lại."],
[2,"I have two ___ .",["hands","hand","a hand"],"Số 2 trở lên thêm “s”.","one hand, two hands."],
[2,"Look ___ the board, please.",["at","on","in"],"Look at = nhìn vào.","Look at + vật được nhìn."]],
/* lớp 3 */[
[1,"What's ___ name? – Her name is Linda.",["her","his","my"],"Câu trả lời dùng “Her” nên hỏi “her name”.","his = của bạn nam; her = của bạn nữ."],
[2,"How do you spell your name? – ___",["L-I-N-D-A.","I'm Linda.","Yes, I do."],"“Spell” là đánh vần từng chữ cái.","spell = đánh vần."],
[1,"___ do you play at break time? – I play badminton.",["What","Where","Who"],"Hỏi chơi trò gì dùng “What”.","break time = giờ ra chơi."],
[2,"Is your school big? – No, it ___ . It's small.",["isn't","is","aren't"],"Trả lời “No” với “it” dùng “isn't”.","No, it isn't."],
[1,"May I ___ in? – Yes, you can.",["come","comes","coming"],"Sau “May I” là động từ nguyên mẫu.","May I…? = Em có thể…?"],
[2,"There ___ two bedrooms in my house.",["are","is","am"],"“two bedrooms” số nhiều nên dùng “There are”.","There is + số ít; There are + số nhiều."],
[1,"There ___ a sofa in the living room.",["is","are","be"],"“a sofa” số ít.","There is a…"],
[2,"Where are the books? – ___ on the table.",["They're","It's","This is"],"“the books” số nhiều nên thay bằng “They”.","Hỏi “Where are…” thì đáp “They're…”."],
[2,"How many pencils ___ you have?",["do","does","are"],"Chủ ngữ “you” dùng trợ động từ “do”.","How many + danh từ số nhiều + do/does…?"],
[2,"My brother likes ___ .",["swimming","swims","to swimming"],"Sau “like” dùng V-ing để nói sở thích.","like + V-ing."],
[1,"What's the weather like? – It's ___ .",["sunny","sun","a sunny"],"Sau “It's” dùng tính từ chỉ thời tiết.","sun (mặt trời) → sunny (có nắng)."],
[3,"Whose bag is this? – It's ___ .",["Mai's","Mai","of Mai"],"Sở hữu của người: tên + 's.","Mai's bag = cặp của Mai."],
[2,"Don't ___ in class!",["talk","talks","talking"],"Câu mệnh lệnh phủ định: Don't + động từ nguyên mẫu.","Don't + V."],
[1,"My mother is ___ the kitchen.",["in","on","at"],"Trong phòng: in the kitchen.","in + phòng/nơi có không gian bao quanh."],
[3,"She is ___ .",["eight years old","eight year old","eights years old"],"Số tuổi từ 2 trở lên: years old.","I'm eight years old."],
[1,"What are these? – ___ are kites.",["They","It","This"],"“these” số nhiều, trả lời bằng “They”.","What are these/those? – They are…"],
[2,"I like ___ because they're funny.",["monkeys","monkey","a monkey"],"“they're” cho biết danh từ ở số nhiều.","Nói thích con vật: I like + số nhiều."],
[1,"Who's that? – ___ my grandfather.",["He's","She's","It's"],"Grandfather là nam: He's.","grandfather = ông."],
[2,"The cat is ___ the bed.",["under","in front","between"],"“in front” thiếu “of”, “between” cần hai vật.","in front of = phía trước; between A and B."],
[1,"What's your favourite ___? – It's Music.",["subject","colour","food"],"Music là môn học.","subject = môn học."],
[2,"___ you have a pet? – Yes, I do.",["Do","Are","Is"],"Trả lời “I do” nên câu hỏi bắt đầu bằng “Do”.","Do you have…? – Yes, I do."],
[3,"My sister ___ long hair.",["has","have","is"],"Chủ ngữ “My sister” (she) dùng “has”.","she/he has."]],
/* lớp 4 */[
[1,"Where are you from? – I'm from ___ .",["Japan","Japanese","Japans"],"Sau “from” là tên nước.","Japan (nước) – Japanese (người/quốc tịch)."],
[2,"What nationality are you? – I'm ___ .",["Vietnamese","Vietnam","Viet"],"Hỏi quốc tịch: trả lời bằng tính từ quốc tịch.","nationality = quốc tịch."],
[1,"What day is it today? – It's ___ .",["Monday","May","morning"],"Hỏi thứ: trả lời bằng thứ trong tuần.","day = thứ; date = ngày tháng."],
[2,"When's your birthday? – It's ___ the fifth of March.",["on","in","at"],"Ngày cụ thể dùng “on”.","on + ngày; in + tháng/năm."],
[1,"We have English ___ Mondays and Fridays.",["on","in","at"],"Trước thứ dùng “on”.","on Monday(s)."],
[2,"What does your father do? – He's ___ engineer.",["an","a","the"],"“engineer” bắt đầu bằng nguyên âm e.","a teacher, an engineer."],
[1,"What time is it? – It's ___ .",["seven o'clock","seven clock","o'clock seven"],"Giờ đúng: số + o'clock.","It's 7 o'clock."],
[1,"I get up ___ six o'clock.",["at","on","in"],"Trước giờ dùng “at”.","at + giờ."],
[2,"Where ___ you yesterday? – I was at home.",["were","was","are"],"“yesterday” là quá khứ; “you” đi với “were”.","I/he/she was; you/we/they were."],
[2,"She ___ to the zoo last Sunday.",["went","goes","go"],"“last Sunday” là quá khứ.","go → went."],
[2,"What did you do yesterday? – I ___ my homework.",["did","do","does"],"Trả lời quá khứ: did.","do → did."],
[1,"Can you play the piano? – No, I ___ .",["can't","don't","isn't"],"Trả lời câu hỏi với “Can”.","No, I can't."],
[2,"My sister ___ to music every evening.",["listens","listen","listening"],"Hiện tại đơn, chủ ngữ số ít thêm “s”.","every evening → thì hiện tại đơn."],
[2,"What is he doing? – He ___ a picture.",["is drawing","draws","draw"],"Hỏi “is … doing” thì đáp bằng thì hiện tại tiếp diễn.","be + V-ing."],
[1,"Would you like some milk? – Yes, ___ .",["please","I do","I like"],"Đồng ý lời mời: Yes, please.","No, thank you = từ chối lịch sự."],
[1,"How much is the T-shirt? – It's ___ .",["seventy thousand dong","a red one","in the box"],"How much hỏi giá tiền.","How much is…? = … giá bao nhiêu?"],
[3,"There ___ some water in the bottle.",["is","are","be"],"“water” không đếm được, dùng “is”.","Danh từ không đếm được dùng như số ít."],
[1,"Why do you like Maths? – ___ it's interesting.",["Because","So","But"],"Hỏi “Why” trả lời bằng “Because”.","Why…? – Because…"],
[2,"What's the date today? – It's the ___ of October.",["second","two","twice"],"Ngày trong tháng dùng số thứ tự.","first, second, third, fourth…"],
[2,"My friend is good ___ singing.",["at","in","on"],"be good at = giỏi về.","be good at + V-ing/danh từ."],
[3,"Which subject ___ she like?",["does","do","is"],"Chủ ngữ “she”: trợ động từ “does”.","does + she + V nguyên mẫu."],
[2,"What does she look like? – She's ___ .",["tall and slim","a teacher","at home"],"“look like” hỏi về ngoại hình.","What does she look like? = Cô ấy trông thế nào?"],
[3,"How often do you ___ English? – Four times a week.",["have","has","having"],"Sau “do you” là động từ nguyên mẫu.","How often = bao lâu một lần."]],
/* lớp 5 */[
[2,"Where do you live? – I live ___ 105 Le Loi Street.",["at","in","on"],"Địa chỉ có số nhà dùng “at”.","at + số nhà; in + thành phố; on + tên phố."],
[1,"What ___ you do last weekend? – I went camping.",["did","do","were"],"“last weekend” – quá khứ.","Did + S + V?"],
[2,"Next Sunday, we ___ visit Ha Long Bay.",["are going to","going to","go to"],"Dự định tương lai: be going to + V.","be going to + V nguyên mẫu."],
[2,"What will the weather be like tomorrow? – It ___ sunny.",["will be","is being","was"],"“tomorrow” – tương lai: will be.","will + V nguyên mẫu."],
[1,"What's the matter with you? – I've got a ___ .",["headache","head","hurt"],"Hỏi bị làm sao: trả lời bằng tên bệnh.","headache = đau đầu."],
[2,"You should ___ to the dentist.",["go","going","to go"],"Sau “should” dùng V nguyên mẫu.","should + V = nên."],
[1,"How do you go to school? – I go ___ bike.",["by","on","with"],"Phương tiện: by + phương tiện.","by bus, by bike (nhưng on foot)."],
[2,"An elephant is ___ than a horse.",["bigger","big","biggest"],"So sánh hơn có “than”.","big → bigger (gấp đôi g)."],
[2,"Fansipan is the ___ mountain in Vietnam.",["highest","higher","high"],"So sánh nhất: the + -est.","high → higher → the highest."],
[2,"How far is it from your house to school? – It's about two ___ .",["kilometres","hours","times"],"How far hỏi khoảng cách.","How far = bao xa."],
[1,"What would you like to be in the future? – I'd like to ___ a doctor.",["be","being","am"],"would like to + V nguyên mẫu.","I'd like to be… = Tôi muốn trở thành…"],
[2,"Don't play with the knife. You may ___ yourself.",["cut","cuts","cutting"],"Sau “may” dùng V nguyên mẫu.","may/can/should + V."],
[2,"How often do you go swimming? – ___ a week.",["Twice","Two","Second"],"Hai lần: twice.","once, twice, three times."],
[2,"Were you at the party yesterday? – No, I ___ .",["wasn't","weren't","didn't"],"Chủ ngữ “I” dùng “was”.","No, I wasn't."],
[3,"The story is very ___ . I like it a lot.",["interesting","interested","interest"],"Mô tả câu chuyện (vật) dùng -ing.","-ing: tính chất của vật; -ed: cảm xúc của người."],
[2,"There isn't ___ milk in the fridge.",["any","some","many"],"Câu phủ định dùng “any”.","some: khẳng định; any: phủ định, nghi vấn."],
[2,"How ___ water do you drink every day?",["much","many","often"],"“water” không đếm được dùng “much”.","How many + đếm được; How much + không đếm được."],
[1,"Turn left. The post office is ___ your right.",["on","in","at"],"Bên phải: on your right.","on the left/right."],
[2,"What did you see at the zoo? – I ___ some tigers.",["saw","see","seen"],"Quá khứ của see là saw.","see – saw – seen."],
[2,"My father usually ___ the newspaper in the morning.",["reads","read","reading"],"“usually” – hiện tại đơn, chủ ngữ số ít.","he/she + V-s/es."],
[2,"Last summer, my family ___ a trip to Phu Quoc.",["had","has","have"],"“Last summer” – quá khứ.","have → had."],
[3,"She is the ___ student in my class.",["best","better","good"],"So sánh nhất của good là best.","good – better – the best."],
[3,"It's very cold. You ___ put on your jacket.",["should","shouldn't","mustn't"],"Trời lạnh thì nên mặc áo khoác.","should = nên; shouldn't = không nên."]],
/* lớp 6–7 */[
[1,"My house is ___ the bakery and the pharmacy.",["between","next","opposite to"],"between A and B = ở giữa A và B.","next to, opposite (không có “to”)."],
[1,"She ___ television every evening.",["watches","watch","is watching"],"Thói quen: hiện tại đơn.","watch → watches."],
[2,"Look! The children ___ in the garden.",["are playing","play","plays"],"“Look!” – đang xảy ra.","Look!/Listen!/now → hiện tại tiếp diễn."],
[3,"There ___ some milk and two eggs on the table.",["is","are","be"],"Danh từ đứng ngay sau “there” là “milk” (không đếm được).","There is/are chia theo danh từ đứng gần nhất."],
[2,"Ha Noi is ___ than Hue.",["bigger","more big","biggest"],"Tính từ ngắn: thêm -er.","big → bigger."],
[2,"You ___ wear a helmet when you ride a motorbike.",["must","mustn't","needn't"],"Quy định bắt buộc.","must = phải; mustn't = cấm."],
[1,"We ___ to Da Lat last summer.",["went","go","have gone"],"Mốc quá khứ “last summer”.","Có thời gian xác định ở quá khứ → quá khứ đơn."],
[3,"I ___ never ___ to London.",["have / been","has / been","did / go"],"“never” + trải nghiệm: hiện tại hoàn thành.","have/has + V3."],
[2,"How long have you lived here? – ___ 2020.",["Since","For","In"],"Mốc thời gian dùng “since”.","since + mốc; for + khoảng."],
[1,"My brother is interested ___ collecting stamps.",["in","on","at"],"be interested in = thích, quan tâm.","be interested in + V-ing."],
[1,"Would you like to go to the cinema? – ___",["I'd love to.","Yes, I would like.","No, I don't."],"Nhận lời mời: I'd love to.","Từ chối: I'm sorry, I can't."],
[2,"If it rains, we ___ at home.",["will stay","stay","stayed"],"Câu điều kiện loại 1.","If + hiện tại đơn, S + will + V."],
[2,"He is ___ boy in the class.",["the tallest","taller","the taller"],"So sánh nhất trong một nhóm.","the + adj-est."],
[3,"I don't like coffee, and my sister doesn't, ___ .",["either","too","so"],"Đồng tình phủ định dùng “either”.","too: khẳng định; either: phủ định."],
[1,"It ___ in Sa Pa last winter.",["snowed","snows","is snowing"],"“last winter” – quá khứ.","snow → snowed."],
[1,"___ do you go to the dentist? – Twice a year.",["How often","How long","How much"],"Hỏi tần suất.","How often = bao lâu một lần."],
[2,"Mai enjoys ___ comics in her free time.",["reading","to read","read"],"enjoy + V-ing.","enjoy/like/love/hate + V-ing."],
[1,"We should save water ___ it is precious.",["because","so","but"],"Nêu lí do: because.","because + mệnh đề."],
[3,"My mum bought ___ eggs at the market.",["a dozen","a dozens","dozen of"],"a dozen + danh từ số nhiều (không có of).","a dozen = 12."],
[2,"Children ___ go to bed late. It's bad for their health.",["shouldn't","should","must"],"Có hại thì không nên.","shouldn't + V."],
[2,"The film was so ___ that I fell asleep.",["boring","bored","bore"],"Bộ phim (vật) gây chán: boring.","-ing: tính chất; -ed: cảm xúc."],
[2,"Lan finds making models ___ .",["relaxing","relaxed","relax"],"find + tân ngữ + tính từ (-ing mô tả hoạt động).","find something + adj."],
[1,"How ___ sugar do we need?",["much","many","long"],"sugar không đếm được.","How much + danh từ không đếm được."],
[3,"This is the first time I ___ sushi.",["have eaten","ate","eat"],"This is the first time + hiện tại hoàn thành.","the first time + S + have/has + V3."]],
/* lớp 8–9 */[
[3,"I'm looking forward to ___ you.",["seeing","see","to see"],"“to” trong look forward to là giới từ, sau đó dùng V-ing.","look forward to + V-ing."],
[2,"She suggested ___ to the museum.",["going","to go","go"],"suggest + V-ing.","suggest doing sth."],
[2,"If I ___ you, I would study harder.",["were","am","will be"],"Câu điều kiện loại 2 (không có thật), dùng “were” cho mọi ngôi.","If + V2/were, S + would + V."],
[2,"I wish I ___ speak Japanese.",["could","can","will"],"Ước điều trái hiện tại: lùi thì.","wish + S + V2/could."],
[2,"The bridge ___ in 2015.",["was built","built","is built"],"Cây cầu được xây – bị động, quá khứ.","was/were + V3."],
[2,"He said that he ___ tired.",["was","is","will be"],"Câu gián tiếp lùi thì.","is → was."],
[1,"The man ___ lives next door is a doctor.",["who","which","whose"],"Thay cho người, làm chủ ngữ: who.","who: người; which: vật."],
[3,"Hue, ___ was once the capital, is famous for its citadel.",["which","that","who"],"Mệnh đề có dấu phẩy không dùng “that”.","Mệnh đề không xác định: which/who, không dùng that."],
[2,"___ it rained heavily, they still went to school.",["Although","Because","Despite"],"Hai ý trái ngược, sau là mệnh đề.","Although + mệnh đề; Despite + danh từ/V-ing."],
[3,"Despite ___ tired, she finished the work.",["being","she was","be"],"Despite + V-ing.","Despite/In spite of + V-ing/N."],
[1,"She has been learning English ___ five years.",["for","since","in"],"Khoảng thời gian dùng “for”.","for + khoảng; since + mốc."],
[3,"By the time we arrived, the train ___ .",["had left","has left","left"],"Hành động xảy ra trước một mốc quá khứ: quá khứ hoàn thành.","had + V3."],
[2,"You'd better ___ a coat. It's cold.",["wear","to wear","wearing"],"had better + V nguyên mẫu.","'d better = had better."],
[3,"Let's go out, ___ ?",["shall we","will we","don't we"],"Câu hỏi đuôi của Let's là shall we.","Let's…, shall we?"],
[3,"Neither my father nor my brothers ___ coffee.",["drink","drinks","is drinking"],"Chia theo chủ ngữ gần nhất “my brothers”.","Neither A nor B + động từ chia theo B."],
[2,"The more you practise, the ___ you become.",["better","good","best"],"So sánh kép.","The more…, the + so sánh hơn…"],
[1,"Please turn ___ the lights when you leave the room.",["off","on","up"],"Tắt đèn: turn off.","turn on = bật; turn off = tắt."],
[2,"My grandmother used ___ in a small village.",["to live","living","live"],"Thói quen/trạng thái trong quá khứ.","used to + V."],
[2,"It is necessary for us ___ the environment.",["to protect","protecting","protect"],"It is + adj + (for sb) + to V.","It's important/necessary to + V."],
[1,"I don't know ___ to solve this problem.",["how","what","which"],"Cách làm: how to.","how to + V = cách làm gì."],
[3,"Students ___ homework is late will lose points.",["whose","who","which"],"Sở hữu: whose + danh từ.","whose = của người/vật đó."],
[3,"She asked me where I ___ .",["lived","live","do live"],"Câu hỏi gián tiếp: không đảo ngữ, lùi thì.","asked + where + S + V (lùi thì)."],
[2,"He isn't good at Maths, ___ ?",["is he","isn't he","does he"],"Vế trước phủ định → đuôi khẳng định.","isn't…, is he?"],
[2,"Tet is a time ___ families get together.",["when","where","which"],"Thay cho danh từ chỉ thời gian.","when = time; where = place."]],
/* lớp 10–12 */[
[3,"Not until he got home ___ that he had lost his wallet.",["did he realise","he realised","he did realise"],"Not until… đứng đầu câu → đảo ngữ ở mệnh đề chính.","Not until + mốc + trợ động từ + S + V."],
[3,"Had I known about the meeting, I ___ it.",["would have attended","would attend","had attended"],"Đảo ngữ câu điều kiện loại 3.","Had + S + V3, S + would have + V3."],
[3,"The project, ___ last year, is now complete.",["started","starting","was started"],"Rút gọn mệnh đề quan hệ bị động bằng V3.","which was started → started."],
[2,"She is used to ___ up early.",["getting","get","got"],"be used to + V-ing = quen với.","used to + V: thói quen cũ."],
[3,"It's high time we ___ action to protect the environment.",["took","take","will take"],"It's high time + S + V2.","Đã đến lúc phải làm gì."],
[2,"The number of students ___ increased.",["has","have","are"],"“The number of” → chia số ít.","A number of + số nhiều; The number of + số ít."],
[3,"No sooner had he arrived ___ it started to rain.",["than","when","then"],"Cấu trúc No sooner… than.","Hardly… when; No sooner… than."],
[2,"He denied ___ the window.",["breaking","to break","break"],"deny + V-ing.","deny/admit/avoid + V-ing."],
[3,"I'd rather you ___ smoke here.",["didn't","don't","won't"],"would rather + S + V2 (mong ai đó làm ở hiện tại).","I'd rather you + V2."],
[3,"The more carefully you drive, ___ accidents you will have.",["the fewer","the less","fewer"],"accidents đếm được → fewer; so sánh kép cần “the”.","fewer + đếm được; less + không đếm được."],
[3,"She is said ___ a famous singer when she was young.",["to have been","to be","being"],"Bị động khách quan, việc xảy ra trước → to have + V3.","S + is said + to have V3."],
[1,"Students are encouraged to take part ___ volunteer activities.",["in","on","at"],"take part in = tham gia.","take part in = participate in."],
[3,"If she had taken the medicine yesterday, she ___ better now.",["would feel","would have felt","will feel"],"Điều kiện hỗn hợp: quá khứ → kết quả hiện tại.","If + had V3, S + would + V (now)."],
[1,"Make sure you ___ the door before you leave.",["lock","locked","locking"],"make sure + S + V hiện tại.","Make sure (that) + mệnh đề."],
[3,"Without your help, I ___ this project last month.",["couldn't have finished","can't finish","didn't finish"],"Giả định trái quá khứ.","Without + N, S + couldn't have + V3."],
[2,"AI ___ to change many aspects of our lives.",["is expected","expects","is expecting"],"AI được kì vọng – bị động.","be expected to + V."],
[2,"Each of the students ___ a laptop.",["has","have","are having"],"Each of + số nhiều → động từ số ít.","Each/Every → số ít."],
[3,"Hardly ___ the door when the phone rang.",["had I closed","I had closed","did I close"],"Hardly đứng đầu → đảo ngữ với quá khứ hoàn thành.","Hardly had S V3 when S V2."],
[1,"She apologized ___ being late.",["for","about","to"],"apologize for + V-ing.","apologize to sb for sth."],
[2,"The job requires good ___ skills.",["communication","communicate","communicative"],"Danh từ ghép: communication skills.","N + N: communication skills."],
[2,"We need to cut ___ on plastic use.",["down","off","up"],"cut down on = cắt giảm.","cut down on = reduce."],
[2,"He is the man ___ car was stolen.",["whose","who","whom"],"Sở hữu: whose car.","whose + N."],
[2,"___ the bad weather, the match went ahead.",["Despite","Although","Because"],"Sau là cụm danh từ, nghĩa nhượng bộ.","Despite + N; Although + mệnh đề."],
[3,"It was not until 1975 ___ the country was reunified.",["that","when","which"],"Cấu trúc It was not until… that…","It was not until + mốc + that + mệnh đề."]]];

/* Phát âm, trọng âm (từ lớp 6) – [độ khó, [đáp án đúng trước], giải thích] */
const PR={4:[
[1,["n<u>a</u>me","c<u>a</u>t","h<u>a</u>t","m<u>a</u>p"],"name /eɪ/; các từ còn lại /æ/."],
[1,["f<u>oo</u>d","b<u>oo</u>k","l<u>oo</u>k","g<u>oo</u>d"],"food /uː/; các từ còn lại /ʊ/."],
[2,["table<u>s</u>","hous<u>es</u>","box<u>es</u>","class<u>es</u>"],"tables /z/; các từ còn lại /ɪz/."],
[2,["play<u>ed</u>","want<u>ed</u>","need<u>ed</u>","visit<u>ed</u>"],"played /d/; các từ còn lại /ɪd/ (tận cùng t, d)."],
[1,["k<u>i</u>te","s<u>i</u>t","b<u>i</u>g","s<u>i</u>ng"],"kite /aɪ/; các từ còn lại /ɪ/."],
[1,["<u>c</u>ity","<u>c</u>ar","<u>c</u>at","<u>c</u>ome"],"city /s/; các từ còn lại /k/."],
[1,["h<u>o</u>me","h<u>o</u>t","st<u>o</u>p","d<u>o</u>g"],"home /əʊ/; các từ còn lại /ɒ/."],
[2,["p<u>u</u>t","b<u>u</u>s","s<u>u</u>n","c<u>u</u>p"],"put /ʊ/; các từ còn lại /ʌ/."],
[2,["play<u>ed</u>","wash<u>ed</u>","stopp<u>ed</u>","watch<u>ed</u>"],"played /d/; các từ còn lại /t/."],
[2,["<u>th</u>is","<u>th</u>ink","<u>th</u>ree","<u>th</u>ank"],"this /ð/; các từ còn lại /θ/."],
[2,["h<u>ea</u>d","b<u>ea</u>ch","t<u>ea</u>ch","m<u>ea</u>t"],"head /e/; các từ còn lại /iː/."],
[3,["<u>ch</u>emistry","<u>ch</u>air","<u>ch</u>ild","<u>ch</u>eese"],"chemistry /k/; các từ còn lại /tʃ/."],
[2,["pen<u>s</u>","book<u>s</u>","cat<u>s</u>","map<u>s</u>"],"pens /z/; các từ còn lại /s/."],
[1,["m<u>e</u>","b<u>e</u>d","t<u>e</u>n","r<u>e</u>d"],"me /iː/; các từ còn lại /e/."]],
5:[
[2,["f<u>a</u>ther","n<u>a</u>ture","ch<u>a</u>nge","t<u>a</u>ke"],"father /ɑː/; các từ còn lại /eɪ/."],
[2,["<u>h</u>our","<u>h</u>ouse","<u>h</u>appy","<u>h</u>ot"],"hour: h câm."],
[2,["f<u>or</u>k","w<u>or</u>k","w<u>or</u>d","w<u>or</u>ld"],"fork /ɔː/; các từ còn lại /ɜː/."],
[2,["decid<u>ed</u>","laugh<u>ed</u>","kiss<u>ed</u>","fix<u>ed</u>"],"decided /ɪd/; các từ còn lại /t/."],
[3,["<u>s</u>ugar","<u>s</u>ay","<u>s</u>it","<u>s</u>ee"],"sugar /ʃ/; các từ còn lại /s/."],
[2,["c<u>o</u>me","cl<u>o</u>thes","cl<u>o</u>se","<u>o</u>pen"],"come /ʌ/; các từ còn lại /əʊ/."],
[3,["th<u>ough</u>","en<u>ough</u>","t<u>ough</u>","r<u>ough</u>"],"though /əʊ/; các từ còn lại /ʌf/."],
[2,["<u>g</u>entle","<u>g</u>ame","<u>g</u>et","<u>g</u>ood"],"gentle /dʒ/; các từ còn lại /g/."],
[2,["<u>th</u>umb","<u>th</u>ere","<u>th</u>ey","<u>th</u>ough"],"thumb /θ/; các từ còn lại /ð/."],
[2,["b<u>ea</u>n","br<u>ea</u>d","h<u>ea</u>vy","w<u>ea</u>ther"],"bean /iː/; các từ còn lại /e/."],
[2,["hotel","happy","table","window"],"hotel nhấn âm 2 (ho-TEL); các từ còn lại nhấn âm 1.","s"],
[2,["begin","answer","open","mountain"],"begin nhấn âm 2; các từ còn lại nhấn âm 1.","s"],
[3,["family","banana","tomato","potato"],"family nhấn âm 1; các từ còn lại nhấn âm 2.","s"],
[2,["picture","relax","decide","prefer"],"picture nhấn âm 1; các từ còn lại nhấn âm 2.","s"]],
6:[
[2,["<u>ch</u>ampion","<u>ch</u>aracter","<u>ch</u>emical","<u>ch</u>orus"],"champion /tʃ/; các từ còn lại /k/."],
[2,["<u>s</u>ingle","<u>s</u>ure","<u>s</u>ugar","pre<u>ss</u>ure"],"single /s/; các từ còn lại /ʃ/."],
[2,["<u>h</u>ope","ex<u>h</u>ibit","<u>h</u>onest","<u>h</u>our"],"hope có âm /h/; các từ còn lại h câm."],
[3,["cr<u>ea</u>te","r<u>ea</u>dy","h<u>ea</u>lth","l<u>ea</u>ther"],"create /iˈeɪ/; các từ còn lại /e/."],
[2,["<u>b</u>orrow","com<u>b</u>","clim<u>b</u>","dou<u>b</u>t"],"borrow có âm /b/; các từ còn lại b câm."],
[1,["smil<u>ed</u>","watch<u>ed</u>","laugh<u>ed</u>","kick<u>ed</u>"],"smiled /d/; các từ còn lại /t/."],
[3,["scientific","environment","economy","biology"],"scientific nhấn âm 3; các từ còn lại nhấn âm 2.","s"],
[3,["interview","volunteer","engineer","guarantee"],"interview nhấn âm 1; các từ còn lại nhấn âm cuối.","s"],
[3,["photographic","technology","photography","geography"],"photographic nhấn âm 3; các từ còn lại nhấn âm 2.","s"],
[2,["purpose","preserve","protect","pollute"],"purpose nhấn âm 1; các từ còn lại nhấn âm 2.","s"],
[3,["definite","develop","deliver","determine"],"definite nhấn âm 1; các từ còn lại nhấn âm 2.","s"]]};

/* Biến đổi dạng từ (lớp 8–12) – [độ khó, câu, từ gốc, đáp án, đáp án khác chấp nhận] */
const WF={5:[
[1,"She is a very ___ girl.","friend","friendly"],[2,"Air ___ is a serious problem in big cities.","pollute","pollution"],[1,"He drives very ___ .","careful","carefully"],
[2,"Thank you for your ___ .","kind","kindness"],[2,"The ___ of the telephone changed our lives.","invent","invention"],[2,"Tet is the most ___ festival in Vietnam.","tradition","traditional"],
[3,"Many species are in danger of ___ .","extinct","extinction"],[3,"We should use energy more ___ .","efficient","efficiently"],[1,"My uncle is a famous ___ .","science","scientist"],
[3,"The film was so ___ that we couldn't stop laughing.","amuse","amusing"],[1,"It's ___ to swim in this river.","danger","dangerous"],[3,"Her ___ made everyone happy.","arrive","arrival"],
[2,"The children were ___ about the trip.","excite","excited"],[2,"We need more ___ about the environment.","inform","information"]],
6:[
[2,"The ___ of the new airport will take three years.","construct","construction"],[1,"She is ___ in volunteering for the Green Club.","interest","interested"],
[3,"There has been a ___ increase in prices.","significance","significant"],[3,"Online learning gives students more ___ .","flexible","flexibility"],
[2,"His ___ to the team was greatly appreciated.","contribute","contribution"],[1,"Smoking is ___ to your health.","harm","harmful"],
[2,"The company offers summer ___ for students.","employ","employment"],[3,"We must take action to ___ the effects of global warming.","minimum","minimise","minimize"],
[2,"She answered the question ___ .","confident","confidently"],[2,"Gender ___ is an important goal.","equal","equality"],
[2,"Teenagers should be ___ for their own decisions.","responsibility","responsible"],[2,"The ___ of tigers in the wild is decreasing.","populate","population"],
[3,"Living away from home made him more ___ .","depend","independent"]]};

/* Đọc hiểu – [băng, độ khó, đoạn văn, [[câu hỏi, [đáp án đúng trước]], …]] */
const RD=[
[0,1,"Hello. I am Nam. I am seven years old. I have a cat. It is black.",[["How old is Nam?",["seven","six","eight"]],["What colour is the cat?",["black","white","brown"]]]],
[0,1,"This is my room. There is a bed and a desk. My ball is under the bed. My doll is on the desk.",[["Where is the ball?",["under the bed","on the desk","in the bag"]],["What is on the desk?",["a doll","a ball","a cat"]]]],
[1,1,"My name is Linda. My school is Sunshine School. It is big and new. My classroom is on the second floor. I like Art because I like drawing.",[["What is Linda's school like?",["It is big and new.","It is small and old.","It is small and new."]],["Where is her classroom?",["on the second floor","on the first floor","in the library"]],["Why does she like Art?",["Because she likes drawing.","Because she likes singing.","Because it is easy."]]]],
[1,2,"Tom has a pet dog. Its name is Bobby. Bobby is brown and very small. Every afternoon, Tom and Bobby play in the garden. Bobby likes running after the ball.",[["What colour is Bobby?",["brown","black","white"]],["Where do Tom and Bobby play?",["in the garden","in the kitchen","at school"]],["What does Bobby like doing?",["running after the ball","swimming","sleeping"]]]],
[2,1,"Hi, I'm Akio. I'm from Japan. I'm in Class 4B. On Saturdays, I go swimming with my father. Yesterday, I visited my grandparents. We had lunch together and played chess.",[["Where is Akio from?",["Japan","Vietnam","England"]],["What does he do on Saturdays?",["He goes swimming.","He plays chess.","He visits his grandparents."]],["What did he do yesterday?",["He visited his grandparents.","He went swimming.","He went to school."]]]],
[2,2,"My friend Hoa is ten years old. She is tall and has long black hair. She is good at singing, so she joins the school music club every Wednesday afternoon. Her birthday is on the twelfth of June.",[["What does Hoa look like?",["She is tall with long black hair.","She is short with short hair.","She is tall with short hair."]],["When does she go to the music club?",["on Wednesday afternoons","on Monday mornings","every evening"]],["When is her birthday?",["on the twelfth of June","on the twentieth of June","in July"]]]],
[3,2,"Last summer, Mai and her family went to Nha Trang by train. The trip took eight hours. They stayed in a hotel near the beach. Every morning, they swam in the sea. On the last day, Mai had a stomach ache because she ate too much ice cream.",[["How did they travel to Nha Trang?",["by train","by plane","by coach"]],["Where was their hotel?",["near the beach","in the city centre","on a mountain"]],["Why did Mai have a stomach ache?",["She ate too much ice cream.","She swam too much.","She was very tired."]]]],
[3,2,"Peter wants to be an astronaut in the future. He wants to fly into space and walk on the Moon. He reads a lot of books about planets and stars. He is studying hard because astronauts must be clever and healthy.",[["What does Peter want to be?",["an astronaut","a pilot","a teacher"]],["What does he read about?",["planets and stars","animals","sports"]],["Why is he studying hard?",["Astronauts must be clever and healthy.","He wants to be a teacher.","His parents tell him to."]]]],
[4,2,"Minh lives in a small village in the countryside. His house is near a river and some rice fields. He usually gets up at 5.30 and helps his parents feed the buffaloes before school. He thinks life in the countryside is peaceful, but he wishes there were a library near his house.",[["What does Minh do before school?",["He helps feed the buffaloes.","He goes fishing.","He reads books in the library."]],["What does Minh wish for?",["a library near his house","a bigger house","more buffaloes"]],["The word “peaceful” is closest in meaning to ___ .",["quiet and calm","noisy","crowded","boring"]]]],
[4,3,"Many teenagers spend more than six hours a day in front of screens. Doctors say this can cause eye problems and poor sleep. They advise young people to take a break every thirty minutes, do outdoor activities and switch off their phones an hour before bedtime.",[["What problem does the text talk about?",["spending too much time on screens","eating too much fast food","doing too much homework"]],["According to doctors, how often should teenagers take a break?",["every thirty minutes","every six hours","once a day"]],["Which advice is NOT mentioned?",["buying a bigger screen","doing outdoor activities","switching off phones before bedtime"]]]],
[5,2,"Plastic bags are cheap and useful, but they cause serious problems. Most of them are used for only a few minutes, yet they take hundreds of years to break down. Many end up in rivers and oceans, where sea animals mistake them for food. To reduce plastic waste, people can bring their own cloth bags when shopping and say no to plastic straws.",[["How long do plastic bags take to break down?",["hundreds of years","a few minutes","a few years"]],["Why are plastic bags dangerous to sea animals?",["The animals mistake them for food.","They make the water hot.","They are too heavy."]],["Which solution is NOT mentioned?",["burning plastic bags","bringing cloth bags","refusing plastic straws"]],["The word “reduce” is closest in meaning to ___ .",["cut down","increase","recycle","throw away"]]]],
[5,3,"The Hung Kings' Temple Festival takes place on the tenth day of the third lunar month. Thousands of people travel to Phu Tho to remember the kings who founded the nation. Visitors offer incense and join folk games, while local people perform traditional singing. The festival has become a public holiday across Vietnam.",[["When is the festival held?",["on the tenth day of the third lunar month","on the first day of the new year","in the tenth month"]],["Why do people go to the festival?",["to remember the kings who founded the nation","to buy new clothes","to watch a football match"]],["What can visitors do at the festival?",["offer incense and join folk games","swim in the sea","go skiing"]]]],
[6,3,"Artificial intelligence (AI) is increasingly used in education. AI-powered apps can adapt lessons to each learner's level and give instant feedback. However, critics warn that students may rely too heavily on such tools and lose the ability to think independently. Experts therefore recommend using AI as an assistant rather than a replacement for teachers.",[["What is the passage mainly about?",["the benefits and risks of AI in education","how to build an AI app","the history of computers"]],["What can AI-powered apps do?",["adapt lessons to each learner's level","replace all schools","grade teachers"]],["What do critics worry about?",["Students may depend too much on AI.","AI apps are too expensive.","Teachers will use AI too little."]],["The word “instant” is closest in meaning to ___ .",["immediate","delayed","correct","detailed"]]]],
[6,3,"More young Vietnamese people are choosing to take a gap year before university. During this time, they may volunteer, travel or work part-time. Supporters say a gap year helps students become more mature and discover what they really want to study. Others worry that students may lose their study habits and find it hard to return to school.",[["What can students do during a gap year?",["volunteer, travel or work part-time","only study at home","start university early"]],["According to supporters, a gap year helps students ___ .",["become more mature","forget their plans","earn a degree"]],["What is one concern about a gap year?",["Students may lose their study habits.","It is too short.","Universities do not allow it."]]]]];

/* ---------- dựng câu hỏi từ ngân hàng ---------- */
const mkG=b=>(GB[b]||[]).map(([lv,q,o,h,m])=>({t:"Ngữ pháp",d:"Chọn đáp án đúng",q:esc(q),o,a:0,lv,h,s:[`Đáp án đúng: ${o[0]}.`,h],m}));
const mkP=b=>(PR[b]||[]).map(([lv,o,h,st])=>({t:"Phát âm",d:st?"Trọng âm":"Phát âm",q:st?"Choose the word that has a different stress pattern. <i>(Chọn từ có trọng âm khác.)</i>":"Choose the word whose underlined part is pronounced differently. <i>(Chọn từ có phần gạch chân phát âm khác.)</i>",o,a:0,lv,h:st?"Đọc to từng từ, tìm âm tiết được nhấn mạnh.":"Đọc to phần gạch chân của từng từ.",s:[h],m:st?"Danh từ, tính từ 2 âm tiết thường nhấn âm 1; động từ 2 âm tiết thường nhấn âm 2.":"-ed: /ɪd/ sau t, d; /t/ sau âm vô thanh (p, k, s, ʃ, tʃ, f); còn lại /d/."}));
const mkW=b=>(WF[b]||[]).map(([lv,q,root,a,alt])=>({t:"Từ vựng",d:"Dạng đúng của từ",q:`Write the correct form of the word: <b>${esc(q)}</b> (${esc(root)})`,f:true,ci:true,fl:"Gõ dạng đúng của từ",a,alt:alt?[alt]:undefined,lv,h:"Xác định vị trí cần danh từ, tính từ hay trạng từ.",s:[`${root} → ${a}.`,q.replace("___",a)],m:"Trước danh từ: tính từ; sau động từ thường: trạng từ; sau mạo từ, tính từ sở hữu: danh từ."}));
const mkR=b=>RD.filter(r=>r[0]===b).flatMap(([,lv,p,qs])=>qs.map(([q,o])=>({t:"Đọc hiểu",d:"Đọc đoạn văn",q:`<span style="display:block;padding:10px 12px;border-left:3px solid #0d9488;background:rgba(13,148,136,.07);border-radius:8px;margin-bottom:8px;font-size:.95em">${esc(p)}</span>${esc(q)}`,o,a:0,lv,h:"Tìm từ khóa của câu hỏi trong đoạn văn.",s:[`Đáp án: ${o[0]}.`],m:"Đọc câu hỏi trước, sau đó quét đoạn văn tìm thông tin."})));

/* chọn có trọng số theo độ khó */
const WT=[{1:3,2:2,3:.4},{1:2,2:2,3:1},{1:1,2:2,3:2},{1:.5,2:2,3:3},{1:.3,2:1.5,3:4}];
function pickW(pool,n,lvl,seen){const out=[],P=pool.filter(q=>!seen.has(keyOf(q)));while(out.length<n&&P.length){let tot=0;P.forEach(q=>tot+=WT[lvl][q.lv]||1);let r=rnd()*tot,i=0;for(;i<P.length;i++){r-=WT[lvl][P[i].lv]||1;if(r<=0)break;}const q=P.splice(Math.min(i,P.length-1),1)[0];seen.add(keyOf(q));out.push(mixQ(q));}return out;}
function genN(fns,band,lvl,n,seen){const out=[];for(let t=0;out.length<n&&t<n*30;t++){const q=GEN[pk(fns)](band,lvl);if(q&&!seen.has(keyOf(q))&&!(q.wd&&seen.has("w:"+q.wd))){seen.add(keyOf(q));if(q.wd)seen.add("w:"+q.wd);out.push(q);}}return out;}

const LEVELS_I=[{k:"tl",n:"Vòng tự luyện"},{k:"tr",n:"Cấp trường"},{k:"xa",n:"Cấp xã/phường"},{k:"tinh",n:"Cấp tỉnh/thành phố"},{k:"qg",n:"Cấp quốc gia"}];
function buildPaper(g,lvl,num){
 const band=BAND(g);rnd=num?mulberry(hashS(`ioe-${g}-${lvl}-${num}`)):Math.random;const seen=new Set();
 const up=lvl>=4&&band<6?band+1:band; // đề quốc gia: lẫn câu khó của băng trên
 let grammar=[...mkG(band),...(up!==band?mkG(up).filter(q=>q.lv<=2):[])],pron=[...mkP(band)],read=[...mkR(band),...(band>0?mkR(band-1).filter(q=>q.lv>=2):[])],wf=[...mkW(band)];
 const voc1=band<=1?["mean","mean","odd"]:["mean","odd","odd","spell"],spl=band<=0?["miss","miss","fill"]:["miss","ana","fill","spell"];
 const parts=[];
 if(lvl===0){
  parts.push(["Bài 1 · Từ vựng (Vocabulary)",genN(voc1,band,lvl,10,seen)]);
  parts.push(["Bài 2 · Chính tả và hoàn thành từ (Spelling)",genN(spl,band,lvl,10,seen)]);
  const p3=[...pickW(read,band<=1?2:3,lvl,seen),...pickW(band>=4?[...grammar,...pron]:grammar,10,lvl,seen)].slice(0,10);
  parts.push(["Bài 3 · Ngữ pháp và đọc hiểu (Grammar & Reading)",p3]);}
 else{
  parts.push(["Phần 1 · Từ vựng và chính tả",[...genN(voc1,band,lvl,8,seen),...genN(spl,band,lvl,7,seen)]]);
  const np=band>=4?Math.min(pron.length,3+lvl):0;
  parts.push([band>=4?"Phần 2 · Ngữ pháp, phát âm":"Phần 2 · Ngữ pháp",[...pickW(pron,np,lvl,seen),...pickW(grammar,15-np,lvl,seen)]]);
  const nr=Math.min(band<=1?4:6,read.length),nw=band>=5?Math.min(wf.length,3+Math.floor(lvl/2)):0;
  let p3=[...pickW(read,nr,lvl,seen),...pickW(wf,nw,lvl,seen)];p3=[...p3,...genN(["fill"],band,lvl,10-p3.length,seen)];
  parts.push(["Phần 3 · Đọc hiểu và điền từ",p3.slice(0,10)]);}
 rnd=Math.random;
 const per=lvl===0?10:(band===6?25:50);
 parts.forEach(([,qs])=>qs.forEach(q=>{q.p=per;}));
 return parts;}

/* ---------- giao diện ---------- */
let iG=store.get("gt-ioe-g",3),iL=store.get("gt-ioe-l",0),iN=1,io={};
const best=store.get("gt-ioe-best",{});
const MIN=30;
function resetIoe(){clearInterval(io.tid);io={running:false,done:false,ans:{},parts:[],set:[],left:MIN*60,tid:null};}
function pill(id,label,on,fn,extra){const b=document.createElement("button");b.type="button";b.className="pill"+(extra||"");b.id=id;b.innerHTML=label;b.setAttribute("aria-pressed",String(on));b.onclick=fn;return b;}
window.renderIoe=function(){
 const gb=$("iGrades");gb.innerHTML="";for(let g=1;g<=12;g++){const b=pill("ig-"+g,g,g===iG,()=>{if(io.running)return;iG=g;store.set("gt-ioe-g",g);resetIoe();renderIoe();}," g");b.setAttribute("aria-label","Lớp "+g);gb.appendChild(b);}
 const lb=$("iLevels");lb.innerHTML="";LEVELS_I.forEach((L,k)=>lb.appendChild(pill("il-"+k,L.n,k===iL,()=>{if(io.running)return;iL=k;store.set("gt-ioe-l",k);resetIoe();renderIoe();})));
 const nb=$("iNums");nb.innerHTML="";for(let k=1;k<=20;k++){const bs=best[`${iG}-${iL}-${k}`];nb.appendChild(pill("in-"+k,"Đề "+k+(bs?` <small style="opacity:.75">· ${bs.p}%</small>`:""),k===iN,()=>{if(io.running)return;iN=k;resetIoe();renderIoe();},bs?" done":""));}
 nb.appendChild(pill("in-0","🎲 Đề ngẫu nhiên",iN===0,()=>{if(io.running)return;iN=0;resetIoe();renderIoe();}));
 const band=BAND(iG),off=iL>0,nq=off?40:30,per=iL===0?10:(band===6?25:50);
 $("iTitle").textContent=`Luyện thi IOE · lớp ${iG}`;
 $("iHead").textContent=`MODE_IOE · ${LEVELS_I[iL].k.toUpperCase()}`;$("iHeadR").textContent=`${nq} câu · ${MIN} phút · ${nq*per} điểm`;
 $("iInfo").innerHTML=`<b>${LEVELS_I[iL].n}</b> – ${off?"3 phần: từ vựng và chính tả · ngữ pháp"+(band>=4?", phát âm":"")+" · đọc hiểu và điền từ":"3 bài × 10 câu như vòng tự luyện"}. Mức kiến thức ${BAND_LAB[band]}. Câu hỏi do Giỏi Toán tự soạn theo dạng đề IOE (không phải đề gốc của Ban tổ chức). Mỗi câu ${per} điểm; IOE xếp hạng theo điểm, bằng điểm thì ai làm nhanh hơn xếp trên.`;
 const t=$("iTimer");t.textContent=fmt(io.left);t.classList.toggle("low",io.running&&io.left<=120);
 $("iStart").hidden=io.running||io.done;$("iSubmit").hidden=!io.running;$("iAgain").hidden=!io.done;
 const box=$("iList");box.innerHTML="";
 if(!io.running&&!io.done){box.innerHTML='<div class="card"><p class="note">Chọn lớp, cấp thi và đề rồi bấm “Start”. Câu điền từ: gõ tiếng Anh, không phân biệt chữ hoa – chữ thường. Câu trắc nghiệm: bấm lại đáp án đã chọn để bỏ chọn.</p></div>';$("iResult").hidden=true;return;}
 let k=0;io.parts.forEach(([title,qs])=>{const h=document.createElement("h3");h.textContent=title;h.style.cssText="margin:14px 0 2px";box.appendChild(h);
  qs.forEach(q=>{const i=k++;const card=buildQ(q,i+1,{v:io.ans[i],reveal:io.done,live:true,idp:"i"+i,onAnswer:val=>{
   if(q.f){io.ans[i]=val;return;}io.ans[i]=io.ans[i]===val?undefined:val;card.querySelectorAll(".opt").forEach((b,j)=>b.classList.toggle("sel",j===io.ans[i]));}});box.appendChild(card);});});
 if(io.done){let r=0,w=0,b=0,sc=0,mx=0;io.set.forEach((q,i)=>{mx+=q.p;const a=io.ans[i];if(a===undefined||a==="")b++;else if(isRight(q,a)){r++;sc+=q.p;}else w++;});
  const used=io.tot-io.left,pc=Math.round(sc/mx*100);
  $("iResult").hidden=false;$("iResult").innerHTML=`<div class="result"><div class="stat"><b>${sc.toLocaleString("vi-VN")}</b><span>/ ${mx.toLocaleString("vi-VN")} điểm</span></div><div class="stat"><b style="color:var(--good)">${r}</b><span>câu đúng</span></div><div class="stat"><b style="color:var(--bad)">${w}</b><span>câu sai</span></div><div class="stat"><b>${b}</b><span>bỏ trống</span></div><div class="stat"><b>${fmt(used)}</b><span>thời gian làm</span></div></div><p class="note" style="margin-top:8px">${pc>=50?"Đạt từ 50% tổng điểm – mức tối thiểu để được xét giải ở các vòng chính thức.":"Chưa đạt 50% tổng điểm – mức tối thiểu để được xét giải. Xem lời giải bên dưới rồi làm lại nhé!"}</p>`;}
 else $("iResult").hidden=true;};
$("iStart").onclick=()=>{resetIoe();io.parts=buildPaper(iG,iL,iN);io.set=io.parts.flatMap(p=>p[1]);io.running=true;io.tot=io.left;io.end=Date.now()+io.left*1000;
 io.tid=setInterval(()=>{const _l=io.left;io.left=Math.max(0,Math.ceil((io.end-Date.now())/1000));if(io.left===_l&&io.left>0)return;const t=$("iTimer");if(io.left<=0){io.left=0;finishIoe();}else{t.textContent=fmt(io.left);t.classList.toggle("low",io.left<=120);}},250);renderIoe();};
function finishIoe(){clearInterval(io.tid);io.running=false;io.done=true;
 if(iN){let sc=0,mx=0;io.set.forEach((q,i)=>{mx+=q.p;if(io.ans[i]!==undefined&&io.ans[i]!==""&&isRight(q,io.ans[i]))sc+=q.p;});const key=`${iG}-${iL}-${iN}`,p=Math.round(sc/mx*100);if(!best[key]||best[key].p<p){best[key]={p};store.set("gt-ioe-best",best);}}
 try{EXAM_LOG("ioe");}catch(e){}renderIoe();window.scrollTo({top:0});}
$("iSubmit").onclick=finishIoe;$("iAgain").onclick=()=>{resetIoe();renderIoe();};
window.IOE_STATE=()=>io;window.IOE_PAPER=buildPaper;
resetIoe();
if(typeof view!=="undefined"&&view==="ioe")renderIoe();
})();
