n = int(input("Nhập số lượng nhân viên: "))

if ( n < 0 ):
    print("Số lượng nhân viên không phù hợp!")
    exit()

for i in range (1,n+1):
    name = input("Nhập tên nhân viên: ")
    days_of_work = int(input("Nhập só ngày làm: "))

    if name.strip() == "":
        print("Tên nhân viên không được để trống")
    if days_of_work < 0 or days_of_work > 22:
        print("Dữ liệu không hợp lệ")
        continue

    if days_of_work == 0:
        print(f"Nhân viên {name} nghỉ toàn bộ tháng")
        continue

    for i in range (days_of_work):
        print("*", end = "")
    if (days_of_work >= 18):
        print("\nlàm việc chăm chỉ")
    elif (days_of_work < 10):
        print("\nLàm việc ít")
    else: 
        print("\nLàm việc bình thường")
