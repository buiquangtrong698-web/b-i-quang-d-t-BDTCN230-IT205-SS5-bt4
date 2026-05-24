branch = int(input("Hãy nhập số chi nhánh: "))

if branch == 0:
    print("Kết thúc chương trình!")
    exit()
    
text = ""
for i in range(1, branch + 1):
    print(f"Chi nhánh {i}:\n")
    for j in range(1, 3):
        number_of_students = int(input(f"Nhập số học viên đi học của lớp {j}: "))

        while number_of_students < 0:
            number_of_students = int(input("Số học viên không hợp lệ. Vui lòng nhập lại: "))
                
        if number_of_students == 0:
            text = "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái"
        elif number_of_students < 20:
            text = "Lớp cần được nhắc nhở theo dõi"
        elif number_of_students >= 20:
            text = "Lớp học ổn định"
            
        print(f"Chi nhánh {i} - Lớp {j}: {text}")
            