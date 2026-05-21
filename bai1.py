

'''
branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

for month in range(1, month_count + 1):
    for branch in range(1, branch_count + 1):
        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )

for month in range(1, month_count + 1):
    for branch in range(1, branch_count + 1):
        print(f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng")

- Cách duyệt hiện tại đang đặt tháng ở vòng lặp ngoài và chi nhánh ở vòng lặp trong.
-  để đúng như yêu cầu thì cần phải là vòng ngoài lặp các chi nhánh còn vòng trong mới là các tháng
'''
# Khởi tạo số lượng chi nhánh và tháng
branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3
result = ""
for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )
        result += f"Chi nhánh {branch} tháng {month}: {revenue} triệu đồng \n"
        
        
print("\n-------------- Kết quả --------------")        
print(result)