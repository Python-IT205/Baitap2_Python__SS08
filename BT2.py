# 1. Phân Tích Input/Output
# Chức năng 1: Nhập dữ liệu sản phẩm và xem báo cáo thống kê
# Input

# Output

# Tên shop (string)

# Tên shop sau khi strip()

# Tên sản phẩm (string)

# Tên sản phẩm viết hoa chữ cái đầu mỗi từ (.title())

# Mô tả sản phẩm (string)

# Mô tả sau strip(), độ dài, chữ thường, chữ hoa

# Danh mục sản phẩm (string)

# Danh mục chuẩn hóa: thường + xóa khoảng trắng thừa

# Danh sách từ khóa (string, cách nhau bởi dấu phẩy)

# Danh sách đã chuẩn hóa, số lượng từ khóa

# Chức năng 2: Chuẩn hóa tên Shop
# Input

# Output

# Tên shop: " Rikkei Education Mall "

# "shop-rikkei-education-mall"

# Quy tắc: strip() → lower() → thay " " bằng "-" → thêm tiền tố "shop-"

# Chức năng 3: Kiểm tra mã giảm giá hợp lệ
# Input

# Output

# Mã giảm giá (string)

# Mã hợp lệ hoặc lý do lỗi cụ thể

# Quy tắc: Không rỗng, không khoảng trắng, 6-12 ký tự, viết hoa, chỉ chữ+số, bắt đầu "SALE"

# Chức năng 4: Tìm kiếm và thay thế từ khóa
# Input

# Output

# Từ khóa cần tìm

# Số lần xuất hiện

# Từ khóa thay thế

# Mô tả sau khi thay thế

# 2. Đề Xuất Giải Pháp
# Các phương thức xử lý chuỗi cần sử dụng:
# Phương thức

# Mô tả

# strip()

# Loại bỏ khoảng trắng đầu/cuối

# lower()

# Chuyển thành chữ thường

# upper()

# Chuyển thành chữ hoa

# title()

# Viết hoa chữ cái đầu mỗi từ

# split()

# Tách chuỗi thành danh sách

# replace()

# Thay thế chuỗi

# count()

# Đếm số lần xuất hiện

# len()

# Độ dài chuỗi

# isupper()

# Kiểm tra viết hoa

# isalnum()

# Kiểm tra chữ và số

# startswith()

# Kiểm tra bắt đầu bằng

# Các bước thực hiện:
# Khởi tạo biến toàn cục lưu trữ dữ liệu sản phẩm
# Hiển thị menu và xử lý lựa chọn
# Kiểm tra edge cases trước khi xử lý
# Thực hiện chức năng tương ứng


# Khởi tạo các biến bên ngoài vòng lặp để dùng chung cho tất cả các case
user_name = ""
title_video = ""
description = ""
list_hastag = ""

while True:
    print("+=======================================================+")
    print("|                    HỆ THỐNG QUẢN LÍ                    ")
    print("+=======================================================+")
    print("|             1.Nhập và phân tích video                 |")
    print("|             2.Chuẩn hoá tên tài khoản                 |")
    print("|             3.Kiểm tra tính hợp lệ của hastag       |")
    print("|             4.Tìm kiếm và thay thế từ khoá trong mô tả|")
    print("|             5.Thoát chương trình                     |")
    print(" +======================================================+")
    select = input("Chọn số: ")

    match select:
        case "1":
            print("Nhập và phân tích thông tin video")
            user_name = input("Nhập tên tài khoản: ")
            title_video = input("Tiêu đề video: ")
            description = input("Nhập mô tả video: ")
            list_hastag = input("Nhập danh sách hastag: ")
            print("==== Đã qua xử lý, hiển thị!===")
            print(f"Tên tài khoản: {user_name.strip()}")
            print(f"Tên tiêu đề: {title_video.title().strip()}")
            print(f"Mô tả: {description.strip()}")
            print(f"Độ dài mô tả: {len(description)}")
            print(f"Số lượng từ trong mô tả: {description.count(' ') + 1}")
            new_list = list_hastag.split(",")
            new_list_temp = "".join(new_list)
            print(f"Danh sách hastag: {new_list_temp}")
            print(f"Số lượng hastag: {len(new_list)}")
            print(f"Mô tả chuyển thành thường: {description.lower()}")
            print(f"Mô tả chuyển thành in hoa: {description.upper()}")
            
        case "2":
            if user_name == "":
                print("Bạn cần nhập thông tin video trước (chọn 1)")
            else:
                print(f"Tên tài khoản trước khi chuẩn hoá: {user_name}")
                print(f"Tên tài khoản sau khi chuẩn hoá: {'@' + user_name.lower()}")
                
        case "3":
            if list_hastag == "":
                print("Bạn cần nhập thông tin video trước (chọn 1)")
            else:
                hastag = input("Nhập hastag: ")
                if hastag == "":
                    print("Không được rỗng")
                elif not hastag.startswith("#"):
                    print("Phải bắt đầu bằng #")
                elif " " in hastag:
                    print("Không được chứa khoảng trắng")
                elif len(hastag) < 2:
                    print("Phải có trên 2 ký tự")
                else:
                    print("Hastag hợp lệ")
                    list_hastag += "," + hastag
                    print(f"Danh sách hastag mới: {list_hastag}")
                    
        case "4":
            if description == "":
                print("Bạn cần nhập thông tin video trước (chọn 1)")
            else:
                find_keyworld = input("Nhập từ khóa cần tìm: ")
                replace_keyworld = input("Nhập từ khóa thay thế: ")
                count_world = description.count(find_keyworld)
                print(f"Số lần xuất hiện: {count_world}")
                if count_world > 0:
                    description = description.replace(find_keyworld, replace_keyworld)
                    print(f"Mô tả sau khi thay thế: {description}")
                else:
                    print("Không tìm thấy từ khóa")
                    
        case "5":
            print("Thoát chương trình")
            break
            
        case _:
            print("Lựa chọn không hợp lệ")