# Đợt 3: dạng vận dụng / nhiều bước, bám mục lục SGK Toán 1–12 (KNTT, CTST, Cánh diều), CT GDPT 2018.
import math
from fractions import Fraction as Fr
from ct2018 import reg, MC, FL, vn, SH, HH, DS, TK, XS, GT, LG, TH

def F(x):  # phân số/ số gọn để hiển thị
    x=Fr(x).limit_denominator(10000);return str(x.numerator) if x.denominator==1 else f"{x.numerator}/{x.denominator}"
def rt(c,m="3"):
    c=Fr(c);n,d=c.numerator,c.denominator
    return ("" if n==1 else str(n))+f"√{m}"+("" if d==1 else f"/{d}")
def cf(a,v):  # hệ số trước biến
    return v if a==1 else ("−"+v if a==-1 else f"{a}{v}")
def ln(x0,a):
    if a==0: return str(x0)
    t=("t" if abs(a)==1 else f"{abs(a)}t")
    if x0==0: return ("" if a>0 else "−")+t
    return f"{x0} {'+' if a>0 else '−'} {t}"
def sg(v):  # " + 3" / " − 3"
    return f" + {v}" if v>=0 else f" − {-v}"
def dot(n): return f"{n:,}".replace(",",".")

# ================= LỚP 1 =================
@reg(1,"Phép cộng, phép trừ trong phạm vi 10")
def _(r):
    a=r.randint(3,7);b=r.randint(1,10-a);c=r.randint(1,a+b-1)
    return FL(SH,"Bài toán hai bước",f"Lan có {a} cái kẹo. Mẹ cho Lan thêm {b} cái. Lan cho em {c} cái. Lan còn lại bao nhiêu cái kẹo?",a+b-c,"Tính số kẹo sau khi mẹ cho, rồi bớt đi số kẹo cho em.",f"{a} + {b} = {a+b}; {a+b} − {c} = {a+b-c}.","Làm từng bước: thêm rồi bớt.")
@reg(1,"Phép cộng, phép trừ trong phạm vi 10")
def _(r):
    b=r.randint(6,10);c=r.randint(1,3);a=r.randint(1,b-c-1);x=b-c-a
    return FL(SH,"Tìm số còn thiếu",f"Điền số thích hợp: ? + {a} = {b} − {c}",x,"Tính vế phải trước.",f"{b} − {c} = {b-c}; ? = {b-c} − {a} = {x}.","Số hạng = tổng − số hạng kia.")
@reg(1,"Các số trong phạm vi 100")
def _(r):
    k=r.randint(3,15)
    best=max(n for n in range(10,100) if n//10+n%10==k and n//10!=n%10) if any(n//10+n%10==k and n//10!=n%10 for n in range(10,100)) else None
    if best is None: return None
    return FL(SH,"Số lớn nhất theo điều kiện",f"Tìm số lớn nhất có hai chữ số khác nhau mà tổng hai chữ số bằng {k}.",best,"Chọn chữ số hàng chục lớn nhất có thể.",f"Số cần tìm là {best}.","Hàng chục càng lớn thì số càng lớn.")
@reg(1,"Cộng, trừ trong phạm vi 100")
def _(r):
    a=r.randint(20,60);b=r.randint(10,30);c=r.randint(5,a+b-10)
    return FL(SH,"Bài toán hai bước",f"Thùng thứ nhất có {a} quả cam, thùng thứ hai có {b} quả cam. Người ta bán đi {c} quả. Hỏi còn lại bao nhiêu quả cam?",a+b-c,"Tính tổng số cam rồi trừ số cam đã bán.",f"{a} + {b} = {a+b}; {a+b} − {c} = {a+b-c}.","Tổng trước, hiệu sau.")
@reg(1,"Độ dài và đo độ dài")
def _(r):
    a=r.randint(5,30);b=r.randint(2,15)
    return FL(HH,"Độ dài hai đoạn",f"Đoạn thẳng AB dài {a} cm. Đoạn thẳng CD dài hơn AB {b} cm. Cả hai đoạn thẳng dài bao nhiêu xăng-ti-mét?",2*a+b,"Tìm độ dài CD trước.",f"CD = {a} + {b} = {a+b}; AB + CD = {2*a+b}.","“Dài hơn” thì cộng.")
@reg(1,"Thời gian: giờ và lịch")
def _(r):
    h=r.randint(1,7);k=r.randint(2,4)
    return FL(SH,"Cộng giờ",f"Bây giờ là {h} giờ đúng. Sau {k} giờ nữa là mấy giờ?",h+k,"Đếm thêm trên mặt đồng hồ.",f"{h} + {k} = {h+k} giờ.","Kim ngắn chỉ giờ.")

# ================= LỚP 2 =================
@reg(2,"Phép nhân, phép chia")
def _(r):
    b=r.choice([2,5])
    a=r.choice([x for x in range(2,10) if (x*5)%b==0]);tot=a*5
    if tot%b: return None
    return FL(SH,"Nhân rồi chia",f"Có {a} hộp bút, mỗi hộp có 5 cái. Chia đều số bút cho {b} bạn. Mỗi bạn được bao nhiêu cái bút?",tot//b,"Tìm tổng số bút, rồi chia đều.",f"{a} × 5 = {tot}; {tot} : {b} = {tot//b}.","Nhân trước, chia sau.")
@reg(2,"Các số trong phạm vi 1000")
def _(r):
    t=r.randint(0,9)
    h=9 if t!=9 else 8;u=max(x for x in range(10) if x not in (h,t))
    return FL(SH,"Số lớn nhất theo điều kiện",f"Tìm số lớn nhất có ba chữ số khác nhau mà chữ số hàng chục là {t}.",h*100+t*10+u,"Chọn chữ số hàng trăm lớn nhất, rồi hàng đơn vị lớn nhất còn lại.",f"Số cần tìm: {h*100+t*10+u}.","Các chữ số phải khác nhau.")
@reg(2,"Tiền Việt Nam")
def _(r):
    a=r.choice([5,10,15,20]);b=r.choice([10,20,25,30]);c=r.randint(1,2)
    s=a+b*c
    if s>=100: return None
    return FL(SH,"Trả lại tiền",f"Mai mua 1 cái bút giá {a} nghìn đồng và {c} quyển vở, mỗi quyển giá {b} nghìn đồng. Mai đưa cô bán hàng 100 nghìn đồng. Cô trả lại Mai bao nhiêu nghìn đồng?",100-s,"Tính tổng số tiền phải trả trước.",f"{a} + {b} × {c} = {s}; 100 − {s} = {100-s}.","Tiền trả lại = tiền đưa − tiền hàng.")
@reg(2,"Điểm, đoạn thẳng, đường gấp khúc, tứ giác")
def _(r):
    a=r.randint(3,12);d=r.randint(1,4)
    return FL(HH,"Độ dài đường gấp khúc",f"Đường gấp khúc ABCD có AB = {a} cm, BC dài hơn AB {d} cm, CD ngắn hơn BC {d+1 if a+d>d+1 else 1} cm. Độ dài đường gấp khúc là bao nhiêu xăng-ti-mét?",a+(a+d)+(a+d-(d+1 if a+d>d+1 else 1)),"Tính BC, CD rồi cộng ba đoạn.",f"BC = {a+d}, CD = {a+d-(d+1 if a+d>d+1 else 1)}.","Độ dài đường gấp khúc = tổng các đoạn.")
@reg(2,"Thời gian: ngày, giờ, tháng")
def _(r):
    k=r.choice([1,2]);d=r.randint(1,30-7*k)
    return FL(SH,"Xem lịch",f"Thứ Hai tuần này là ngày {d}. Thứ Hai của {('tuần sau' if k==1 else 'hai tuần sau')} là ngày bao nhiêu (cùng tháng)?",d+7*k,"Mỗi tuần có 7 ngày.",f"{d} + {7*k} = {d+7*k}.","Cùng thứ thì cách nhau 7 ngày.")
@reg(2,"Đo lường: ki-lô-gam, lít, mét, ki-lô-mét")
def _(r):
    a=r.randint(20,60);b=r.randint(5,a-5);c=r.randint(5,30)
    return FL(SH,"Bài toán nhiều bước",f"Thùng nước có {a} l. Người ta lấy ra {b} l rồi đổ thêm {c} l. Thùng có bao nhiêu lít nước?",a-b+c,"Làm lần lượt từng bước.",f"{a} − {b} + {c} = {a-b+c}.","Tính từ trái sang phải.")

# ================= LỚP 3 =================
@reg(3,"Biểu thức số")
def _(r):
    a,b,c=r.randint(10,90),r.randint(2,9),r.randint(2,9)
    return MC(r,SH,"Thứ tự thực hiện phép tính",f"Giá trị của biểu thức {a} + {b} × {c} là:",a+b*c,[(a+b)*c,a*c+b,a+b+c],"Nhân, chia trước; cộng, trừ sau.",f"{b} × {c} = {b*c}; {a} + {b*c} = {a+b*c}.","Không có ngoặc: nhân chia trước.")
@reg(3,"Biểu thức số")
def _(r):
    a,b,c=r.randint(10,50),r.randint(5,40),r.randint(2,5)
    return FL(SH,"Biểu thức có ngoặc",f"Tính giá trị biểu thức ({a} + {b}) × {c}.",(a+b)*c,"Trong ngoặc trước.",f"{a+b} × {c} = {(a+b)*c}.","Có ngoặc: tính trong ngoặc trước.")
@reg(3,"Nhân, chia với số có một chữ số")
def _(r):
    d=r.randint(3,9);q=r.randint(12,99)
    return FL(SH,"Phép chia có dư",f"Trong một phép chia cho {d}, thương là {q} và số dư là số lớn nhất có thể. Số bị chia là bao nhiêu?",q*d+d-1,f"Số dư lớn nhất bằng số chia trừ 1, tức là {d-1}.",f"{q} × {d} + {d-1} = {q*d+d-1}.","Số dư luôn bé hơn số chia.")
@reg(3,"Chu vi và diện tích")
def _(r):
    b=r.randint(2,9);a=b+r.randint(1,8);P=2*(a+b)
    return FL(HH,"Từ chu vi tính diện tích",f"Hình chữ nhật có chu vi {P} cm, chiều dài {a} cm. Diện tích hình chữ nhật là bao nhiêu xăng-ti-mét vuông?",a*b,"Nửa chu vi = dài + rộng.",f"Rộng = {P//2} − {a} = {b}; S = {a} × {b} = {a*b}.","P = 2 × (a + b), S = a × b.")
@reg(3,"Chu vi và diện tích")
def _(r):
    a=r.randint(3,9)
    return FL(HH,"Ghép hình vuông",f"Ghép hai hình vuông cạnh {a} cm thành một hình chữ nhật. Chu vi hình chữ nhật là bao nhiêu xăng-ti-mét?",6*a,f"Hình chữ nhật dài {2*a} cm, rộng {a} cm.",f"2 × ({2*a} + {a}) = {6*a}.","Hai cạnh ghép vào nhau không tính vào chu vi.")
@reg(3,"Làm quen với phân số")
def _(r):
    k=r.choice([2,3,4,5,6]);n=k*r.randint(3,12)
    return FL(SH,"Một phần mấy của một số",f"Lớp có {n} bạn, trong đó 1/{k} số bạn là học sinh giỏi. Lớp có bao nhiêu bạn không phải học sinh giỏi?",n-n//k,f"Tìm 1/{k} của {n} trước.",f"{n} : {k} = {n//k}; {n} − {n//k} = {n-n//k}.","1/k của n là n : k.")
@reg(3,"Số La Mã")
def _(r):
    n=r.randint(11,20);R=["","I","II","III","IV","V","VI","VII","VIII","IX","X"]
    rm=lambda x:"X"*(x//10)+R[x%10]
    return MC(r,SH,"Đọc số La Mã",f"Số La Mã {rm(n)} có giá trị là bao nhiêu?",n,[n+2 if n<19 else n-3,n-1,n+1 if n<20 else n-2],"X = 10, V = 5, I = 1; I đứng trước V hoặc X thì trừ.",f"{rm(n)} = {n}.","Đọc từ trái sang phải.")
@reg(3,"Thời gian, tháng – năm")
def _(r):
    days=["Chủ nhật","Thứ Hai","Thứ Ba","Thứ Tư","Thứ Năm","Thứ Sáu","Thứ Bảy"]
    w=r.randint(0,6);k=r.choice([28,29]);d=r.randint(20,k);gap=k-d+3
    ans=days[(w+gap)%7]
    return MC(r,SH,"Tính thứ trong tuần",f"Tháng Hai năm đó có {k} ngày. Ngày {d} tháng Hai là {days[w]}. Ngày 3 tháng Ba là thứ mấy?",ans,[days[(w+gap+1)%7],days[(w+gap-1)%7],days[(w+gap+2)%7]],"Đếm số ngày từ ngày đã biết đến ngày 3/3.",f"Cách nhau {gap} ngày ⇒ {ans}.","Cứ 7 ngày lặp lại một thứ.")
@reg(3,"Thống kê và xác suất")
def _(r):
    a,b,c=r.randint(10,40),r.randint(10,40),r.randint(10,40)
    return FL(TK,"Đọc bảng",f"Ba lớp 3A, 3B, 3C quyên góp được lần lượt {a}, {b}, {c} quyển sách. Lớp góp nhiều nhất hơn lớp góp ít nhất bao nhiêu quyển?",max(a,b,c)-min(a,b,c),"Tìm số lớn nhất và nhỏ nhất.",f"{max(a,b,c)} − {min(a,b,c)} = {max(a,b,c)-min(a,b,c)}.","So sánh các số liệu.") if len({a,b,c})==3 else None

# ================= LỚP 4 =================
@reg(4,"Tìm hai số khi biết tổng và hiệu")
def _(r):
    c=r.randint(5,12);d=r.randint(24,32);n=r.randint(2,6)
    return FL(SH,"Bài toán tuổi",f"Tổng số tuổi của bố và con là {2*c+d}. Bố hơn con {d} tuổi. Hỏi {n} năm nữa con bao nhiêu tuổi?",c+n,"Tuổi con = (tổng − hiệu) : 2.",f"Con: ({2*c+d} − {d}) : 2 = {c}; sau {n} năm: {c+n}.","Hiệu số tuổi không đổi theo thời gian.")
@reg(4,"Tìm hai số khi biết tổng và hiệu")
def _(r):
    x=r.randint(20,80);d=2*r.randint(3,15)
    return FL(SH,"Chuyển để bằng nhau",f"Hai kho có tổng cộng {2*x+d} tấn thóc; kho A nhiều hơn kho B {d} tấn. Phải chuyển bao nhiêu tấn từ kho A sang kho B để hai kho bằng nhau?",d//2,"Mỗi kho phải có nửa tổng số.",f"Chuyển {d} : 2 = {d//2} tấn.","Chuyển một nửa phần chênh lệch.")
@reg(4,"Tổng – tỉ, hiệu – tỉ")
def _(r):
    k=r.randint(3,5);b=r.randint(6,12);h=(k-1)*b
    return FL(SH,"Hiệu – tỉ",f"Năm nay mẹ gấp {k} lần tuổi con và mẹ hơn con {h} tuổi. Năm nay mẹ bao nhiêu tuổi?",k*b,f"Hiệu số phần bằng nhau: {k} − 1 = {k-1}.",f"Số bé = {h} : {k-1} = {b}; số lớn = {k*b}.","Hiệu : (hiệu số phần) = giá trị một phần.")
@reg(4,"Tổng – tỉ, hiệu – tỉ")
def _(r):
    a,b=r.randint(2,5),r.randint(2,5)
    if a==b: return None
    u=r.randint(3,20);S=(a+b)*u
    return FL(SH,"Tổng – tỉ",f"Hai thùng dầu có tổng {S} l. Số dầu thùng thứ nhất bằng {a}/{b} số dầu thùng thứ hai. Thùng thứ hai có bao nhiêu lít?",b*u,f"Tổng số phần bằng nhau: {a} + {b} = {a+b}.",f"Một phần: {S} : {a+b} = {u}; thùng hai: {b*u}.","Vẽ sơ đồ đoạn thẳng.")
@reg(4,"Trung bình cộng")
def _(r):
    n=r.choice([3,4,9]);m=r.randint(6,8);x=r.randint(m+1,10)
    target=Fr(n*m+x,n+1)
    return FL(SH,"Điểm cần đạt",f"Trung bình cộng {n} bài kiểm tra của Nam là {m} điểm. Bài thứ {n+1} Nam được {x} điểm. Trung bình cộng {n+1} bài là bao nhiêu? (ghi số thập phân nếu cần)",float(target) if (target*100).denominator==1 else target,"Tổng điểm = trung bình × số bài.",f"({n} × {m} + {x}) : {n+1} = {vn(float(target)) if (target*100).denominator==1 else F(target)}.","TBC = tổng : số các số hạng.")
@reg(4,"Trung bình cộng")
def _(r):
    a,b=r.randint(20,60),r.randint(20,60);m=r.randint(max(a,b)//2+10,70)
    return FL(SH,"Tìm số hạng thứ ba",f"Trung bình cộng của ba số là {m}. Số thứ nhất là {a}, số thứ hai là {b}. Tìm số thứ ba.",3*m-a-b,"Tổng ba số = 3 × trung bình cộng.",f"3 × {m} − {a} − {b} = {3*m-a-b}.","Tổng = TBC × số số hạng.") if 3*m-a-b>0 else None
@reg(4,"Các phép tính với phân số")
def _(r):
    a,b=r.sample([2,3,4,5,6],2)
    return FL(SH,"Hai vòi nước",f"Vòi thứ nhất mỗi giờ chảy được 1/{a} bể, vòi thứ hai mỗi giờ chảy được 1/{b} bể. Cả hai vòi cùng chảy trong 1 giờ được mấy phần bể? (ghi phân số tối giản)",Fr(1,a)+Fr(1,b),"Cộng hai phân số khác mẫu.",f"1/{a} + 1/{b} = {F(Fr(1,a)+Fr(1,b))}.","Quy đồng mẫu số.")
@reg(4,"Các phép tính với phân số")
def _(r):
    k=r.choice([3,4,5]);m=r.choice([2,3]);n=k*m*r.randint(2,6)
    rest=n-n//k;sell=rest//m
    return FL(SH,"Phân số của phần còn lại",f"Cửa hàng có {n} kg gạo. Buổi sáng bán 1/{k} số gạo, buổi chiều bán 1/{m} số gạo còn lại. Cửa hàng còn bao nhiêu ki-lô-gam gạo?",rest-sell,"Tính số gạo còn sau buổi sáng trước.",f"Sáng: {n//k}; còn {rest}; chiều: {sell}; còn {rest-sell}.","“Số còn lại” là phần chưa bán.")
@reg(4,"Hình bình hành, hình thoi")
def _(r):
    m,n=2*r.randint(2,9),2*r.randint(2,9)
    return FL(HH,"Diện tích hình thoi",f"Hình thoi có độ dài hai đường chéo là {m} cm và {n} cm. Diện tích hình thoi là bao nhiêu xăng-ti-mét vuông?",m*n//2,"S = (m × n) : 2.",f"{m} × {n} : 2 = {m*n//2}.","Diện tích hình thoi bằng nửa tích hai đường chéo.")
@reg(4,"Đo lường: yến, tạ, tấn; giây, thế kỉ; dm², m²")
def _(r):
    a,b=r.randint(1,9),r.randint(5,95)
    return FL(SH,"Đổi đơn vị",f"{a} tấn {b} kg = ? kg",a*1000+b,"1 tấn = 1000 kg.",f"{a*1000} + {b} = {a*1000+b}.","Đổi về cùng đơn vị bé.")
@reg(4,"Số có nhiều chữ số")
def _(r):
    n=r.randint(30,150)
    c=sum(len(str(i)) for i in range(1,n+1))
    return FL(SH,"Đếm chữ số",f"Viết liên tiếp các số tự nhiên từ 1 đến {n}. Phải viết tất cả bao nhiêu chữ số?",c,"Đếm riêng số có 1 chữ số, 2 chữ số, 3 chữ số.","9 số một chữ số, 90 số hai chữ số, …",f"Tổng: {c} chữ số.")

# ================= LỚP 5 =================
@reg(5,"Tỉ số phần trăm")
def _(r):
    P=r.choice([200000,400000,500000,800000]);a,b=r.choice([(10,10),(20,10),(20,20),(10,20),(25,20)])
    v=P*(100-a)*(100-b)//10000
    return FL(SH,"Giảm giá hai lần",f"Một chiếc quạt giá {dot(P)} đồng, được giảm {a}%, sau đó giảm tiếp {b}% trên giá mới. Giá cuối cùng là bao nhiêu đồng?",v,"Lần giảm thứ hai tính trên giá đã giảm.",f"{dot(P)} × {100-a}% × {100-b}% = {dot(v)}.","Không cộng hai tỉ số phần trăm.")
@reg(5,"Tỉ số phần trăm")
def _(r):
    n=r.choice([20,25,40,50]);k=r.randint(1,n-1)
    return FL(SH,"Tính tỉ số phần trăm",f"Lớp có {n} học sinh, trong đó {k} học sinh nữ. Số học sinh nam chiếm bao nhiêu phần trăm số học sinh cả lớp?",Fr(100*(n-k),n) if (100*(n-k))%n else 100*(n-k)//n,"Tỉ số % = số nam : cả lớp × 100.",f"{n-k} : {n} × 100 = {vn(100*(n-k)/n)}%.","Tìm số nam trước.") if (100*(n-k))%n==0 else None
@reg(5,"Chuyển động đều")
def _(r):
    v1,v2=r.randint(30,50),r.randint(35,60);t=r.choice([2,3,1.5,2.5])
    S=(v1+v2)*t
    if S!=int(S): return None
    return FL(SH,"Hai xe ngược chiều",f"Hai thành phố cách nhau {int(S)} km. Một ô tô đi từ A với vận tốc {v1} km/giờ, cùng lúc một ô tô khác đi từ B ngược chiều với vận tốc {v2} km/giờ. Sau bao nhiêu giờ hai xe gặp nhau? (ghi số thập phân nếu cần)",t,"Mỗi giờ hai xe lại gần nhau v₁ + v₂ km.",f"{int(S)} : ({v1} + {v2}) = {vn(t)} giờ.","t gặp = S : (v₁ + v₂).")
@reg(5,"Chuyển động đều")
def _(r):
    v1=r.randint(10,15);v2=v1+r.randint(10,30);d=(v2-v1)*r.randint(1,3)
    return FL(SH,"Đuổi kịp",f"Một xe đạp đi từ A với vận tốc {v1} km/giờ. Sau đó một xe máy đi từ A cùng chiều với vận tốc {v2} km/giờ; lúc xe máy xuất phát, xe đạp đã cách A {d} km. Sau bao nhiêu giờ xe máy đuổi kịp xe đạp?",d//(v2-v1),"Mỗi giờ xe máy gần thêm v₂ − v₁ km.",f"{d} : ({v2} − {v1}) = {d//(v2-v1)}.","t đuổi kịp = khoảng cách : hiệu vận tốc.")
@reg(5,"Hình tròn")
def _(r):
    R=r.choice([25,30,35,40,50]);n=r.choice([10,20,50,100])
    return FL(HH,"Bánh xe lăn",f"Bánh xe có bán kính {R} cm. Bánh xe lăn {n} vòng thì đi được bao nhiêu mét? (lấy π = 3,14)",round(2*R*3.14*n/100,2),"Mỗi vòng đi được bằng chu vi bánh xe.",f"C = 2 × {R} × 3,14 = {vn(2*R*3.14)} cm; × {n} = {vn(round(2*R*3.14*n/100,2))} m.","C = 2 × r × 3,14.")
@reg(5,"Hình hộp chữ nhật, hình lập phương")
def _(r):
    a,b,h=r.randint(5,15),r.randint(4,10),r.choice([4,8,12])
    return FL(HH,"Lượng nước trong bể",f"Bể cá hình hộp chữ nhật dài {a} dm, rộng {b} dm, cao {h} dm. Mực nước bằng 3/4 chiều cao bể. Bể đang chứa bao nhiêu lít nước?",a*b*h*3//4,"1 dm³ = 1 l.",f"Cao mực nước {h*3//4} dm; V = {a} × {b} × {h*3//4} = {a*b*h*3//4} l.","Thể tích nước = dài × rộng × cao mực nước.")
@reg(5,"Tỉ lệ bản đồ")
def _(r):
    k=r.choice([1000,2000,5000]);a,b=r.randint(2,8),r.randint(2,8)
    A=a*k/100*b*k/100
    return FL(HH,"Diện tích thực tế",f"Trên bản đồ tỉ lệ 1 : {dot(k)}, một mảnh đất hình chữ nhật có kích thước {a} cm × {b} cm. Diện tích thực tế của mảnh đất là bao nhiêu mét vuông?",int(A),"Đổi từng cạnh ra độ dài thật rồi mới nhân.",f"{a*k/100:g} m × {b*k/100:g} m = {dot(int(A))} m².","Không nhân diện tích với tỉ lệ.")
@reg(5,"Hình tam giác, hình thang")
def _(r):
    a,h=r.randint(5,20),r.randint(4,12);b=a+r.randint(2,10)
    S=(a+b)*h
    return FL(HH,"Tìm đáy hình thang",f"Hình thang có diện tích {vn(S/2)} m², chiều cao {h} m, đáy bé {a} m. Đáy lớn dài bao nhiêu mét?",b,"Tổng hai đáy = S × 2 : h.",f"{vn(S/2)} × 2 : {h} = {a+b}; đáy lớn = {a+b} − {a} = {b}.","Từ S = (a + b) × h : 2.")
@reg(5,"Các phép tính với số thập phân")
def _(r):
    a=r.choice([1.5,2.5,0.5,1.25,0.75]);x=round(r.randint(2,40)/2,1)
    return FL(SH,"Tìm x",f"Tìm x, biết x × {vn(a)} = {vn(round(a*x,3))}.",x,"Thừa số = tích : thừa số kia.",f"x = {vn(round(a*x,3))} : {vn(a)} = {vn(x)}.","Chia số thập phân.")

# ================= LỚP 6 =================
@reg(6,"Tập hợp các số tự nhiên")
def _(r):
    a=r.randint(10,40);b=a+r.randint(20,60);k=r.choice([3,4,5,6])
    c=sum(1 for x in range(a,b) if x%k==0)
    return FL(SH,"Số phần tử của tập hợp",f"Tập hợp A = {{x ∈ ℕ | {a} ≤ x < {b} và x chia hết cho {k}}} có bao nhiêu phần tử?",c,"Liệt kê bội của k trong khoảng.",f"Có {c} phần tử.","Chú ý dấu ≤ và <.")
@reg(6,"Tính chia hết")
def _(r):
    L=60;lo=r.choice([100,150,200]);xs=[x for x in range(lo,lo+100) if x%60==1]
    if not xs: return None
    return FL(SH,"Bài toán bội chung",f"Số học sinh của một trường khi xếp hàng 3, hàng 4, hàng 5 đều thừa 1 bạn. Biết số học sinh trong khoảng từ {lo} đến {lo+99}. Trường có bao nhiêu học sinh?",xs[0],"Số học sinh trừ 1 là bội chung của 3, 4, 5.",f"BCNN(3, 4, 5) = 60 ⇒ n − 1 ∈ {{60; 120; 180; …}} ⇒ n = {xs[0]}.","Dùng BCNN.")
@reg(6,"Tính chia hết")
def _(r):
    g=r.randint(4,12);a,b=g*r.choice([3,5,7]),g*r.choice([4,8,11])
    if math.gcd(a,b)!=g: return None
    return FL(SH,"Bài toán ước chung",f"Có {a} quyển vở và {b} cái bút. Cô muốn chia đều vào các phần quà (mỗi phần có cả vở và bút như nhau). Chia được nhiều nhất bao nhiêu phần quà?",g,"Số phần quà là ước chung lớn nhất.",f"ƯCLN({a}, {b}) = {g}.","Dùng ƯCLN.")
@reg(6,"Số nguyên")
def _(r):
    a=r.randint(-12,-2);b=r.randint(5,15);c=r.randint(3,10)
    return FL(SH,"Nhiệt độ thay đổi",f"Nhiệt độ lúc 5 giờ sáng là −{-a}°C, đến trưa tăng {b}°C, đến tối giảm {c}°C. Nhiệt độ buổi tối là bao nhiêu độ C?",a+b-c,"Tăng thì cộng, giảm thì trừ.",f"{a} + {b} − {c} = {a+b-c}.","Cộng, trừ số nguyên.")
@reg(6,"Số nguyên")
def _(r):
    n=r.randint(5,20);m=r.randint(n+1,n+15)
    return FL(SH,"Tổng dãy số nguyên",f"Tính tổng tất cả các số nguyên x thỏa mãn −{n} ≤ x ≤ {m}.",sum(range(-n,m+1)),"Các cặp số đối nhau có tổng bằng 0.",f"Còn lại {n+1} + … + {m} = {sum(range(n+1,m+1))}.","Ghép cặp số đối.")
@reg(6,"Phân số")
def _(r):
    a,b=3,5;x=r.randint(2,10)*15
    d1=x//3;rest=x-d1;d2=rest*2//5;left=rest-d2
    return FL(SH,"Phân số của phần còn lại",f"Một người đi một quãng đường: ngày đầu đi 1/3 quãng đường, ngày thứ hai đi 2/5 quãng đường còn lại, ngày thứ ba đi nốt {left} km. Quãng đường dài bao nhiêu ki-lô-mét?",x,"Phần còn lại sau ngày 2 bằng 3/5 của 2/3 quãng đường.",f"{left} km ứng với 2/3 × 3/5 = 2/5 quãng đường ⇒ {left} : 2/5 = {x}.","Tìm một số biết giá trị một phân số của nó.")
@reg(6,"Hình học cơ bản")
def _(r):
    n=r.randint(5,12)
    return FL(HH,"Đếm đường thẳng",f"Cho {n} điểm, không có ba điểm nào thẳng hàng. Vẽ được bao nhiêu đường thẳng đi qua hai trong các điểm đó?",n*(n-1)//2,"Mỗi điểm nối với n − 1 điểm còn lại, mỗi đường được đếm hai lần.",f"{n} × {n-1} : 2 = {n*(n-1)//2}.","n(n − 1)/2.")
@reg(6,"Hình học cơ bản")
def _(r):
    a=r.randint(2,8);b=a+2*r.randint(1,6)
    return FL(HH,"Trung điểm",f"Trên tia Ox lấy hai điểm A, B với OA = {a} cm, OB = {b} cm. Gọi M là trung điểm của AB. Tính OM (cm).",(a+b)//2,"AB = OB − OA, AM = AB : 2.",f"AB = {b-a}; AM = {(b-a)//2}; OM = {a} + {(b-a)//2} = {(a+b)//2}.","A nằm giữa O và B.")
@reg(6,"Tính đối xứng của hình phẳng")
def _(r):
    n=r.choice([3,4,5,6,8])
    nm={3:"tam giác đều",4:"hình vuông",5:"ngũ giác đều",6:"lục giác đều",8:"bát giác đều"}[n]
    return FL(HH,"Số trục đối xứng",f"Một {nm} có bao nhiêu trục đối xứng?",n,"Đa giác đều n cạnh có n trục đối xứng.",f"{n} trục.","Đếm trục qua đỉnh và qua trung điểm cạnh.")

# ================= LỚP 7 =================
@reg(7,"Số hữu tỉ")
def _(r):
    a,b,c,d=r.randint(1,7),r.randint(2,9),r.randint(1,7),r.randint(2,9);e,f=r.randint(1,5),r.randint(2,7)
    if math.gcd(a,b)>1 or math.gcd(c,d)>1 or math.gcd(e,f)>1 or b==d: return None
    v=(Fr(a,b)-Fr(c,d))/Fr(e,f)
    return FL(SH,"Tính giá trị biểu thức",f"Tính ({a}/{b} − {c}/{d}) : {e}/{f} (ghi phân số tối giản).",v,"Trong ngoặc trước, chia là nhân với nghịch đảo.",f"= {F(Fr(a,b)-Fr(c,d))} × {f}/{e} = {F(v)}.","a/b : c/d = a/b × d/c.") if v!=0 else None
@reg(7,"Số thực")
def _(r):
    a=r.randint(-8,8);b=r.randint(1,9)
    return MC(r,SH,"Phương trình chứa giá trị tuyệt đối",f"Tổng các giá trị x thỏa mãn |x {'−' if a>=0 else '+'} {abs(a)}| = {b} là:",2*a,[b,2*b,a+b],"|A| = b ⇔ A = b hoặc A = −b.",f"x = {a+b} hoặc x = {a-b} ⇒ tổng {2*a}.","Hai nghiệm đối xứng qua a.") if len({2*a,b,2*b,a+b})==4 else None
@reg(7,"Tỉ lệ thức và đại lượng tỉ lệ")
def _(r):
    a,b,c=r.sample(range(2,8),3);u=r.randint(3,20);S=(a+b+c)*u
    return FL(DS,"Chia tỉ lệ",f"Ba lớp trồng được {S} cây, số cây tỉ lệ với {a}; {b}; {c}. Lớp trồng nhiều nhất được bao nhiêu cây?",max(a,b,c)*u,"Dùng tính chất dãy tỉ số bằng nhau.",f"x/{a} = y/{b} = z/{c} = {S}/{a+b+c} = {u}.","Tính chất dãy tỉ số bằng nhau.")
@reg(7,"Tỉ lệ thức và đại lượng tỉ lệ")
def _(r):
    n=r.randint(4,12);d=r.randint(6,20);m=r.choice([x for x in range(2,30) if (n*d)%x==0 and x!=n])
    return FL(DS,"Tỉ lệ nghịch",f"{n} công nhân làm xong một công việc trong {d} ngày. Nếu có {m} công nhân (năng suất như nhau) thì làm xong trong bao nhiêu ngày?",n*d//m,"Số người và số ngày là hai đại lượng tỉ lệ nghịch.",f"{n} × {d} : {m} = {n*d//m}.","x·y = hằng số.")
@reg(7,"Biểu thức đại số và đa thức")
def _(r):
    k=r.randint(-4,4);b=r.randint(-9,9)
    if k==0: return None
    a=-(k*k+b)//k if (k*k+b)%k==0 else None
    if a is None: return None
    return FL(DS,"Tìm hệ số",f"Tìm a để đa thức P(x) = x² + ax{sg(b)} có nghiệm x = {k}.",a,f"Thay x = {k}: P({k}) = 0.",f"{k*k} + {k}a{sg(b)} = 0 ⇒ a = {a}.","x = k là nghiệm ⇔ P(k) = 0.")
@reg(7,"Biểu thức đại số và đa thức")
def _(r):
    a,b,c=r.randint(1,5),r.randint(-6,6),r.randint(-9,9);x=r.randint(-3,3)
    return FL(DS,"Giá trị đa thức",f"Cho P(x) = {a}x³{sg(b)}x{sg(c)}. Tính P({x}).",a*x**3+b*x+c,"Thay x vào rồi tính.",f"P({x}) = {a*x**3+b*x+c}.","Lũy thừa trước, nhân sau, cộng cuối.")
@reg(7,"Góc và đường thẳng song song")
def _(r):
    a=r.randint(35,145)
    return MC(r,HH,"Góc trong cùng phía",f"Đường thẳng c cắt hai đường thẳng song song a và b. Một góc trong cùng phía bằng {a}°. Góc trong cùng phía còn lại bằng:",f"{180-a}°",[f"{a}°",f"{90-a//2 if a<180 else 0}°",f"{360-a}°"],"Hai góc trong cùng phía bù nhau.",f"180° − {a}° = {180-a}°.","a ∥ b ⇒ góc trong cùng phía bù nhau.") if a!=90 else None
@reg(7,"Tam giác bằng nhau")
def _(r):
    a=2*r.randint(10,70)
    return FL(HH,"Tam giác cân",f"Tam giác ABC cân tại A có Â = {a}°. Tính số đo góc B (độ).",(180-a)//2,"Hai góc đáy bằng nhau.",f"(180 − {a}) : 2 = {(180-a)//2}.","Tam giác cân: góc đáy bằng nhau.")
@reg(7,"Quan hệ trong tam giác")
def _(r):
    m=3*r.randint(2,10)
    return FL(HH,"Trọng tâm",f"Tam giác ABC có trung tuyến AM = {m} cm, G là trọng tâm. Tính GM (cm).",m//3,"AG = 2/3 AM, GM = 1/3 AM.",f"GM = {m} : 3 = {m//3}.","Trọng tâm chia trung tuyến theo tỉ lệ 2 : 1.")
@reg(7,"Biến cố và xác suất")
def _(r):
    return MC(r,XS,"Loại biến cố","Gieo một con xúc xắc. Biến cố “Số chấm xuất hiện nhỏ hơn 7” là:","Biến cố chắc chắn",["Biến cố không thể","Biến cố ngẫu nhiên","Không xác định được"],"Xúc xắc chỉ có từ 1 đến 6 chấm.","Luôn xảy ra ⇒ chắc chắn.","Chắc chắn / không thể / ngẫu nhiên.")

# ================= LỚP 8 =================
@reg(8,"Hằng đẳng thức đáng nhớ")
def _(r):
    m=r.choice([50,100,200]);d=r.randint(1,9)
    return FL(DS,"Tính nhanh",f"Tính nhanh: {m+d}² − {m-d}².",(m+d)**2-(m-d)**2,"Dùng a² − b² = (a − b)(a + b).",f"({2*d}) × ({2*m}) = {4*m*d}.","Hiệu hai bình phương.")
@reg(8,"Hằng đẳng thức đáng nhớ")
def _(r):
    s=r.randint(2,9);p=r.randint(-6,s*s//4)
    return FL(DS,"Biểu thức đối xứng",f"Cho x + y = {s} và xy = {p}. Tính x² + y².",s*s-2*p,"x² + y² = (x + y)² − 2xy.",f"{s}² − 2 · {p} = {s*s-2*p}.","Biến đổi về tổng và tích.")
@reg(8,"Hằng đẳng thức đáng nhớ")
def _(r):
    s=r.randint(2,6);p=r.randint(-4,s*s//4)
    return FL(DS,"Tổng lập phương",f"Cho x + y = {s} và xy = {p}. Tính x³ + y³.",s**3-3*p*s,"x³ + y³ = (x + y)³ − 3xy(x + y).",f"{s}³ − 3 · {p} · {s} = {s**3-3*p*s}.","Hằng đẳng thức lập phương.")
@reg(8,"Hằng đẳng thức đáng nhớ")
def _(r):
    a=r.randint(2,9);b=r.randint(1,9)
    return MC(r,DS,"Khai triển",f"Khai triển ({a}x − {b})² được:",f"{a*a}x² − {2*a*b}x + {b*b}",[f"{a*a}x² − {b*b}",f"{a*a}x² + {2*a*b}x + {b*b}",f"{a*a}x² − {a*b}x + {b*b}"],"(A − B)² = A² − 2AB + B².",f"= {a*a}x² − {2*a*b}x + {b*b}.","Bình phương một hiệu.")
@reg(8,"Hằng đẳng thức đáng nhớ")
def _(r):
    a=r.randint(1,9);c=r.randint(1,20)
    return FL(DS,"Giá trị nhỏ nhất",f"Giá trị nhỏ nhất của biểu thức A = x² − {2*a}x + {a*a+c} là bao nhiêu?",c,"Viết A = (x − a)² + c.",f"A = (x − {a})² + {c} ≥ {c}.","Bình phương luôn ≥ 0.")
@reg(8,"Đa thức")
def _(r):
    a,b,c=r.randint(1,4),r.randint(-6,6),r.randint(-9,9);k=r.randint(-3,3)
    return FL(DS,"Thu gọn rồi tính",f"Cho A = {a}x²y{sg(b)}xy − {a}x²y{sg(c)}xy. Tính giá trị của A tại x = {k}, y = 2.",(b+c)*k*2,"Thu gọn các đơn thức đồng dạng.",f"A = {b+c}xy ⇒ A = {(b+c)*k*2}.","Cộng đơn thức đồng dạng.")
@reg(8,"Phương trình và hàm số bậc nhất")
def _(r):
    a=r.randint(2,6);b=r.randint(-9,9)
    m=a+r.randint(1,4)
    return FL(DS,"Hai đường thẳng song song",f"Tìm m để đường thẳng y = (m − {m-a})x + 3 song song với đường thẳng y = {a}x{sg(b if b!=3 else 1)}.",m,"Hai đường thẳng song song: hệ số góc bằng nhau, tung độ gốc khác nhau.",f"m − {m-a} = {a} ⇒ m = {m}.","a = a′, b ≠ b′.")
@reg(8,"Phương trình và hàm số bậc nhất")
def _(r):
    x=r.randint(10,40);d=r.randint(2,10)
    return FL(DS,"Giải bài toán bằng phương trình",f"Hai số có tổng {2*x+d}, số này hơn số kia {d}. Tìm số lớn.",x+d,"Gọi số bé là x, lập phương trình x + (x + d) = tổng.",f"2x + {d} = {2*x+d} ⇒ x = {x}; số lớn = {x+d}.","Lập phương trình bậc nhất.")
@reg(8,"Phương trình và hàm số bậc nhất")
def _(r):
    a,b=r.randint(2,5),r.randint(2,6);x=r.randint(-6,8)
    c=a*b;rhs=b*(x-1)+a*(x+2)
    return FL(DS,"Phương trình có mẫu",f"Giải phương trình (x − 1)/{a} + (x + 2)/{b} = {F(Fr(rhs,c))}.",x,f"Quy đồng mẫu {c}.",f"{b}(x − 1) + {a}(x + 2) = {rhs} ⇒ x = {x}.","Nhân hai vế với mẫu chung.") if a!=b else None
@reg(8,"Tứ giác")
def _(r):
    p,q,h=r.choice([(3,4,5),(6,8,10),(5,12,13),(8,15,17)])
    return FL(HH,"Cạnh hình thoi",f"Hình thoi có hai đường chéo dài {2*p} cm và {2*q} cm. Cạnh hình thoi dài bao nhiêu xăng-ti-mét?",h,"Hai đường chéo vuông góc tại trung điểm mỗi đường.",f"Cạnh = √({p}² + {q}²) = {h}.","Dùng Pythagore.")
@reg(8,"Tứ giác")
def _(r):
    a=r.randint(50,85)
    return FL(HH,"Hình thang cân",f"Hình thang cân ABCD (AB ∥ CD) có Ĉ = {a}°. Tính góc A (độ).",180-a,"Trong hình thang cân Ĉ = D̂, Â + D̂ = 180°.",f"Â = 180 − {a} = {180-a}.","Hai góc kề một cạnh bên bù nhau.")
@reg(8,"Dữ liệu và biểu đồ")
def _(r):
    a,b,c=r.randint(10,40),r.randint(10,40),r.randint(10,40);T=a+b+c
    return FL(TK,"Biểu đồ quạt",f"Một cửa hàng bán được {a} áo xanh, {b} áo đỏ, {c} áo trắng. Trên biểu đồ hình quạt, phần áo đỏ chiếm bao nhiêu phần trăm? (làm tròn đến hàng đơn vị)",round(100*b/T),"Tỉ lệ % = số áo đỏ : tổng × 100.",f"{b} : {T} × 100 ≈ {round(100*b/T)}%.","Tổng các phần = 100%.")

# ================= LỚP 9 =================
@reg(9,"Căn bậc hai, căn bậc ba")
def _(r):
    a=r.choice([2,4,5,6]);b=r.choice([2,3,5])
    return MC(r,DS,"Đưa thừa số ra ngoài dấu căn",f"Rút gọn √{a*a*b} + √{4*b} − √{9*b}:",f"{a-1}√{b}" if a-1!=1 else f"√{b}",[f"{a+5}√{b}",f"{a}√{b}",f"{a-2}√{b}" if a>3 else f"{a+1}√{b}"],"Đưa thừa số ra ngoài: √(a²b) = a√b.",f"{a}√{b} + 2√{b} − 3√{b} = {a-1}√{b}.","Cộng các căn đồng dạng.")
@reg(9,"Căn bậc hai, căn bậc ba")
def _(r):
    a=r.choice([2,3,5,6,7]);b=r.randint(1,2)
    if b*b>=a: return None
    return MC(r,DS,"Trục căn thức ở mẫu",f"Trục căn ở mẫu: 1/(√{a} − {b}) bằng:",f"(√{a} + {b})/{a-b*b}" if a-b*b!=1 else f"√{a} + {b}",[f"(√{a} − {b})/{a-b*b}",f"(√{a} + {b})/{a+b*b}",f"√{a} − {b}"],"Nhân cả tử và mẫu với biểu thức liên hợp.",f"(√{a} + {b})/({a} − {b*b}).","Liên hợp của √a − b là √a + b.")
@reg(9,"Căn bậc hai, căn bậc ba")
def _(r):
    k=r.randint(2,6);a=r.randint(-5,5)
    return FL(DS,"Căn bậc ba",f"Tìm x, biết ∛(x {'−' if a>=0 else '+'} {abs(a)}) = {k}.",k**3+a,"Lập phương hai vế.",f"x − ({a}) = {k**3} ⇒ x = {k**3+a}.","∛A = k ⇔ A = k³.")
@reg(9,"Hàm số y = ax² và phương trình bậc hai")
def _(r):
    x1,x2=r.randint(-6,6),r.randint(-6,6)
    if x1*x2==0: return None
    s,p=x1+x2,x1*x2
    return FL(DS,"Định lí Viète",f"Gọi x₁, x₂ là hai nghiệm của phương trình x²{sg(-s)}x{sg(p)} = 0. Tính x₁² + x₂².".replace(" + 0x","").replace(" − 0x",""),x1*x1+x2*x2,"x₁² + x₂² = (x₁ + x₂)² − 2x₁x₂.",f"S = {s}, P = {p} ⇒ {s}² − 2·{p} = {x1*x1+x2*x2}.","Dùng Viète, không cần giải phương trình.") if s!=0 else None
@reg(9,"Hàm số y = ax² và phương trình bậc hai")
def _(r):
    x1,x2=r.randint(1,6),r.randint(1,6);s,p=x1+x2,x1*x2
    return FL(DS,"Viète – tổng nghịch đảo",f"Gọi x₁, x₂ là hai nghiệm của phương trình x² − {s}x + {p} = 0. Tính 1/x₁ + 1/x₂ (ghi phân số tối giản).",Fr(s,p),"1/x₁ + 1/x₂ = (x₁ + x₂)/(x₁x₂).",f"= {s}/{p} = {F(Fr(s,p))}.","Viète: S = −b/a, P = c/a.")
@reg(9,"Hàm số y = ax² và phương trình bậc hai")
def _(r):
    k=r.randint(1,6)
    return FL(DS,"Nghiệm kép",f"Tìm m > 0 để phương trình x² − 2mx + {k*k} = 0 có nghiệm kép.",k,"Nghiệm kép ⇔ Δ′ = 0.",f"Δ′ = m² − {k*k} = 0 ⇒ m = {k}.","Δ′ = b′² − ac.")
@reg(9,"Hàm số y = ax² và phương trình bậc hai")
def _(r):
    a=r.choice([1,2,3]);x=r.randint(1,4)
    return FL(DS,"Parabol qua điểm",f"Parabol y = ax² đi qua điểm M({x}; {a*x*x}). Tìm a.",a,"Thay tọa độ M vào phương trình.",f"{a*x*x} = a · {x*x} ⇒ a = {a}.","Điểm thuộc đồ thị thì tọa độ thỏa mãn.")
@reg(9,"Hàm số y = ax² và phương trình bậc hai")
def _(r):
    v=r.randint(30,60);t=r.randint(2,6);a=Fr(1,2)
    return FL(DS,"Lập phương trình bậc hai",f"Một mảnh vườn hình chữ nhật có chiều dài hơn chiều rộng {t} m và diện tích {v*(v+t)} m². Chiều rộng là bao nhiêu mét?",v,"Gọi chiều rộng là x, lập x(x + d) = S.",f"x² + {t}x − {v*(v+t)} = 0 ⇒ x = {v}.","Loại nghiệm âm.")
@reg(9,"Hệ phương trình bậc nhất hai ẩn")
def _(r):
    x,y=r.randint(5,30),r.randint(5,30);a,b=r.choice([(20,50),(30,50),(10,20),(15,25)])
    return FL(DS,"Lập hệ phương trình",f"Rạp bán vé người lớn {b} nghìn đồng, vé trẻ em {a} nghìn đồng. Một buổi bán được {x+y} vé, thu {b*x+a*y} nghìn đồng. Có bao nhiêu vé người lớn?",x,"Gọi số vé người lớn x, trẻ em y.",f"x + y = {x+y}; {b}x + {a}y = {b*x+a*y} ⇒ x = {x}.","Lập hệ hai phương trình.")
@reg(9,"Hệ phương trình bậc nhất hai ẩn")
def _(r):
    m=r.randint(-5,5);k=r.randint(1,4)
    return FL(DS,"Tham số để hệ vô nghiệm",f"Tìm m để hệ phương trình {{ mx + {k if k>1 else ""}y = 1; {2*k}x + {2*k}y = 5 }} vô nghiệm.",k,"Vô nghiệm ⇔ a/a′ = b/b′ ≠ c/c′.",f"m/{2*k} = {k}/{2*k} ⇒ m = {k} (khi đó 1/5 ≠ 1/2).","So sánh tỉ số hệ số.")
@reg(9,"Đường tròn")
def _(r):
    a=r.randint(2,10)
    return MC(r,HH,"Đường tròn ngoại tiếp tam giác đều",f"Tam giác đều cạnh {a} cm có bán kính đường tròn ngoại tiếp là:",rt(Fr(a,3))+" cm",[rt(Fr(a,6))+" cm",rt(Fr(a,2))+" cm",rt(a)+" cm"],"R = a√3/3.",f"R = {a}√3/3.","Tâm là trọng tâm, R = 2/3 đường cao.")
@reg(9,"Đường tròn")
def _(r):
    p,q,h=r.choice([(6,8,10),(5,12,13),(9,12,15),(8,15,17),(12,16,20)])
    return FL(HH,"Đường tròn ngoại tiếp tam giác vuông",f"Tam giác vuông có hai cạnh góc vuông {p} cm và {q} cm. Bán kính đường tròn ngoại tiếp là bao nhiêu? (ghi số thập phân nếu cần)",h/2,"Tâm là trung điểm cạnh huyền.",f"Cạnh huyền {h} ⇒ R = {vn(h/2)}.","R = cạnh huyền / 2.")
@reg(9,"Đường tròn")
def _(r):
    p,q,h=r.choice([(3,4,5),(6,8,10),(5,12,13),(8,15,17)])
    return FL(HH,"Tiếp tuyến",f"Từ điểm A cách tâm O một khoảng {h} cm, kẻ tiếp tuyến AB tới đường tròn (O; {p} cm), B là tiếp điểm. Tính AB (cm).",q,"OB ⊥ AB.",f"AB = √({h}² − {p}²) = {q}.","Tiếp tuyến vuông góc với bán kính tại tiếp điểm.")
@reg(9,"Góc với đường tròn")
def _(r):
    a=2*r.randint(20,80)
    return MC(r,HH,"Góc tạo bởi tiếp tuyến và dây",f"Cung AB có số đo {a}°. Góc tạo bởi tiếp tuyến tại A và dây AB (chắn cung AB) bằng:",f"{a//2}°",[f"{a}°",f"{180-a}°",f"{90-a//2}°"],"Bằng nửa số đo cung bị chắn.",f"{a} : 2 = {a//2}°.","Giống góc nội tiếp.")
@reg(9,"Hình khối trong thực tiễn")
def _(r):
    R,h=r.randint(1,6),3*r.randint(1,5)
    return FL(HH,"Thể tích hình nón",f"Hình nón có bán kính đáy {R} cm, chiều cao {h} cm có thể tích bằng kπ cm³. Tìm k.",R*R*h//3,"V = 1/3 πR²h.",f"{R}² × {h} : 3 = {R*R*h//3}.","V nón = 1/3 V trụ cùng đáy, cùng cao.")
@reg(9,"Hình khối trong thực tiễn")
def _(r):
    R,h=r.randint(1,8),r.randint(2,12)
    return FL(HH,"Diện tích toàn phần hình trụ",f"Hình trụ bán kính đáy {R} cm, chiều cao {h} cm có diện tích toàn phần bằng kπ cm². Tìm k.",2*R*h+2*R*R,"Stp = 2πRh + 2πR².",f"2·{R}·{h} + 2·{R}² = {2*R*h+2*R*R}.","Diện tích xung quanh + hai đáy.")
@reg(9,"Phương trình, bất phương trình bậc nhất")
def _(r):
    p=r.choice([5,8,10]);s=r.randint(2,5)*10;c=r.randint(50,200)
    n=c//p+1
    return FL(DS,"Bất phương trình thực tế",f"Một hãng taxi thu {s} nghìn đồng tiền mở cửa và {p} nghìn đồng cho mỗi ki-lô-mét. Với số tiền nhiều nhất {s+c} nghìn đồng, khách đi được tối đa bao nhiêu ki-lô-mét (số nguyên)?",c//p,"Lập bất phương trình s + p·x ≤ tổng tiền.",f"{s} + {p}x ≤ {s+c} ⇒ x ≤ {vn(c/p)} ⇒ x = {c//p}.","Lấy số nguyên lớn nhất.")
@reg(9,"Xác suất")
def _(r):
    n=r.randint(4,7)
    return FL(XS,"Xác suất hai lần gieo",f"Gieo hai con xúc xắc cân đối. Xác suất để tổng số chấm bằng {n+3} là bao nhiêu? (ghi phân số tối giản)",Fr(sum(1 for i in range(1,7) for j in range(1,7) if i+j==n+3),36),"Không gian mẫu có 36 kết quả.","Liệt kê các cặp (i; j).","Đếm kết quả thuận lợi.")

# ================= LỚP 10 =================
@reg(10,"Mệnh đề và tập hợp")
def _(r):
    n=r.randint(35,45);a=r.randint(15,25);b=r.randint(12,22);c=r.randint(3,9)
    o=n-(a+b-c)
    return FL(DS,"Tập hợp – bài toán thực tế",f"Lớp có {n} học sinh, {a} bạn thích bóng đá, {b} bạn thích cầu lông, {c} bạn thích cả hai. Có bao nhiêu bạn không thích môn nào trong hai môn?",o,"|A ∪ B| = |A| + |B| − |A ∩ B|.",f"{a} + {b} − {c} = {a+b-c}; {n} − {a+b-c} = {o}.","Dùng biểu đồ Ven.") if o>=0 else None
@reg(10,"Mệnh đề và tập hợp")
def _(r):
    a,b=r.randint(-5,0),r.randint(1,6);c,d=r.randint(b-3,b),r.randint(b+1,9)
    return MC(r,DS,"Hiệu hai tập hợp",f"Cho A = [{a}; {b}), B = [{c}; {d}]. Tập A \\ B là:",f"[{a}; {c})",[f"[{c}; {b})",f"[{a}; {d}]",f"[{b}; {d}]"],"Lấy các phần tử thuộc A nhưng không thuộc B.",f"A \\ B = [{a}; {c}).","Biểu diễn trên trục số.") if a<c else None
@reg(10,"Hàm số và đồ thị")
def _(r):
    a=r.choice([1,-1,2]);h=r.randint(-4,4);k=r.randint(-6,6)
    b,c=-2*a*h,a*h*h+k
    return MC(r,DS,"Đỉnh parabol",f"Đỉnh của parabol y = {cf(a,'x²')}{sg(b)}x{sg(c)} là:".replace(" + 0x","").replace(" − 0x","").replace("y = -","y = −"),f"({h}; {k})",[f"({-h}; {k})" if h else f"(1; {k})",f"({h}; {-k})" if k else f"({h}; 1)",f"({k}; {h})" if k!=h else f"({h+1}; {k})"],"x đỉnh = −b/(2a).",f"x = {h}, y = {k}.","I(−b/2a; −Δ/4a).")
@reg(10,"Hàm số và đồ thị")
def _(r):
    x1,x2=sorted(r.sample(range(-5,7),2))
    return MC(r,DS,"Dấu tam thức bậc hai",f"Tập nghiệm của bất phương trình x²{sg(-(x1+x2))}x{sg(x1*x2)} < 0 là:".replace(" + 0x","").replace(" − 0x",""),f"({x1}; {x2})",[f"(−∞; {x1}) ∪ ({x2}; +∞)",f"[{x1}; {x2}]",f"({-x2}; {-x1})" if x1+x2 else f"({x1-1}; {x2+1})"],"a > 0: tam thức âm giữa hai nghiệm.",f"Nghiệm {x1} và {x2} ⇒ ({x1}; {x2}).","Trong trái ngoài cùng.")
@reg(10,"Hàm số và đồ thị")
def _(r):
    k=r.randint(1,5)
    return FL(DS,"Tam thức luôn dương",f"Có bao nhiêu số nguyên m để x² − 2mx + {k*k} > 0 với mọi x ∈ ℝ?",2*k-1,"a > 0 và Δ′ < 0.",f"m² − {k*k} < 0 ⇔ −{k} < m < {k} ⇒ {2*k-1} số nguyên.","f(x) > 0 ∀x ⇔ a > 0, Δ < 0.")
@reg(10,"Đại số tổ hợp")
def _(r):
    n=r.choice([4,5]);a=r.choice([2,3]);k=r.randint(1,n-1)
    return FL(TH,"Nhị thức Newton",f"Tìm hệ số của {'x' if k==1 else 'x^'+str(k)} trong khai triển (x + {a})^{n}.",math.comb(n,k)*a**(n-k),"Số hạng tổng quát C(n,i)·x^i·a^(n−i).",f"C({n},{k})·{a}^{n-k} = {math.comb(n,k)*a**(n-k)}.","Khai triển nhị thức Newton (n ≤ 5).")
@reg(10,"Đại số tổ hợp")
def _(r):
    return FL(TH,"Lập số",f"Từ các chữ số 0, 1, 2, 3, 4, 5 lập được bao nhiêu số chẵn có ba chữ số khác nhau?",52,"Xét chữ số hàng đơn vị là 0 và khác 0.","Tận cùng 0: 5·4 = 20; tận cùng 2 hoặc 4: 2·4·4 = 32 ⇒ 52.","Quy tắc cộng và nhân.") if r.random()<0.2 else None
@reg(10,"Đại số tổ hợp")
def _(r):
    a,b=r.randint(4,8),r.randint(3,7);k=3
    tot=math.comb(a+b,k)-math.comb(a,k)
    return FL(TH,"Chọn có điều kiện “ít nhất”",f"Tổ có {a} nam và {b} nữ. Có bao nhiêu cách chọn 3 bạn sao cho có ít nhất 1 nữ?",tot,"Lấy tất cả trừ đi số cách chọn toàn nam.",f"C({a+b},3) − C({a},3) = {math.comb(a+b,3)} − {math.comb(a,3)} = {tot}.","Dùng phần bù.")
@reg(10,"Vectơ")
def _(r):
    p,q,h=r.choice([(3,4,5),(6,8,10),(5,12,13),(8,15,17)])
    return FL(HH,"Độ dài tổng vectơ",f"Cho hình chữ nhật ABCD có AB = {p}, AD = {q}. Tính |AB→ + AD→|.",h,"Quy tắc hình bình hành: AB→ + AD→ = AC→.",f"|AC→| = √({p}² + {q}²) = {h}.","Quy tắc hình bình hành.")
@reg(10,"Vectơ")
def _(r):
    a=r.randint(2,6);b=r.randint(2,6);ang=r.choice([60,120])
    v=Fr(a*b,2)*(1 if ang==60 else -1)
    return FL(HH,"Tích vô hướng",f"Cho |u→| = {a}, |v→| = {b}, góc giữa u→ và v→ bằng {ang}°. Tính u→ · v→ (ghi số thập phân nếu cần).",float(v),"u→·v→ = |u→|·|v→|·cos(u→, v→).",f"{a}·{b}·cos {ang}° = {vn(float(v))}.","cos 60° = 1/2, cos 120° = −1/2.")
@reg(10,"Tọa độ trong mặt phẳng")
def _(r):
    a,b=r.choice([(3,4),(6,8),(5,12),(8,6)]);c=r.randint(-20,20);x,y=r.randint(-4,4),r.randint(-4,4)
    d=Fr(abs(a*x+b*y+c),int(math.hypot(a,b)))
    return FL(HH,"Khoảng cách điểm – đường thẳng",f"Tính khoảng cách từ M({x}; {y}) đến đường thẳng Δ: {a}x + {b}y{sg(c)} = 0 (ghi phân số tối giản nếu cần).",d,"d = |ax₀ + by₀ + c| / √(a² + b²).",f"|{a*x+b*y+c}| / {int(math.hypot(a,b))} = {F(d)}.","Công thức khoảng cách.")
@reg(10,"Tọa độ trong mặt phẳng")
def _(r):
    a,b,R=r.randint(-5,5),r.randint(-5,5),r.randint(1,6)
    c=a*a+b*b-R*R
    return FL(HH,"Bán kính đường tròn",f"Đường tròn x² + y²{sg(-2*a)}x{sg(-2*b)}y{sg(c)} = 0 có bán kính bằng bao nhiêu?".replace(" + 0x","").replace(" − 0x","").replace(" + 0y","").replace(" − 0y","").replace(" + 0 ="," =").replace(" − 0 ="," ="),R,"Tâm I(a; b), R = √(a² + b² − c).",f"I({a}; {b}), R = √({a*a} + {b*b} − ({c})) = {R}.","x² + y² − 2ax − 2by + c = 0.")
@reg(10,"Tọa độ trong mặt phẳng")
def _(r):
    x1,y1=r.randint(-5,5),r.randint(-5,5);dx,dy=r.choice([1,2,-1,3]),r.randint(-6,6)
    return FL(HH,"Hệ số góc đường thẳng",f"Đường thẳng đi qua A({x1}; {y1}) và B({x1+dx}; {y1+dy}) có hệ số góc bằng bao nhiêu? (ghi phân số tối giản nếu cần)",Fr(dy,dx),"k = (y_B − y_A)/(x_B − x_A).",f"k = {dy}/{dx} = {F(Fr(dy,dx))}.","Hệ số góc.")
@reg(10,"Hệ thức lượng trong tam giác")
def _(r):
    b,c=r.randint(2,9),r.randint(2,9);ang=r.choice([60,120])
    a2=b*b+c*c-(b*c if ang==60 else -b*c)
    return FL(HH,"Định lí côsin",f"Tam giác ABC có AB = {c}, AC = {b}, Â = {ang}°. Tính BC².",a2,"a² = b² + c² − 2bc·cos A.",f"{b*b} + {c*c} {'−' if ang==60 else '+'} {b*c} = {a2}.","Định lí côsin.")
@reg(10,"Xác suất cổ điển")
def _(r):
    a,b=r.randint(3,7),r.randint(3,7)
    p=Fr(math.comb(a,2)+math.comb(b,2),math.comb(a+b,2))
    return FL(XS,"Chọn hai cùng màu",f"Hộp có {a} bi đỏ và {b} bi xanh. Lấy ngẫu nhiên 2 bi. Xác suất hai bi cùng màu là bao nhiêu? (ghi phân số tối giản)",p,"n(Ω) = C(a + b, 2).",f"(C({a},2) + C({b},2)) / C({a+b},2) = {F(p)}.","Cộng các trường hợp cùng màu.")

# ================= LỚP 11 =================
@reg(11,"Hàm số và phương trình lượng giác")
def _(r):
    k=r.choice([2,3,4,6])
    return MC(r,LG,"Chu kì",f"Chu kì tuần hoàn của hàm số y = sin {k}x là:",("π" if k==2 else "π/"+str(k//2)) if k%2==0 else f"2π/{k}",[f"{k}π","2π",f"π/{k}"],"Chu kì của sin(ax) là 2π/|a|.",f"T = 2π/{k}.","sin, cos có chu kì 2π.")
@reg(11,"Hàm số và phương trình lượng giác")
def _(r):
    n=r.randint(1,3)
    return FL(LG,"Đếm nghiệm",f"Phương trình sin x = 1/2 có bao nhiêu nghiệm thuộc đoạn [0; {2*n}π]?",2*n,"Mỗi chu kì 2π có hai nghiệm π/6 và 5π/6.",f"{n} chu kì ⇒ {2*n} nghiệm.","Dùng đường tròn lượng giác.")
@reg(11,"Hàm số và phương trình lượng giác")
def _(r):
    c=r.choice([Fr(1,3),Fr(1,4),Fr(2,3),Fr(3,5),Fr(1,5)])
    return FL(LG,"Công thức nhân đôi",f"Cho cos α = {F(c)}. Tính cos 2α (ghi phân số tối giản).",2*c*c-1,"cos 2α = 2cos²α − 1.",f"2 · {F(c*c)} − 1 = {F(2*c*c-1)}.","Công thức nhân đôi.")
@reg(11,"Hàm số và phương trình lượng giác")
def _(r):
    d=r.choice([30,45,60,120,135,150,210,270])
    v=Fr(d,180)
    return MC(r,LG,"Đổi độ sang rađian",f"Góc {d}° bằng bao nhiêu rađian?",f"{'' if v.numerator==1 else v.numerator}π/{v.denominator}" if v.denominator>1 else f"{v.numerator}π",[f"{'' if v.denominator==1 else v.denominator}π/{v.numerator}" if v.numerator>1 else f"{v.denominator}π",f"{d}π",f"π/{d}"],"π rad = 180°.",f"{d} × π/180.","Nhân với π/180.")
@reg(11,"Giới hạn, hàm số liên tục")
def _(r):
    a,b,c,d=r.randint(1,9),r.randint(-9,9),r.randint(1,9),r.randint(-9,9)
    return FL(GT,"Giới hạn dãy số",f"Tính lim ({a}n{sg(b)})/({c}n{sg(d)}) (ghi phân số tối giản).",Fr(a,c),"Chia cả tử và mẫu cho n.",f"= {a}/{c} = {F(Fr(a,c))}.","Bậc tử = bậc mẫu: tỉ số hệ số cao nhất.")
@reg(11,"Giới hạn, hàm số liên tục")
def _(r):
    a=r.randint(-6,6)
    if a==0: return None
    return FL(GT,"Khử dạng 0/0",f"Tính lim (x → {a}) (x² − {a*a})/(x {'−' if a>0 else '+'} {abs(a)}).",2*a,"Phân tích tử thành nhân tử.",f"= lim (x + {a}) = {2*a}." if a>0 else f"= lim (x − {abs(a)}) = {2*a}.","Rút gọn nhân tử chung.")
@reg(11,"Giới hạn, hàm số liên tục")
def _(r):
    u=r.randint(1,9);q=r.choice([Fr(1,2),Fr(1,3),Fr(2,3),Fr(1,4)])
    return FL(GT,"Cấp số nhân lùi vô hạn",f"Tính tổng S = {u} + {F(u*q)} + {F(u*q*q)} + … (cấp số nhân lùi vô hạn, ghi phân số tối giản nếu cần).",Fr(u)/(1-q),"S = u₁/(1 − q).",f"{u} / (1 − {F(q)}) = {F(Fr(u)/(1-q))}.","|q| < 1.")
@reg(11,"Giới hạn, hàm số liên tục")
def _(r):
    a=r.randint(1,5);m=r.randint(-5,5)
    return FL(GT,"Hàm liên tục",f"Hàm số f(x) = (x² − {a*a})/(x − {a}) khi x ≠ {a} và f({a}) = m. Tìm m để f liên tục tại x = {a}.",2*a,"Cần m = lim f(x) khi x → a.",f"lim = {a} + {a} = {2*a}.","Liên tục ⇔ lim f(x) = f(a).")
@reg(11,"Hàm số mũ và lôgarit")
def _(r):
    a=r.choice([2,3,5]);m,n=r.randint(1,4),r.randint(1,4)
    return FL(DS,"Biến đổi lôgarit",f"Tính log_{a}({a**m}) + log_{a}({a**(m+n)}) − log_{a}({a**n}).",2*m,"log tích = tổng log.",f"{m} + {m+n} − {n} = {2*m}.","Tính chất lôgarit.")
@reg(11,"Hàm số mũ và lôgarit")
def _(r):
    k=r.choice([8,16,32,64,100,200]);c=sum(1 for x in range(0,20) if 2**x<=k)
    return FL(DS,"Bất phương trình mũ",f"Có bao nhiêu số tự nhiên x thỏa mãn 2^x ≤ {k}?",c,"Đưa về x ≤ log₂ k.",f"x ∈ {{0; 1; …; {c-1}}} ⇒ {c} số.","Cơ số lớn hơn 1: giữ chiều.")
@reg(11,"Hàm số mũ và lôgarit")
def _(r):
    P=r.choice([100,200,500]);rr=r.choice([5,6,8,10]);n=2
    v=P*(100+rr)**2/10000
    return FL(DS,"Lãi kép",f"Gửi {P} triệu đồng với lãi suất {rr}%/năm, lãi kép. Sau 2 năm nhận được bao nhiêu triệu đồng cả gốc lẫn lãi? (ghi số thập phân nếu cần)",round(v,2),"A = P(1 + r)ⁿ.",f"{P} × (1 + {rr}%)² = {vn(round(v,2))}.","Lãi nhập vào gốc mỗi năm.")
@reg(11,"Đạo hàm")
def _(r):
    a,b,c=r.randint(1,3),r.randint(-5,5),r.randint(-5,5);x=r.randint(-2,2)
    k=3*a*x*x+2*b*x;y=a*x**3+b*x*x+c
    if k==0 or k==-1: return None
    return MC(r,GT,"Tiếp tuyến",f"Phương trình tiếp tuyến của đồ thị y = {a if a>1 else ''}x³{sg(b)}x²{sg(c)} tại điểm có hoành độ x = {x} là:".replace(" + 0x²","").replace(" − 0x²","").replace(" + 0 tại"," tại"),f"y = {k}x{sg(y-k*x)}",[f"y = {k}x{sg(y)}",f"y = {k+1}x{sg(y-k*x)}",f"y = {-k}x{sg(y+k*x)}" if k else f"y = x{sg(y-x)}"],"y = f′(x₀)(x − x₀) + f(x₀).",f"f′({x}) = {k}, f({x}) = {y}.","Hệ số góc = đạo hàm tại tiếp điểm.")
@reg(11,"Đạo hàm")
def _(r):
    a,b=r.randint(1,5),r.randint(1,20);t=r.randint(1,5)
    return FL(GT,"Vận tốc tức thời",f"Một vật chuyển động theo s(t) = {cf(a,"t²")} + {b}t (m, t tính bằng giây). Vận tốc tức thời tại t = {t} s là bao nhiêu m/s?",2*a*t+b,"v(t) = s′(t).",f"v = {2*a}·{t} + {b} = {2*a*t+b}.","Vận tốc là đạo hàm của quãng đường.")
@reg(11,"Đạo hàm")
def _(r):
    a,b=r.randint(1,4),r.randint(-5,5);x=r.randint(-2,3)
    return FL(GT,"Đạo hàm cấp hai",f"Cho f(x) = {a}x³{sg(b)}x². Tính f″({x}).",6*a*x+2*b,"f′ = 3ax² + 2bx, f″ = 6ax + 2b.",f"f″({x}) = {6*a*x+2*b}.","Đạo hàm hai lần.")
@reg(11,"Quan hệ song song trong không gian")
def _(r):
    a=2*r.randint(2,10)
    return FL(HH,"Đường trung bình trong không gian",f"Hình chóp S.ABCD có AB = {a} cm. Gọi M, N là trung điểm SA, SB. Tính MN (cm).",a//2,"MN là đường trung bình của tam giác SAB.",f"MN = {a} : 2 = {a//2}.","MN ∥ AB và MN = AB/2.")
@reg(11,"Quan hệ song song trong không gian")
def _(r):
    return MC(r,HH,"Giao tuyến","Hình chóp S.ABCD có đáy là hình bình hành. Giao tuyến của hai mặt phẳng (SAB) và (SCD) là đường thẳng:","qua S và song song với AB",["SA","qua S và song song với AD","SO (O là tâm đáy)"],"AB ∥ CD.","Hai mặt phẳng chứa hai đường song song thì giao tuyến song song với chúng.","Định lí về giao tuyến.") if r.random()<0.25 else None
@reg(11,"Quan hệ vuông góc trong không gian")
def _(r):
    a=r.randint(1,6);k=r.choice([1,3])
    ang={1:45,3:60}[k]
    return MC(r,HH,"Góc giữa đường thẳng và mặt phẳng",f"Hình chóp S.ABCD đáy là hình vuông cạnh {a}, SA ⊥ (ABCD), SA = {a}{'√3' if k==3 else ''}. Góc giữa SB và mặt đáy bằng:",f"{ang}°",[x for x in ["30°","45°","60°","90°"] if x!=f"{ang}°"],"Hình chiếu của SB lên đáy là AB.",f"tan SBA = SA/AB = {'√3' if k==3 else '1'} ⇒ {ang}°.","Góc giữa đường và mặt = góc với hình chiếu.")
@reg(11,"Quan hệ vuông góc trong không gian")
def _(r):
    a=r.randint(1,6);h=3*r.randint(1,4)
    return FL(HH,"Thể tích khối chóp",f"Khối chóp S.ABCD có đáy là hình vuông cạnh {a}, SA ⊥ (ABCD) và SA = {h}. Tính thể tích khối chóp.",a*a*h//3,"V = 1/3 · S đáy · h.",f"{a*a} × {h} : 3 = {a*a*h//3}.","Chiều cao là SA.")
@reg(11,"Quan hệ vuông góc trong không gian")
def _(r):
    a=r.randint(1,9)
    return FL(HH,"Thể tích lăng trụ",f"Lăng trụ đứng ABC.A′B′C′ có đáy tam giác vuông cân tại A, AB = {2*a}, cạnh bên AA′ = {a}. Tính thể tích khối lăng trụ.",2*a**3,"V = S đáy · h.",f"S đáy = {2*a*a}; V = {2*a*a} × {a} = {2*a**3}.","V lăng trụ = Bh.")
@reg(11,"Mẫu số liệu ghép nhóm")
def _(r):
    f=[r.randint(2,10) for _ in range(4)];lo=r.choice([0,10,20]);w=10
    mids=[lo+w*i+w/2 for i in range(4)];m=sum(a*b for a,b in zip(f,mids))/sum(f)
    if (m*100)!=int(m*100): return None
    return FL(TK,"Số trung bình ghép nhóm",f"Mẫu ghép nhóm: [{lo}; {lo+10}): {f[0]}; [{lo+10}; {lo+20}): {f[1]}; [{lo+20}; {lo+30}): {f[2]}; [{lo+30}; {lo+40}): {f[3]}. Số trung bình là bao nhiêu? (ghi số thập phân)",round(m,2),"Dùng giá trị đại diện là trung điểm mỗi nhóm.",f"x̄ = Σ fᵢxᵢ / n = {vn(round(m,2))}.","x̄ = Σfᵢcᵢ/n.")
@reg(11,"Mẫu số liệu ghép nhóm")
def _(r):
    lo=r.choice([0,20,40]);f=[r.randint(2,8) for _ in range(4)];n=sum(f)
    if n%2: f[0]+=1;n+=1
    cum=0
    for i,x in enumerate(f):
        if cum+x>=n/2: break
        cum+=x
    me=lo+10*i+Fr(n,2)-cum
    me=lo+10*i+Fr(Fr(n,2)-cum,x)*10
    if (me*100).denominator!=1: return None
    return FL(TK,"Trung vị ghép nhóm",f"Mẫu ghép nhóm (độ dài nhóm 10): [{lo}; {lo+10}): {f[0]}; [{lo+10}; {lo+20}): {f[1]}; [{lo+20}; {lo+30}): {f[2]}; [{lo+30}; {lo+40}): {f[3]}. Tính trung vị (ghi số thập phân nếu cần).",float(me),"Mₑ = a + (n/2 − C)/f · h.",f"Nhóm chứa trung vị [{lo+10*i}; {lo+10*i+10}) ⇒ Mₑ = {vn(float(me))}.","C là tần số tích lũy trước nhóm đó.")
@reg(11,"Quy tắc tính xác suất")
def _(r):
    p,q=r.choice([Fr(1,2),Fr(2,3),Fr(3,4),Fr(4,5),Fr(3,5)]),r.choice([Fr(1,2),Fr(2,3),Fr(3,4),Fr(4,5),Fr(7,10)])
    return FL(XS,"Biến cố độc lập – ít nhất",f"Hai xạ thủ bắn độc lập, xác suất trúng lần lượt là {F(p)} và {F(q)}. Xác suất để có ít nhất một người bắn trúng là bao nhiêu? (ghi phân số tối giản)",1-(1-p)*(1-q),"Dùng biến cố đối: cả hai đều trượt.",f"1 − {F(1-p)}·{F(1-q)} = {F(1-(1-p)*(1-q))}.","P(ít nhất 1) = 1 − P(không ai).")
@reg(11,"Quy tắc tính xác suất")
def _(r):
    a,b,ab=r.choice([(Fr(1,2),Fr(1,3),Fr(1,6)),(Fr(2,5),Fr(1,2),Fr(1,5)),(Fr(3,5),Fr(1,4),Fr(3,20)),(Fr(1,2),Fr(2,5),Fr(1,10))])
    return FL(XS,"Công thức cộng",f"Cho P(A) = {F(a)}, P(B) = {F(b)}, P(AB) = {F(ab)}. Tính P(A ∪ B) (ghi phân số tối giản).",a+b-ab,"P(A ∪ B) = P(A) + P(B) − P(AB).",f"= {F(a+b-ab)}.","Công thức cộng xác suất.")

# ================= LỚP 12 =================
@reg(12,"Khảo sát hàm số")
def _(r):
    b=r.randint(1,3);lo,hi=-b-r.randint(0,2),b+r.randint(1,2);c=r.randint(-5,5)
    f=lambda x:x**3-3*b*b*x+c
    M=max(f(lo),f(hi),f(-b),f(b));
    return FL(GT,"Giá trị lớn nhất trên đoạn",f"Tìm giá trị lớn nhất của hàm số y = x³ − {3*b*b}x{sg(c)} trên đoạn [{lo}; {hi}].",M,"Tính y tại các điểm cực trị trong đoạn và hai đầu mút.",f"y(−{b}) = {f(-b)}, y({b}) = {f(b)}, y({lo}) = {f(lo)}, y({hi}) = {f(hi)} ⇒ max = {M}.","So sánh giá trị tại điểm tới hạn và đầu mút.")
@reg(12,"Khảo sát hàm số")
def _(r):
    a=r.choice([12,18,24,30,36,48,60])
    x=a//6
    return FL(GT,"Bài toán tối ưu – hộp không nắp",f"Từ tấm tôn hình vuông cạnh {a} cm, cắt bỏ bốn hình vuông bằng nhau ở bốn góc rồi gập thành hộp không nắp. Cạnh hình vuông cắt bỏ bằng bao nhiêu xăng-ti-mét để thể tích hộp lớn nhất?",x,"V(x) = x(a − 2x)², 0 < x < a/2.",f"V′ = (a − 2x)(a − 6x) = 0 ⇒ x = a/6 = {x}.","Khảo sát hàm thể tích.")
@reg(12,"Khảo sát hàm số")
def _(r):
    c=r.randint(-6,6);a=r.randint(1,5);d=r.randint(1,9)
    if a*c==-d: return None
    return FL(GT,"Tiệm cận đứng",f"Đồ thị hàm số y = ({cf(a,"x")}{sg(d)})/(x{sg(-c)}) có tiệm cận đứng x = m. Tìm m.".replace("x + 0)","x)").replace("x − 0)","x)"),c,"Nghiệm của mẫu (tử khác 0 tại đó).",f"x = {c}.","TCĐ: x = −d/c.")
@reg(12,"Khảo sát hàm số")
def _(r):
    b=r.randint(1,4)
    return MC(r,GT,"Khoảng nghịch biến",f"Hàm số y = x³ − {3*b*b}x + 1 nghịch biến trên khoảng:",f"(−{b}; {b})",[f"(−∞; −{b})",f"({b}; +∞)",f"(0; {2*b})"],"Giải y′ < 0.",f"y′ = 3x² − {3*b*b} < 0 ⇔ −{b} < x < {b}.","Xét dấu đạo hàm.")
@reg(12,"Khảo sát hàm số")
def _(r):
    k=r.randint(1,5)
    return FL(GT,"Số điểm cực trị",f"Hàm số y = x⁴ − {2*k*k}x² + 1 có bao nhiêu điểm cực trị?",3,"y′ = 4x(x² − k²).",f"y′ = 0 có 3 nghiệm 0, ±{k} ⇒ 3 cực trị.","Hàm trùng phương ab < 0 có 3 cực trị.") if r.random()<0.3 else None
@reg(12,"Nguyên hàm và tích phân")
def _(r):
    a=r.randint(1,4);c=r.randint(-5,5);x=r.randint(1,3)
    return FL(GT,"Nguyên hàm thỏa điều kiện",f"F(x) là một nguyên hàm của f(x) = {3*a}x² + 2x thỏa mãn F(0) = {c}. Tính F({x}).",a*x**3+x*x+c,"F(x) = {a}x³ + x² + C.".replace("{a}",str(a)),f"C = {c} ⇒ F({x}) = {a*x**3+x*x+c}.","Dùng điều kiện để tìm C.")
@reg(12,"Nguyên hàm và tích phân")
def _(r):
    k=r.randint(1,4)
    return FL(GT,"Diện tích giữa parabol và trục hoành",f"Tính diện tích hình phẳng giới hạn bởi parabol y = x² − {k*k} và trục hoành (ghi phân số tối giản nếu cần).",Fr(4*k**3,3),f"Giao điểm x = ±{k}; S = ∫|x² − {k*k}|dx.",f"S = 4·{k}³/3 = {F(Fr(4*k**3,3))}.","Tích phân trên đoạn giữa hai nghiệm.")
@reg(12,"Nguyên hàm và tích phân")
def _(r):
    b=r.randint(1,3)
    return FL(GT,"Thể tích khối tròn xoay",f"Quay hình phẳng giới hạn bởi y = x, y = 0, x = 0, x = {3*b} quanh trục Ox được khối tròn xoay có thể tích kπ. Tìm k.",9*b**3,"V = π∫ y² dx.",f"π∫₀^{3*b} x² dx = π·{27*b**3}/3 = {9*b**3}π.","V = π∫f²(x)dx.")
@reg(12,"Nguyên hàm và tích phân")
def _(r):
    a,b=r.randint(1,5),r.randint(1,5);c=r.randint(2,6)
    return FL(GT,"Tính chất tích phân",f"Biết ∫₀^{c} f(x)dx = {a} và ∫₀^{c} g(x)dx = {b}. Tính ∫₀^{c} [2f(x) − 3g(x)]dx.",2*a-3*b,"Tích phân tuyến tính.",f"2·{a} − 3·{b} = {2*a-3*b}.","∫(αf + βg) = α∫f + β∫g.")
@reg(12,"Nguyên hàm và tích phân")
def _(r):
    v0=r.choice([10,15,20]);a=r.choice([2,5])
    t=v0//a
    return FL(GT,"Quãng đường khi phanh",f"Ô tô đang chạy với vận tốc {v0} m/s thì phanh, vận tốc v(t) = {v0} − {a}t (m/s). Từ lúc phanh đến khi dừng, ô tô đi được bao nhiêu mét?",Fr(v0*t,2) if (v0*t)%2 else v0*t//2,"Quãng đường = ∫ v(t)dt từ 0 đến lúc v = 0.",f"Dừng tại t = {t}; S = ∫₀^{t} ({v0} − {a}t)dt = {vn(v0*t/2)}.","Ứng dụng tích phân trong vật lí.") if (v0*t)%2==0 else None
@reg(12,"Phương pháp tọa độ trong không gian")
def _(r):
    a,b,c=r.randint(-4,4),r.randint(-4,4),r.randint(1,4);x,y,z=r.randint(-3,3),r.randint(-3,3),r.randint(-3,3)
    d=-(a*x+b*y+c*z)
    return FL(HH,"Phương trình mặt phẳng",f"Mặt phẳng (P) đi qua M({x}; {y}; {z}) và có vectơ pháp tuyến n→ = ({a}; {b}; {c}) có phương trình {a}x{sg(b)}y{sg(c)}z + d = 0. Tìm d.".replace(" + 0y","").replace(" − 0y",""),d,"a(x − x₀) + b(y − y₀) + c(z − z₀) = 0.",f"d = −({a}·{x} + {b}·{y} + {c}·{z}) = {d}.","Thay M vào phương trình.")
@reg(12,"Phương pháp tọa độ trong không gian")
def _(r):
    a,b,c=r.choice([(1,2,2),(2,1,2),(2,2,1),(2,3,6),(1,4,8)]);n=int(math.sqrt(a*a+b*b+c*c));x,y,z=r.randint(-3,3),r.randint(-3,3),r.randint(-3,3);d=r.randint(-10,10)
    v=Fr(abs(a*x+b*y+c*z+d),n)
    return FL(HH,"Khoảng cách điểm – mặt phẳng",f"Tính khoảng cách từ M({x}; {y}; {z}) đến mặt phẳng (P): {cf(a,"x")} + {cf(b,"y")} + {cf(c,"z")}{sg(d)} = 0 (ghi phân số tối giản nếu cần).",v,"d = |ax₀ + by₀ + cz₀ + d| / √(a² + b² + c²).",f"|{a*x+b*y+c*z+d}| / {n} = {F(v)}.","Công thức khoảng cách.")
@reg(12,"Phương pháp tọa độ trong không gian")
def _(r):
    x,y,z=r.randint(-4,4),r.randint(-4,4),r.randint(-4,4);a,b,c=r.randint(-3,3),r.randint(-3,3),r.randint(1,3);t=r.randint(-3,3)
    return MC(r,HH,"Điểm thuộc đường thẳng",f"Đường thẳng d: x = {ln(x,a)}; y = {ln(y,b)}; z = {ln(z,c)}. Điểm nào sau đây thuộc d?",f"({x+a*t}; {y+b*t}; {z+c*t})",[f"({x+a*t+1}; {y+b*t}; {z+c*t})",f"({x-a*t}; {y+b*t}; {z+c*t})" if a*t else f"({x}; {y+1}; {z})",f"({a}; {b}; {c})"],"Thay t để được tọa độ.",f"t = {t} ⇒ ({x+a*t}; {y+b*t}; {z+c*t}).","Mỗi giá trị t cho một điểm.") if t!=0 else None
@reg(12,"Phương pháp tọa độ trong không gian")
def _(r):
    n=r.choice([(1,1,0),(1,0,1),(0,1,1)]);ang=45
    return MC(r,HH,"Góc giữa hai mặt phẳng",f"Góc giữa mặt phẳng (P): {n[0]}x + {n[1]}y + {n[2]}z + 1 = 0 và mặt phẳng (Oxy) bằng:".replace("0x + ","").replace(" + 0y","").replace(" + 0z","").replace("1x","x").replace("1y","y").replace("1z","z"),"90°" if n[2]==0 else "45°",["30°","60°","0°"] if n[2]==0 else ["30°","60°","90°"],"cos φ = |n₁→·n₂→| / (|n₁→|·|n₂→|).","Tính theo vectơ pháp tuyến.","(Oxy) có VTPT k→ = (0; 0; 1).")
@reg(12,"Vectơ và tọa độ trong không gian")
def _(r):
    A=[r.randint(-4,4) for _ in range(3)];B=[r.randint(-4,4) for _ in range(3)];C=[r.randint(-4,4) for _ in range(3)]
    G=[Fr(A[i]+B[i]+C[i],3) for i in range(3)]
    if any(g.denominator!=1 for g in G): return None
    return MC(r,HH,"Trọng tâm tam giác",f"Cho A({A[0]}; {A[1]}; {A[2]}), B({B[0]}; {B[1]}; {B[2]}), C({C[0]}; {C[1]}; {C[2]}). Trọng tâm G của tam giác ABC là:",f"({G[0]}; {G[1]}; {G[2]})",[f"({A[0]+B[0]+C[0]}; {A[1]+B[1]+C[1]}; {A[2]+B[2]+C[2]})",f"({G[0]+1}; {G[1]}; {G[2]})",f"({G[0]}; {G[1]-1}; {G[2]+1})"],"Trung bình cộng tọa độ ba đỉnh.","G = ((x_A + x_B + x_C)/3; …).","Công thức trọng tâm.")
@reg(12,"Vectơ và tọa độ trong không gian")
def _(r):
    a=[r.randint(-3,3) for _ in range(3)];b=[r.randint(-3,3) for _ in range(3)]
    if sum(x*y for x,y in zip(a,b))==0: return None
    m=Fr(-sum(x*y for x,y in zip(a,b)),1)
    return FL(HH,"Hai vectơ vuông góc",f"Cho u→ = ({a[0]}; {a[1]}; m) và v→ = ({b[0]}; {b[1]}; 1). Tìm m để u→ ⊥ v→.",-(a[0]*b[0]+a[1]*b[1]),"u→ ⊥ v→ ⇔ u→ · v→ = 0.",f"{a[0]*b[0]} + {a[1]*b[1]} + m = 0 ⇒ m = {-(a[0]*b[0]+a[1]*b[1])}.","Tích vô hướng bằng 0.")
@reg(12,"Độ phân tán của mẫu số liệu")
def _(r):
    m=r.randint(10,30);d=r.choice([1,2,3,4])
    xs=[m-d,m+d,m-d,m+d,m]
    v=Fr(4*d*d,5)
    return FL(TK,"Phương sai",f"Tính phương sai của mẫu số liệu: {', '.join(map(str,xs))} (ghi số thập phân).",float(v),"s² = (1/n)Σ(xᵢ − x̄)².",f"x̄ = {m}; s² = 4·{d*d}/5 = {vn(float(v))}.","Tính trung bình trước.")
@reg(12,"Độ phân tán của mẫu số liệu")
def _(r):
    lo=r.choice([20,30,40]);w=r.choice([5,10]);f=[r.randint(2,8) for _ in range(4)];n=sum(f)
    def q(p):
        t=p*n;c=0
        for i,x in enumerate(f):
            if c+x>=t: return lo+w*i+Fr(Fr(t)-c,x)*w
            c+=x
    dq=q(Fr(3,4))-q(Fr(1,4))
    if (dq*100).denominator!=1: return None
    return FL(TK,"Khoảng tứ phân vị ghép nhóm",f"Mẫu ghép nhóm (độ dài nhóm {w}): [{lo}; {lo+w}): {f[0]}; [{lo+w}; {lo+2*w}): {f[1]}; [{lo+2*w}; {lo+3*w}): {f[2]}; [{lo+3*w}; {lo+4*w}): {f[3]}. Tính khoảng tứ phân vị ΔQ (ghi số thập phân nếu cần).",float(dq),"ΔQ = Q₃ − Q₁, mỗi tứ phân vị tính bằng công thức nội suy.",f"Q₁ = {vn(float(q(Fr(1,4))))}, Q₃ = {vn(float(q(Fr(3,4))))} ⇒ ΔQ = {vn(float(dq))}.","Q = a + (k·n/4 − C)/f · h.")
@reg(12,"Xác suất có điều kiện")
def _(r):
    pa=r.choice([Fr(3,5),Fr(2,5),Fr(1,2),Fr(7,10)]);p1=r.choice([Fr(1,10),Fr(1,20),Fr(1,5)]);p2=r.choice([Fr(1,20),Fr(1,10),Fr(3,20)])
    pb=pa*p1+(1-pa)*p2
    if p1==p2: return None
    return FL(XS,"Xác suất toàn phần",f"Nhà máy có hai dây chuyền: dây chuyền I làm {F(pa*100)}% sản phẩm, tỉ lệ lỗi {F(p1*100)}%; dây chuyền II làm phần còn lại, tỉ lệ lỗi {F(p2*100)}%. Chọn ngẫu nhiên một sản phẩm. Xác suất sản phẩm bị lỗi là bao nhiêu? (ghi số thập phân)",float(pb),"P(B) = P(A)P(B|A) + P(Ā)P(B|Ā).",f"{vn(float(pa))}·{vn(float(p1))} + {vn(float(1-pa))}·{vn(float(p2))} = {vn(float(pb))}.","Công thức xác suất toàn phần.")
@reg(12,"Xác suất có điều kiện")
def _(r):
    pa=r.choice([Fr(3,5),Fr(1,2),Fr(2,5)]);p1=r.choice([Fr(1,10),Fr(1,5)]);p2=r.choice([Fr(1,20),Fr(1,10)])
    pb=pa*p1+(1-pa)*p2;post=pa*p1/pb
    return FL(XS,"Công thức Bayes",f"Dây chuyền I làm {F(pa*100)}% sản phẩm với tỉ lệ lỗi {F(p1*100)}%; dây chuyền II làm phần còn lại với tỉ lệ lỗi {F(p2*100)}%. Biết một sản phẩm bị lỗi, xác suất nó do dây chuyền I làm ra là bao nhiêu? (ghi phân số tối giản)",post,"P(A|B) = P(A)P(B|A)/P(B).",f"P(B) = {F(pb)} ⇒ P(A|B) = {F(post)}.","Công thức Bayes.")
@reg(12,"Xác suất có điều kiện")
def _(r):
    n=r.randint(6,10);k=r.randint(2,n-3)
    p=Fr(k-1,n-1)
    return FL(XS,"Lấy không hoàn lại",f"Hộp có {n} bóng đèn, trong đó {k} bóng hỏng. Lấy lần lượt 2 bóng không hoàn lại. Biết bóng thứ nhất hỏng, xác suất bóng thứ hai cũng hỏng là bao nhiêu? (ghi phân số tối giản)",p,"Sau lần 1 còn n − 1 bóng, trong đó k − 1 bóng hỏng.",f"({k} − 1)/({n} − 1) = {F(p)}.","P(B|A) với không gian mẫu thu hẹp.")
