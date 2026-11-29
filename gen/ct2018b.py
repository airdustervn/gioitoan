# Bổ sung dạng câu mới (đợt 2) cho các chương còn ít dạng – lớp 6–12, CT GDPT 2018.
import math
from fractions import Fraction as Fr
from ct2018 import reg, MC, FL, vn, near, SH, HH, DS, TK, XS, GT, LG, TH, T

# ---------- LỚP 6 ----------
@reg(6,"Tính chia hết")
def _(r):
    p=r.choice([2,3,5,7]);q=r.choice([x for x in [3,5,7,11] if x!=p]);a,b=r.randint(1,3),r.randint(1,2);n=p**a*q**b
    return FL(SH,"Số ước",f"Số {n} có bao nhiêu ước số tự nhiên?",(a+1)*(b+1),"Phân tích ra thừa số nguyên tố.",f"{n} = {p}^{a} · {q}^{b} ⇒ ({a}+1)({b}+1) = {(a+1)*(b+1)} ước.","n = pᵃ·qᵇ có (a+1)(b+1) ước.")
@reg(6,"Tính chia hết")
def _(r):
    a=r.randint(2,9)*10+r.randint(0,9);d=r.choice([3,9])
    x=[k for k in range(10) if (a*10+k)%d==0]
    return FL(SH,"Tìm chữ số",f"Tìm chữ số x nhỏ nhất để số {a}x chia hết cho {d} (x là chữ số hàng đơn vị).",x[0],f"Tổng các chữ số chia hết cho {d}.",f"x = {x[0]}.",f"Dấu hiệu chia hết cho {d}.")
@reg(6,"Số thập phân")
def _(r):
    a=round(r.uniform(1,20),2);b=round(r.uniform(1,20),2)
    return MC(r,SH,"So sánh số thập phân",f"Số nào lớn nhất trong các số sau?",vn(max(a,b,a+0.1,b-0.1)),[vn(min(a,b)),vn(round(b-0.1,2)),vn(round((a+b)/2,2))],"So sánh phần nguyên rồi phần thập phân.","Chọn số lớn nhất.","So sánh từng hàng từ trái sang phải.") if abs(a-b)>0.3 else None
@reg(6,"Số thập phân")
def _(r):
    P=r.choice([120000,250000,480000]);k=r.choice([0.5,1.5,2.5,0.75])
    return MC(r,SH,"Nhân số thập phân",f"Một mét vải giá {P:,} đồng. Mua {vn(k)} m vải hết bao nhiêu đồng?".replace(",","."),f"{int(P*k):,}".replace(",","."),[f"{int(P*k+P/2):,}".replace(",","."),f"{int(P/k):,}".replace(",","."),f"{int(P*k*10):,}".replace(",",".")],"Giá × số mét.",f"{P} × {vn(k)} = {int(P*k)}.","Nhân với số thập phân.")
@reg(6,"Hình phẳng trong thực tiễn")
def _(r):
    a,b,h=r.randint(4,15),r.randint(16,30),r.randint(3,12)
    return MC(r,HH,"Diện tích hình thang",f"Hình thang có hai đáy {a} m và {b} m, chiều cao {h} m. Diện tích là:",f"{vn((a+b)*h/2)} m²",[f"{(a+b)*h} m²",f"{vn((a+b)/2)} m²",f"{a*b} m²"],"(đáy lớn + đáy bé) × cao : 2.",f"({a} + {b}) × {h} : 2 = {vn((a+b)*h/2)}.","S hình thang = (a + b)h/2.")
@reg(6,"Hình phẳng trong thực tiễn")
def _(r):
    a=r.randint(5,20);b=r.randint(5,20);g=r.choice([1,2])
    return MC(r,HH,"Chu vi hình chữ nhật",f"Mảnh vườn hình chữ nhật dài {a+b} m, rộng {b} m. Người ta rào xung quanh, chừa {g} m làm cổng. Cần bao nhiêu mét rào?",f"{2*(a+2*b)-g} m",[f"{2*(a+2*b)} m",f"{(a+b)*b} m",f"{2*(a+2*b)+g} m"],"Chu vi trừ phần cổng.",f"2 × ({a+b} + {b}) − {g} = {2*(a+2*b)-g}.","Chu vi = 2(dài + rộng).")
@reg(6,"Dữ liệu và xác suất thực nghiệm")
def _(r):
    n=r.choice([20,30,40,50]);k=r.randint(3,n//2)
    return FL(XS,"Xác suất thực nghiệm",f"Gieo xúc xắc {n} lần, mặt 6 chấm xuất hiện {k} lần. Xác suất thực nghiệm của biến cố “không ra mặt 6 chấm” là bao nhiêu? (ghi phân số tối giản)",Fr(n-k,n),"Số lần không ra mặt 6 chia tổng số lần.",f"({n} − {k})/{n} = {Fr(n-k,n)}.","Biến cố đối.")
@reg(6,"Dữ liệu và xác suất thực nghiệm")
def _(r):
    xs=[r.randint(2,12) for _ in range(5)];d=["T2","T3","T4","T5","T6"]
    return FL(TK,"Đọc bảng số liệu",f"Số sách bán được: T2: {xs[0]}, T3: {xs[1]}, T4: {xs[2]}, T5: {xs[3]}, T6: {xs[4]} quyển. Ngày bán nhiều nhất hơn ngày bán ít nhất bao nhiêu quyển?",max(xs)-min(xs),"Tìm giá trị lớn nhất và nhỏ nhất.",f"{max(xs)} − {min(xs)} = {max(xs)-min(xs)}.","Đọc kĩ bảng số liệu.")

# ---------- LỚP 7 ----------
@reg(7,"Hình khối trong thực tiễn")
def _(r):
    a=r.randint(3,12)
    return FL(HH,"Thể tích hình lập phương",f"Một bể hình lập phương cạnh {a} dm. Bể chứa được nhiều nhất bao nhiêu lít nước?",a**3,"1 dm³ = 1 lít.",f"{a}³ = {a**3} dm³ = {a**3} lít.","V = a³.")
@reg(7,"Hình khối trong thực tiễn")
def _(r):
    a,b,h=r.randint(3,10),r.randint(3,10),r.randint(4,12)
    return FL(HH,"Diện tích xung quanh",f"Hình hộp chữ nhật có đáy {a} cm × {b} cm, chiều cao {h} cm. Diện tích xung quanh là bao nhiêu cm²?",2*(a+b)*h,"Sxq = chu vi đáy × chiều cao.",f"2 × ({a} + {b}) × {h} = {2*(a+b)*h}.","Sxq = 2(a + b)h.")
@reg(7,"Quan hệ trong tam giác")
def _(r):
    a,b=r.randint(40,80),r.randint(40,80);c=180-a-b
    if c<=0 or len({a,b,c})<3: return None
    big=["BC","AC","AB"][[a,b,c].index(max(a,b,c))]
    return MC(r,HH,"Góc và cạnh đối diện",f"Tam giác ABC có Â = {a}°, B̂ = {b}°. Cạnh lớn nhất của tam giác là:",big,[x for x in ["BC","AC","AB"] if x!=big]+["Không xác định"],"Cạnh đối diện với góc lớn nhất là cạnh lớn nhất.",f"Ĉ = {c}°; góc lớn nhất đối diện {big}.","Góc lớn hơn đối diện cạnh lớn hơn.")
@reg(7,"Quan hệ trong tam giác")
def _(r):
    a,b=r.randint(3,9),r.randint(10,16)
    return FL(HH,"Bất đẳng thức tam giác",f"Tam giác cân có hai cạnh dài {a} cm và {b} cm. Chu vi tam giác là bao nhiêu xăng-ti-mét?",a+2*b,"Cạnh bên không thể là cạnh ngắn (vì a + a < b).",f"Cạnh bên {b} cm: {a} + {b} + {b} = {a+2*b}.","Kiểm tra bất đẳng thức tam giác.") if 2*a<=b else None
@reg(7,"Tỉ lệ thức và đại lượng tỉ lệ")
def _(r):
    k=r.randint(2,9);x=r.randint(2,10)
    return FL(DS,"Đại lượng tỉ lệ thuận",f"y tỉ lệ thuận với x, khi x = {x} thì y = {k*x}. Tính y khi x = {x+3}.",k*(x+3),"Tìm hệ số tỉ lệ k = y/x.",f"k = {k}; y = {k} × {x+3} = {k*(x+3)}.","y = kx.")
@reg(7,"Tam giác bằng nhau")
def _(r):
    a=r.randint(30,80)
    return FL(HH,"Góc tương ứng",f"ΔABC = ΔDEF, biết Â = {a}°, Ê = {r.randint(30,180-a-10) if False else 60}°. Tính số đo góc C (độ).",180-a-60,"Hai tam giác bằng nhau có các góc tương ứng bằng nhau.",f"B̂ = Ê = 60°; Ĉ = 180 − {a} − 60 = {120-a}.","Góc tương ứng bằng nhau.") if a<110 else None
@reg(7,"Biến cố và xác suất")
def _(r):
    n=r.randint(10,30);k=r.randint(1,n-1)
    return FL(XS,"Xác suất",f"Trong hộp có {n} viên bi, trong đó {k} viên màu đỏ. Lấy ngẫu nhiên 1 viên. Xác suất lấy được bi không phải màu đỏ là bao nhiêu? (ghi phân số tối giản)",Fr(n-k,n),"Đếm số bi không đỏ.",f"({n} − {k})/{n} = {Fr(n-k,n)}.","P(không A) = 1 − P(A).")
@reg(7,"Thu thập và biểu diễn dữ liệu")
def _(r):
    n=r.choice([40,50,60,80]);p=r.choice([10,15,20,25,30,35])
    return FL(TK,"Biểu đồ hình quạt",f"Biểu đồ hình quạt tròn cho thấy {p}% trong {n} học sinh thích môn Toán. Có bao nhiêu học sinh thích môn Toán?",n*p//100,"Số học sinh = tổng × tỉ lệ %.",f"{n} × {p}% = {n*p//100}.","Đổi phần trăm ra số lượng.") if n*p%100==0 else None

# ---------- LỚP 8 ----------
@reg(8,"Phân thức đại số")
def _(r):
    a=r.randint(1,9)
    return MC(r,DS,"Cộng phân thức",f"Kết quả của 1/(x − {a}) + 1/(x + {a}) là:",f"2x/(x² − {a*a})",[f"2/(x² − {a*a})",f"2x/(x² + {a*a})",f"{2*a}/(x² − {a*a})"],"Quy đồng mẫu thức chung x² − a².",f"[(x + {a}) + (x − {a})]/(x² − {a*a}) = 2x/(x² − {a*a}).","Mẫu chung (x − a)(x + a).")
@reg(8,"Phân thức đại số")
def _(r):
    a=r.randint(2,9)
    return MC(r,DS,"Phân thức bằng nhau",f"Phân thức ({a}x)/({a}x²) (x ≠ 0) bằng phân thức nào?","1/x",["x",f"{a}/x",f"1/{a}x"],"Rút gọn cả tử và mẫu cho ax.",f"{a}x/({a}x²) = 1/x.","Chia tử và mẫu cho nhân tử chung.")
@reg(8,"Định lí Pythagore")
def _(r):
    p,q,h=r.choice([(3,4,5),(5,12,13),(8,15,17),(7,24,25),(20,21,29)])
    s=sorted([p,q,h]);c=r.choice([True,False])
    tri=(s[0],s[1],s[2]) if c else (s[0],s[1],s[2]+1)
    return MC(r,HH,"Định lí Pythagore đảo",f"Tam giác có ba cạnh {tri[0]} cm, {tri[1]} cm, {tri[2]} cm có phải là tam giác vuông không?","Có" if c else "Không",["Không" if c else "Có","Chỉ khi là tam giác cân","Không đủ dữ kiện"],"Kiểm tra a² + b² = c² với c lớn nhất.",f"{tri[0]}² + {tri[1]}² = {tri[0]**2+tri[1]**2}, {tri[2]}² = {tri[2]**2}.","Pythagore đảo.")
@reg(8,"Định lí Pythagore")
def _(r):
    a=r.randint(2,12)
    return MC(r,HH,"Đường chéo hình vuông",f"Hình vuông cạnh {a} cm có đường chéo dài:",f"{a}√2 cm",[f"{2*a} cm",f"{a}√3 cm",f"{a*a} cm"],"Đường chéo là cạnh huyền tam giác vuông cân.",f"d = √({a}² + {a}²) = {a}√2.","d = a√2.")
@reg(8,"Định lí Thalès")
def _(r):
    k=r.choice([2,3,4]);ab=k*r.randint(2,6)
    return MC(r,HH,"Tỉ số đoạn thẳng",f"Cho AB = {ab} cm, CD = {ab*k} cm. Tỉ số AB/CD bằng:",f"1/{k}",[f"{k}",f"{k}/1".replace("/1",""),f"1/{k+1}"] if False else [f"{k}",f"1/{k+1}",f"{k-1}/{k}"],"Lập tỉ số độ dài cùng đơn vị.",f"{ab}/{ab*k} = 1/{k}.","Tỉ số hai đoạn thẳng.")
@reg(8,"Tam giác đồng dạng")
def _(r):
    a,b,c=r.randint(3,8),r.randint(4,9),r.randint(5,10);k=r.choice([2,3])
    return MC(r,HH,"Cạnh tương ứng",f"ΔABC ∽ ΔDEF với AB = {a}, BC = {b}, DE = {a*k}. Độ dài EF là:",b*k,[b+k,b*k+1,a*k],"Tỉ số đồng dạng k = DE/AB.",f"k = {k}; EF = {b} × {k} = {b*k}.","Cạnh tương ứng tỉ lệ.")
@reg(8,"Hình khối trong thực tiễn")
def _(r):
    a,h=r.randint(3,12),r.randint(4,15)
    return FL(HH,"Thể tích hình chóp",f"Một khối bê tông hình chóp tứ giác đều có cạnh đáy {a} dm, chiều cao {3*h} dm. Thể tích khối bê tông là bao nhiêu dm³?",a*a*h,"V = 1/3 · S đáy · h.",f"{a}² × {3*h} : 3 = {a*a*h}.","V hình chóp = S·h/3.")
@reg(8,"Xác suất của biến cố")
def _(r):
    n=r.randint(20,40)
    c=sum(1 for i in range(1,n+1) if i%2==0 or i%5==0)
    return FL(XS,"Xác suất",f"Chọn ngẫu nhiên một số trong các số từ 1 đến {n}. Xác suất chọn được số chia hết cho 2 hoặc cho 5 là bao nhiêu? (ghi phân số tối giản)",Fr(c,n),"Đếm số chia hết cho 2, cho 5, trừ phần chung.",f"{c}/{n} = {Fr(c,n)}.","Quy tắc cộng: |A ∪ B| = |A| + |B| − |A ∩ B|.")

# ---------- LỚP 9 ----------
@reg(9,"Phương trình, bất phương trình bậc nhất")
def _(r):
    a=r.randint(2,9);b=r.randint(-10,10);c=r.randint(-10,20)
    return MC(r,DS,"Bất phương trình",f"Nghiệm của bất phương trình {a}x {'+' if b>=0 else '−'} {abs(b)} ≤ {c} là:",f"x ≤ {vn(Fr(c-b,a))}",[f"x ≥ {vn(Fr(c-b,a))}",f"x ≤ {vn(Fr(c+b,a))}",f"x < {vn(Fr(c-b,a))}"],"Chuyển vế, chia cho số dương.",f"x ≤ {vn(Fr(c-b,a))}.","Chia số dương giữ chiều.")
@reg(9,"Hệ phương trình bậc nhất hai ẩn")
def _(r):
    x,y=r.randint(-5,6),r.randint(-5,6);a,b=r.randint(1,4),r.randint(1,4)
    return MC(r,DS,"Nghiệm của hệ",f"Hệ phương trình x + y = {x+y}; {a}x − {b}y = {a*x-b*y} có nghiệm (x; y) là:",f"({x}; {y})",[f"({y}; {x})",f"({x+1}; {y-1})",f"({-x}; {-y})"],"Cộng đại số hoặc thế.",f"(x; y) = ({x}; {y}).","Thử lại vào cả hai phương trình.") if x!=y else None
@reg(9,"Hệ phương trình bậc nhất hai ẩn")
def _(r):
    a,b=r.randint(3,9),r.randint(3,9)
    return MC(r,DS,"Số nghiệm của hệ",f"Hệ phương trình {a}x + {b}y = 1; {2*a}x + {2*b}y = 3 có bao nhiêu nghiệm?","Vô nghiệm",["Một nghiệm","Vô số nghiệm","Hai nghiệm"],"So sánh tỉ số các hệ số.",f"{a}/{2*a} = {b}/{2*b} ≠ 1/3 ⇒ vô nghiệm.","a/a′ = b/b′ ≠ c/c′ ⇒ vô nghiệm.")
@reg(9,"Đường tròn")
def _(r):
    R=r.randint(5,15);d=r.randint(1,R-1)
    n=R*R-d*d;k=1
    for i in range(int(n**.5),1,-1):
        if n%(i*i)==0: k=i;break
    m=n//(k*k);sr=lambda c,m:(f"{c}√{m}" if m>1 else f"{c}") if c!=1 else (f"√{m}" if m>1 else "1")
    ans=sr(2*k,m)+" cm"
    return MC(r,HH,"Dây cung",f"Đường tròn (O; {R} cm), dây AB cách tâm O một khoảng {d} cm. Độ dài AB bằng:",ans,[sr(k,m)+" cm",f"{2*(R-d)} cm",f"{2*R} cm"],"Đường kính vuông góc với dây thì đi qua trung điểm dây.",f"AB = 2√({R}² − {d}²).","AB = 2√(R² − d²).")
@reg(9,"Góc với đường tròn")
def _(r):
    a=2*r.randint(15,80)
    return MC(r,HH,"Góc ở tâm",f"Góc ở tâm AOB chắn cung AB có số đo {a}°. Góc nội tiếp ACB chắn cung nhỏ AB có số đo:",f"{a//2}°",[f"{a}°",f"{180-a//2}°",f"{2*a}°"],"Góc nội tiếp bằng nửa góc ở tâm cùng chắn một cung.",f"{a} : 2 = {a//2}°.","Góc nội tiếp = ½ số đo cung bị chắn.") if a<180 else None
@reg(9,"Góc với đường tròn")
def _(r):
    a=r.randint(50,130)
    return MC(r,HH,"Tứ giác nội tiếp",f"Tứ giác ABCD nội tiếp đường tròn có Â = {a}°. Góc C bằng:",f"{180-a}°",[f"{a}°",f"{360-a}°",f"{90+a//2}°"],"Tổng hai góc đối của tứ giác nội tiếp bằng 180°.",f"180 − {a} = {180-a}.","Tứ giác nội tiếp: góc đối bù nhau.")
@reg(9,"Đa giác đều")
def _(r):
    n=r.choice([5,6,8,9,10,12])
    return FL(HH,"Góc ngoài đa giác đều",f"Mỗi góc ngoài của đa giác đều {n} cạnh bằng bao nhiêu độ?",360/n,"Tổng các góc ngoài bằng 360°.",f"360 : {n} = {vn(360/n)}°.","Góc ngoài = 360°/n.")
@reg(9,"Đa giác đều")
def _(r):
    a=r.randint(2,10)
    return MC(r,HH,"Lục giác đều",f"Lục giác đều cạnh {a} cm nội tiếp đường tròn có bán kính:",f"{a} cm",[f"{2*a} cm",f"{a}√3 cm",f"{vn(a/2)} cm"],"Lục giác đều gồm 6 tam giác đều.",f"R = {a} cm.","Lục giác đều: R = cạnh.")
@reg(9,"Hình khối trong thực tiễn")
def _(r):
    R=r.randint(1,6)
    return MC(r,HH,"Thể tích hình cầu",f"Quả bóng hình cầu bán kính {R} dm có thể tích là:",f"{vn(Fr(4*R**3,3))}π dm³",[f"{4*R*R}π dm³",f"{R**3}π dm³",f"{2*R**3}π dm³"],"V = 4/3 πR³.",f"4/3 · π · {R}³ = {vn(Fr(4*R**3,3))}π.","V cầu = 4πR³/3.")
@reg(9,"Hình khối trong thực tiễn")
def _(r):
    R=r.randint(1,9)
    return FL(HH,"Diện tích mặt cầu",f"Diện tích mặt cầu bán kính {R} cm bằng kπ cm². Tìm k.",4*R*R,"S = 4πR².",f"4 · {R}² = {4*R*R}.","S mặt cầu = 4πR².")
@reg(9,"Tần số và tần số tương đối")
def _(r):
    xs=[r.randint(1,8) for _ in range(4)];i=xs.index(max(xs))
    return MC(r,TK,"Mốt",f"Bảng tần số điểm kiểm tra: 7 điểm: {xs[0]}; 8 điểm: {xs[1]}; 9 điểm: {xs[2]}; 10 điểm: {xs[3]}. Giá trị có tần số lớn nhất là:",f"{7+i} điểm",[f"{7+j} điểm" for j in range(4) if j!=i],"Chọn giá trị có tần số lớn nhất.",f"{7+i} điểm (tần số {max(xs)}).","Mốt là giá trị xuất hiện nhiều nhất.") if xs.count(max(xs))==1 else None
@reg(9,"Tần số và tần số tương đối")
def _(r):
    n=r.choice([20,25,40,50]);k=r.randint(2,n-2)
    return FL(TK,"Tần số",f"Khảo sát {n} học sinh, tần số tương đối của nhóm thích bóng đá là {vn(k*100/n)}%. Có bao nhiêu học sinh thích bóng đá?",k,"Tần số = N × tần số tương đối.",f"{n} × {vn(k*100/n)}% = {k}.","nᵢ = N · fᵢ.")
@reg(9,"Xác suất")
def _(r):
    return MC(r,XS,"Không gian mẫu","Tung hai đồng xu cân đối. Xác suất để cả hai đồng xu đều sấp là:","1/4",["1/2","1/3","3/4"],"Không gian mẫu có 4 kết quả.","SS là 1 trong 4 kết quả: 1/4.","Liệt kê: SS, SN, NS, NN.")
@reg(9,"Xác suất")
def _(r):
    a,b=r.randint(2,6),r.randint(2,6)
    return FL(XS,"Xác suất",f"Một túi có {a} quả cầu xanh và {b} quả cầu đỏ. Lấy lần lượt 2 quả có hoàn lại. Xác suất cả hai quả đều xanh là bao nhiêu? (ghi phân số tối giản)",Fr(a*a,(a+b)**2),"Hai lần lấy độc lập.",f"({a}/{a+b})² = {Fr(a*a,(a+b)**2)}.","Có hoàn lại: nhân xác suất.")
@reg(9,"Hệ thức lượng trong tam giác vuông")
def _(r):
    p,q,h=r.choice([(3,4,5),(6,8,10),(9,12,15),(12,16,20),(15,20,25)])
    return FL(HH,"Đường cao tam giác vuông",f"Tam giác ABC vuông tại A có AB = {p}, AC = {q}. Đường cao AH bằng bao nhiêu? (ghi số thập phân)",p*q/h,"AH · BC = AB · AC.",f"AH = {p} · {q} : {h} = {vn(p*q/h)}.","AH = AB·AC/BC.")
@reg(9,"Hệ thức lượng trong tam giác vuông")
def _(r):
    a=r.choice([30,45,60])
    v={30:"√3",45:"1",60:"√3/3"}[a]
    return MC(r,LG,"Tỉ số lượng giác",f"Giá trị của cot {a}° là:",v,[x for x in ["√3","1","√3/3","1/2"] if x!=v],"cot α = 1/tan α.",f"cot {a}° = {v}.","Bảng giá trị góc đặc biệt.")

# ---------- LỚP 10 ----------
@reg(10,"Ba đường conic")
def _(r):
    a,b=r.choice([(5,3),(5,4),(10,6),(13,5)])
    return MC(r,HH,"Độ dài trục elip",f"Elip x²/{a*a} + y²/{b*b} = 1 có độ dài trục lớn bằng:",2*a,[a,2*b,a+b],"Trục lớn = 2a.",f"2a = {2*a}.","Elip: trục lớn 2a, trục nhỏ 2b.")
@reg(10,"Ba đường conic")
def _(r):
    a,b=r.choice([(5,3),(5,4),(10,6),(13,5)])
    return FL(HH,"Trục nhỏ elip",f"Elip x²/{a*a} + y²/{b*b} = 1 có độ dài trục nhỏ bằng bao nhiêu?",2*b,"Trục nhỏ = 2b.",f"2b = {2*b}.","Elip chính tắc.")
@reg(10,"Số đặc trưng của mẫu số liệu")
def _(r):
    xs=[r.randint(1,20) for _ in range(5)]
    return MC(r,TK,"Số trung bình",f"Số trung bình của mẫu số liệu {', '.join(map(str,xs))} là:",vn(sum(xs)/5),[vn(sorted(xs)[2]),vn((max(xs)+min(xs))/2),vn(sum(xs)/4)],"Tổng chia số giá trị.",f"{sum(xs)} : 5 = {vn(sum(xs)/5)}.","x̄ = Σx/n.") if sum(xs)/5!=sorted(xs)[2] else None
@reg(10,"Số đặc trưng của mẫu số liệu")
def _(r):
    xs=sorted(r.randint(1,30) for _ in range(8))
    q1=(xs[1]+xs[2])/2;q3=(xs[5]+xs[6])/2
    return MC(r,TK,"Khoảng tứ phân vị",f"Mẫu số liệu đã sắp xếp: {', '.join(map(str,xs))}. Khoảng tứ phân vị ΔQ bằng:",vn(q3-q1),[vn(xs[-1]-xs[0]),vn(q3),vn(q3-q1+1)],"ΔQ = Q3 − Q1.",f"Q1 = {vn(q1)}, Q3 = {vn(q3)} ⇒ ΔQ = {vn(q3-q1)}.","Tứ phân vị chia mẫu thành 4 phần.")
@reg(10,"Hệ thức lượng trong tam giác")
def _(r):
    b,c=r.randint(3,10),r.randint(3,10)
    return MC(r,HH,"Diện tích tam giác",f"Tam giác ABC có AB = {c}, AC = {b}, Â = 30°. Diện tích tam giác là:",vn(b*c/4),[vn(b*c/2),vn(b*c),vn(b*c/4*1.732)],"S = ½·b·c·sin A.",f"½ · {b} · {c} · ½ = {vn(b*c/4)}.","sin 30° = 1/2.")
@reg(10,"Hệ thức lượng trong tam giác")
def _(r):
    a,b=r.randint(30,70),r.randint(30,70)
    return MC(r,HH,"Góc còn lại",f"Tam giác ABC có Â = {a}°, B̂ = {b}°. Giá trị sin C bằng sin của góc nào?",f"sin {a+b}°",[f"sin {180-a}°",f"sin {abs(a-b)}°",f"sin {90-a}°"],"C = 180° − (A + B), sin(180° − x) = sin x.",f"sin C = sin({a}° + {b}°).","Góc bù có sin bằng nhau.")
@reg(10,"Đại số tổ hợp")
def _(r):
    n=r.randint(5,9);k=r.randint(2,3)
    return FL(TH,"Tổ hợp",f"Có bao nhiêu cách chọn {k} học sinh từ {n} học sinh để đi trực nhật?",math.comb(n,k),"Chọn không thứ tự: tổ hợp.",f"C({n}, {k}) = {math.comb(n,k)}.","C(n,k) = n!/(k!(n−k)!).")
@reg(10,"Đại số tổ hợp")
def _(r):
    n=r.randint(4,7)
    return FL(TH,"Hoán vị",f"Có bao nhiêu cách xếp {n} bạn ngồi thành một hàng ngang?",math.factorial(n),"Hoán vị n phần tử.",f"{n}! = {math.factorial(n)}.","Pₙ = n!.")
@reg(10,"Bất phương trình bậc nhất hai ẩn")
def _(r):
    a,b,c=r.randint(1,5),r.randint(1,5),r.randint(6,20)
    return FL(DS,"Miền nghiệm",f"Có bao nhiêu điểm có tọa độ là số tự nhiên (x; y) với x ≥ 1, y ≥ 1 thỏa mãn {a if a>1 else ""}x + {b if b>1 else ""}y ≤ {c}?",sum(1 for x in range(1,c+1) for y in range(1,c+1) if a*x+b*y<=c),"Liệt kê theo từng giá trị của x.","Đếm các cặp thỏa mãn.","Kiểm tra từng điểm nguyên.")
@reg(10,"Xác suất cổ điển")
def _(r):
    n=r.randint(3,6)
    return FL(XS,"Xếp ngẫu nhiên",f"Xếp ngẫu nhiên {n} bạn (trong đó có An và Bình) thành một hàng. Xác suất để An và Bình đứng cạnh nhau là bao nhiêu? (ghi phân số tối giản)",Fr(2*math.factorial(n-1),math.factorial(n)),"Coi An – Bình là một khối.",f"2·{n-1}!/{n}! = {Fr(2,n)}.","Kĩ thuật buộc phần tử.")

# ---------- LỚP 11 ----------
@reg(11,"Dãy số, cấp số cộng, cấp số nhân")
def _(r):
    u,d,n=r.randint(-5,10),r.randint(2,6),r.randint(8,20)
    return FL(DS,"Tổng cấp số cộng",f"Cấp số cộng có u₁ = {u}, d = {d}. Tính tổng {n} số hạng đầu.",n*(2*u+(n-1)*d)//2,"Sₙ = n(2u₁ + (n − 1)d)/2.",f"S = {n}·(2·{u} + {n-1}·{d})/2 = {n*(2*u+(n-1)*d)//2}.","Công thức tổng CSC.")
@reg(11,"Dãy số, cấp số cộng, cấp số nhân")
def _(r):
    u,q,n=r.randint(1,5),r.choice([2,3]),r.randint(4,7)
    return FL(DS,"Số hạng cấp số nhân",f"Cấp số nhân có u₁ = {u}, q = {q}. Tính u{''.join('₀₁₂₃₄₅₆₇₈₉'[int(c)] for c in str(n))}.",u*q**(n-1),"uₙ = u₁·qⁿ⁻¹.",f"{u}·{q}^{n-1} = {u*q**(n-1)}.","CSN: uₙ = u₁qⁿ⁻¹.")
@reg(11,"Hàm số mũ và lôgarit")
def _(r):
    a=r.choice([2,3,5]);n=r.randint(2,5)
    return FL(DS,"Tính lôgarit",f"Tính log_{a}({a**n}).",n,"log_a(aⁿ) = n.",f"log_{a}({a**n}) = {n}.","Định nghĩa lôgarit.")
@reg(11,"Hàm số mũ và lôgarit")
def _(r):
    a=r.choice([2,3]);k=r.randint(2,5)
    return FL(DS,"Phương trình mũ",f"Giải phương trình {a}^(x − 1) = {a**k}.",k+1,"Đưa về cùng cơ số.",f"x − 1 = {k} ⇒ x = {k+1}.","aᶠ = aᵍ ⇔ f = g.")
@reg(11,"Quan hệ vuông góc trong không gian")
def _(r):
    a=r.randint(2,10)
    return FL(HH,"Khoảng cách",f"Hình lập phương ABCD.A′B′C′D′ cạnh {a} cm. Khoảng cách từ A đến mặt phẳng (A′B′C′D′) bằng bao nhiêu xăng-ti-mét?",a,"AA′ vuông góc với mặt đáy trên.",f"d = AA′ = {a}.","Cạnh bên vuông góc với đáy.")
@reg(11,"Quan hệ vuông góc trong không gian")
def _(r):
    return MC(r,HH,"Góc giữa hai đường thẳng","Trong hình lập phương ABCD.A′B′C′D′, góc giữa hai đường thẳng AB và B′C′ bằng:","90°",["45°","60°","0°"],"B′C′ ∥ BC.","Góc (AB, B′C′) = góc (AB, BC) = 90°.","Chuyển về hai đường cắt nhau.")
@reg(11,"Quy tắc tính xác suất")
def _(r):
    p=r.choice([Fr(1,2),Fr(1,3),Fr(2,5),Fr(3,4)])
    return MC(r,XS,"Biến cố đối",f"Cho P(A) = {vn(p)}. Khi đó P(Ā) bằng:",vn(1-p),[vn(p),vn(1-p/2),vn(p/2)],"P(Ā) = 1 − P(A).",f"1 − {vn(p)} = {vn(1-p)}.","Biến cố đối.") if 1-p!=p else None
@reg(11,"Mẫu số liệu ghép nhóm")
def _(r):
    f=[r.randint(2,12) for _ in range(4)]
    return MC(r,TK,"Cỡ mẫu",f"Mẫu ghép nhóm có tần số các nhóm lần lượt {', '.join(map(str,f))}. Cỡ mẫu là:",sum(f),[sum(f)-f[0],max(f),len(f)],"Cộng các tần số.",f"n = {sum(f)}.","Cỡ mẫu = tổng tần số.")
@reg(11,"Đạo hàm")
def _(r):
    a,b,x=r.randint(1,5),r.randint(-5,5),r.randint(-3,3)
    return FL(GT,"Giá trị đạo hàm",f"Cho f(x) = {a}x³ {'+' if b>=0 else '−'} {abs(b)}x. Tính f′({x}).",3*a*x*x+b,"f′(x) = 3ax² + b.",f"f′({x}) = {3*a*x*x+b}.","(xⁿ)′ = nxⁿ⁻¹.")

# ---------- LỚP 12 ----------
@reg(12,"Khảo sát hàm số")
def _(r):
    a=r.randint(1,4);b=r.randint(1,6)
    return FL(GT,"Cực trị",f"Hàm số y = x³ − {3*b*b}x + {a} đạt cực đại tại x = ?",-b,"Giải y′ = 0 và xét dấu.",f"y′ = 3x² − {3*b*b} = 0 ⇔ x = ±{b}; cực đại tại x = −{b}.","Hàm bậc ba a > 0: cực đại ở nghiệm nhỏ.")
@reg(12,"Khảo sát hàm số")
def _(r):
    a,c=r.randint(1,6),r.randint(1,6)
    return FL(GT,"Tiệm cận",f"Đồ thị hàm số y = ({a}x + 1)/(x − {c}) có tiệm cận ngang y = m. Tìm m.",a,"Tỉ số hệ số của x.",f"m = {a}.","y = (ax + b)/(cx + d): TCN y = a/c.")
@reg(12,"Nguyên hàm và tích phân")
def _(r):
    a,b=r.randint(1,3),r.randint(2,4)
    return FL(GT,"Tích phân",f"Tính ∫₀^{b} {2*a}x dx.",a*b*b,"Nguyên hàm của 2ax là ax².",f"{a}x² |₀^{b} = {a*b*b}.","∫xⁿ dx = xⁿ⁺¹/(n + 1).")
@reg(12,"Nguyên hàm và tích phân")
def _(r):
    k=r.randint(2,6)
    return FL(GT,"Diện tích hình phẳng",f"Tính diện tích hình phẳng giới hạn bởi y = {k}, y = 0, x = 0, x = {k}.",k*k,"Hình chữ nhật.",f"S = {k} · {k} = {k*k}.","S = ∫|f(x)|dx.")
@reg(12,"Vectơ và tọa độ trong không gian")
def _(r):
    a=[r.randint(-5,5) for _ in range(3)];b=[r.randint(-5,5) for _ in range(3)]
    return FL(HH,"Tích vô hướng",f"Cho u = ({a[0]}; {a[1]}; {a[2]}), v = ({b[0]}; {b[1]}; {b[2]}). Tính u · v.",sum(x*y for x,y in zip(a,b)),"Nhân các tọa độ tương ứng rồi cộng.",f"= {sum(x*y for x,y in zip(a,b))}.","u·v = x₁x₂ + y₁y₂ + z₁z₂.")
@reg(12,"Vectơ và tọa độ trong không gian")
def _(r):
    p,q,h=r.choice([(1,2,3),(2,3,6),(1,4,8),(2,6,9),(4,4,7)])
    return FL(HH,"Độ dài vectơ",f"Tính độ dài vectơ u = ({p}; {-q}; {h if (p*p+q*q+h*h)**.5%1 else h}).",int((p*p+q*q+h*h)**.5) if (p*p+q*q+h*h)**.5%1==0 else None,"|u| = √(x² + y² + z²).","Tính căn tổng bình phương.","Độ dài vectơ.") if (p*p+q*q+h*h)**.5%1==0 else None
@reg(12,"Phương pháp tọa độ trong không gian")
def _(r):
    a,b,c=r.randint(-5,5),r.randint(-5,5),r.randint(-5,5);R=r.randint(1,9)
    return FL(HH,"Bán kính mặt cầu",f"Mặt cầu (x − {a})² + (y − {b})² + (z − {c})² = {R*R} có bán kính bằng bao nhiêu?".replace("− -","+ "),R,"Dạng chính tắc (x − a)² + … = R².",f"R = √{R*R} = {R}.","Đọc bán kính từ phương trình.")
@reg(12,"Phương pháp tọa độ trong không gian")
def _(r):
    x,y,z=r.randint(-5,5),r.randint(-5,5),r.randint(-5,5)
    return FL(HH,"Khoảng cách tới mặt phẳng tọa độ",f"Khoảng cách từ điểm M({x}; {y}; {z}) đến mặt phẳng (Oxy) bằng bao nhiêu?",abs(z),"Khoảng cách đến (Oxy) là |z|.",f"d = |{z}| = {abs(z)}.","d(M, Oxy) = |z_M|.")
@reg(12,"Độ phân tán của mẫu số liệu")
def _(r):
    m=r.randint(5,20);d=r.choice([1,2,3])
    return MC(r,TK,"Phương sai",f"Mẫu số liệu {m-d}, {m+d}, {m-d}, {m+d} có phương sai bằng:",d*d,[d,2*d,d*d*2],"Mọi giá trị lệch trung bình đúng d.",f"s² = {d}² = {d*d}.","s² = trung bình bình phương độ lệch.")
@reg(12,"Độ phân tán của mẫu số liệu")
def _(r):
    lo=r.randint(10,40);w=r.choice([5,10])
    return MC(r,TK,"Khoảng biến thiên ghép nhóm",f"Mẫu ghép nhóm gồm các nhóm [{lo}; {lo+w}), [{lo+w}; {lo+2*w}), [{lo+2*w}; {lo+3*w}). Khoảng biến thiên của mẫu là:",3*w,[2*w,w,lo+3*w],"Đầu mút phải nhóm cuối trừ đầu mút trái nhóm đầu.",f"{lo+3*w} − {lo} = {3*w}.","R = a_k+1 − a₁.")
@reg(12,"Xác suất có điều kiện")
def _(r):
    n=r.randint(20,40);a=r.randint(5,n//2);b=r.randint(2,a-1)
    return MC(r,XS,"Xác suất có điều kiện",f"Lớp có {n} học sinh, {a} bạn giỏi Toán, trong đó {b} bạn giỏi cả Văn. Chọn ngẫu nhiên một bạn giỏi Toán. Xác suất bạn đó giỏi Văn là:",vn(Fr(b,a)),[vn(Fr(b,n)),vn(Fr(a,n)),vn(Fr(a-b,a))],"Thu hẹp không gian mẫu vào nhóm giỏi Toán.",f"{b}/{a} = {vn(Fr(b,a))}.","P(B|A) = n(AB)/n(A).") if Fr(b,a)!=Fr(a-b,a) else None
