#Input:
#Họ và tên bệnh nhân (chuỗi).
#Tuổi bệnh nhân (số nguyên).

#Output:
#Phiếu khám bệnh điện tử gồm: Tên, Tuổi, Kết quả phân luồng.
#Hoặc thông báo lỗi nếu dữ liệu không hợp lệ.

#Đề xuất giải pháp
#Dùng cấu trúc if-elif-else để kiểm tra dữ liệu và phân loại.
#Kiểm tra lỗi trước: tên rỗng, tuổi âm hoặc > 150.
#Nếu hợp lệ phân loại theo quy tắc tuổi.
#In phiếu khám bệnh điện tử.

#Thuật toán:
#Nhập tên
#Nhập tuổi
#Nếu tên rỗng hoặc tuổi rỗng suy ra In lỗi
#Ngược lại:
#   Chuyển tuổi sang số nguyên
#    Nếu tuổi < 0 hoặc tuổi > 150 suy ra In lỗi
#    Ngược lại:
#        Nếu tuổi < 6 suy ra In "ƯU TIÊN: Bệnh nhi"
#        Ngược lại nếu tuổi >= 80 suy ra In "ƯU TIÊN: Người cao tuổi"
#        Ngược lại suy ra In "KHÁM THƯỜNG"
#       In phiếu khám bệnh điện tử (Tên, Tuổi, Kết quả)

name = input("Nhập họ và tên bệnh nhân: ")
age_input = input("Nhập tuổi bệnh nhân: ")

# Kiểm tra dữ liệu rỗng
if (name == "") or (age_input == ""):
    print("LỖI: Tên hoặc tuổi không được bỏ trống!")
else:
    age = int(age_input)
    if (age < 0) or (age > 150):
        print("LỖI: Tuổi nằm ngoài phạm vi con người (0-150)!")
    else:
        if (age < 6):
            result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
        elif (age >= 80):
            result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
        else:
            result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

        print("\n--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---")
        print("Họ và tên:", name)
        print("Tuổi:", age)
        print("Kết quả phân luồng:", result)