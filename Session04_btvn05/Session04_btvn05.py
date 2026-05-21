count = 0
sum = 0
count_check = 0
while True:
    count += 1
    customer = float(input(f"Khách hàng {count} - Nhập giá trị hóa đơn: "))
    sum += customer
    n = input("Bạn có muốn tiếp không (C/K): ").lower()
    if customer >= 1000000:
        count_check += 1
    if n.strip() == "k" :
        break
print("---BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE---")
print(f"Tổng số hóa đơn đã xử lý: {count} hóa đơn")
print(f"Tổng doanh thu ngày hôm nay: {sum} VND")
print(f"Số hóa đơn lớn (>= 1000000 VND): {count_check} hóa đơn")
print(f"Tỉ lệ hóa đơn lớn đạt: {(count_check / count) * 100}% trên tổng số đơn hàng")