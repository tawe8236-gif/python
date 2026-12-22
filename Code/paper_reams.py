#qty = 12
#unit_price = 2.5
#num1 = 1250
#num2 =500
#print (num1/num2)
#print (num1//num2)
#print (num1%num2)

#pages = 1250
#per_ream = 480
#print (f"{(pages / per_ream)}")
#customer =input("ชื่อลูกค้า :")
#page_count = int(input("จำนวนกระดาษ :" ))
#price = float(input("ราคา : "))

bw_rate = 1.50
color_rata = 8.00
binding_rate = 35.00
bw_pty = int(input("จำนวนหน้าขาวดำ : "))
color_pty = int(input("จำนวนหน้าสี:"))
binding_pty = int(input("จำนวนที่เข้าเล่ม:"))
print (f"ขาวดำ : {bw_rate:.2f}")
print (f"สี : {color_rata:.2f}")

bw_cost = bw_rate * bw_pty
color_cost = color_rata * color_pty
binding_cost = binding_rate * binding_pty
total=bw_cost + color_cost + binding_cost

print (f"ขาวดำเเผ่นละ {bw_rate:.2f}บาท")
print (f"สีเเผ่นละ {color_rata:.2f}บาท")
print (f"เข้าเล่ม เล่มละ {binding_rate:.2f}บาท")
print (f"ราคาหน้าขาวดำทั้งหมดที่ต้องจ่าย{bw_cost} บาท")
print (f"ราคาหน้าสีทั้งหมดที่ต้องจ่าย {color_cost} บาท")
print (f"ราคาเข้าเล่มทั้งหมดที่ต้องจ่าย{binding_cost}บาท")
print (f"ราคาทั้งหมดที่ต้องจ่าย {total}บาท")