# 1. Phân tích Input/OutputDữ liệu hệ thống lưu trữ (State): Một List chứa các String định dạng "MÃ_ĐƠN_HÀNG - TRẠNG_THÁI". Ban đầu: ["GE001 - PENDING", "GE002 - DELIVERING", "GE003 - CANCELLED"].Menu chính (Lựa chọn 1-4):1: Xuất danh sách dạng có thứ tự.2: Mở menu con để Thêm/Sửa/Xóa đơn theo vị trí (giao tiếp qua số thứ tự người dùng nhập).3: Đếm và hiển thị số lượng của 4 trạng thái chuẩn.4: Dừng vòng lặp hệ thống.2. Phương pháp giải quyết Edge Cases (Bẫy dữ liệu)Bẫy 1 (Chuẩn hóa): Dùng .strip().upper() cho cả mã và trạng thái trước khi ghép nối bằng dấu " - ".Bẫy 2 & 3 (Nhập vị trí sai/chữ): Dùng phương thức .isdigit() để kiểm tra chuỗi nhập vào có phải số nguyên dương hay không. Sau đó ép kiểu sang int và kiểm tra điều kiện 1 <= vi_tri <= len(order_list). Nếu thỏa mãn, chuyển sang index của Python bằng công thức: $\text{index} = \text{vi\_tri} - 1$.Bẫy 4 (Nhập sai menu): Áp dụng cấu trúc if-elif-else. Bất kỳ giá trị nào ngoài các số lựa chọn quy định sẽ báo lỗi và lặp lại menu.Bẫy 5 (Thống kê danh sách rỗng): Khởi tạo một dictionary đếm mặc định: {'PENDING': 0, 'DELIVERING': 0, 'COMPLETED': 0, 'CANCELLED': 0}. Khi duyệt list, dùng phương thức .split(" - ") để bóc tách trạng thái, tăng biến đếm tương ứng.3. Thiết kế luồng chương trình (Pseudocode)PlaintextKhởi tạo order_list = ["GE001 - PENDING", "GE002 - DELIVERING", "GE003 - CANCELLED"]

# Vòng lặp Menu chính (while True):
#     Nhập main_choice
#     Nếu main_choice == "1": In danh sách (Nếu rỗng -> Báo trống)
#     Nếu main_choice == "2":
#         Vòng lặp Menu con (while True):
#             Nhập sub_choice
#             Nếu sub_choice == "1" (Thêm): Nhập mã, trạng thái -> Chuẩn hóa -> append()
#             Nếu sub_choice == "2" (Sửa) hoặc "3" (Xóa):
#                 Nhập vi_tri_chuoi -> Nếu không .isdigit() hoặc ép kiểu int không hợp lệ -> Báo lỗi vị trí
#                 Nếu hợp lệ: 
#                    Sửa: Nhập dữ liệu mới -> Chuẩn hóa -> Gán vào order_list[vi_tri - 1]
#                    Xóa: pop(vi_tri - 1)
#             Nếu sub_choice == "4": break về menu chính
#             Ngược lại: Báo lựa chọn menu con không hợp lệ
#     Nếu main_choice == "3":
#         Khởi tạo bộ đếm 4 trạng thái = 0
#         Duyệt từng đơn hàng -> split(" - ") -> Lấy phần tử trạng thái -> Cộng dồn vào bộ đếm -> In kết quả
#     Nếu main_choice == "4": break thoát chương trình
#     Ngược lại: Báo lựa chọn menu chính không hợp lệ

order_list = ["GE001 - PENDING", "GE002 - DELIVERING", "GE003 - CANCELLED"]

while True:
    print("\n==== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS ====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2.Cap nhật đơn hàng (Thêm/Sửa/Xóa)")
    print("3. Thống kê số lượng đơn hàng theo trạng thái")
    print("4. Thoát")
    
    main_choice = input("Lựa chọn của bạn (1-4): ").strip()
    print("_" * 50)
    
    if main_choice == "1":
        if not order_list:
            print("Danh sách đơn hàng trống.")
        else:
            print("Danh sách đơn hàng:")
            for idx, order in enumerate(order_list, start=1):
                print(f"{idx}. {order}")
                
    elif main_choice == "2":
        while True:
            print("\n--- Menu cập nhật đơn hàng ---")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")
            
            sub_choice = input("Lựa chọn của bạn (1-4): ").strip()
            
            if sub_choice == "1":
                new_code = input("Nhập mã đơn hàng mới: ").strip().upper()
                new_status = input("Nhập trạng thái đơn hàng mới: ").strip().upper()
                new_order = f"{new_code} - {new_status}"
                order_list.append(new_order)
                print(f"Đơn hàng '{new_order}' đã được thêm vào danh sách.")
                
            elif sub_choice in ["2"]:
                pos_input = input("Nhập vị trí đơn hàng cần sửa (1-based index): ").strip()
                if not pos_input.isdigit():
                    print("Vị trí không hợp lệ. Vui lòng nhập số nguyên dương.")
                    continue
                pos = int(pos_input)
                if position < 1 or position > len(order_list):
                    print("Vị trí không hợp lệ. Vui lòng nhập số trong phạm vi danh sách.")
                else:
                    print(f"đang sửa đơn hàng tại vị trí {pos}: {order_list[pos - 1]}")
                    new_code = input("Nhập mã đơn hàng mới: ").strip().upper()
                    new_status = input("Nhập trạng thái đơn hàng mới: ").strip().upper()
                    if new_code == "" or new_status == "":
                        print("Mã đơn hàng và trạng thái không được để trống.")
                    else:
                        order_list[pos - 1] = f"{new_code} - {new_status}"
                        print(f"Đơn hàng tại vị trí {pos} đã được cập nhật thành: {order_list[pos - 1]}")
            elif sub_choice == "3":
                pos_input = input("Nhập vị trí đơn hàng cần xóa (1-based index): ").strip()
                if not pos_input.isdigit():
                    print("Vị trí không hợp lệ. Vui lòng nhập số nguyên dương.")
                    continue
                pos = int(pos_input)
                if position < 1 or position > len(order_list):
                    print("Vị trí không hợp lệ. Vui lòng nhập số trong phạm vi danh sách.")
                else:
                    deleted_order = order_list.pop(pos - 1)
                    print(f"Đơn hàng '{deleted_order}' đã được xóa khỏi danh sách.")
            elif sub_choice == "4":
                print("Quay lại menu chính.")
                break
            else:
                print("Lựa chọn không hợp lệ. Vui lòng nhập lại (1-4).")
    elif main_choice == "3":
        status = {'PENDING': 0, 'DELIVERING': 0, 'COMPLETED': 0, 'CANCELLED': 0}
        for order in order_list:
            if " - " in order:
                _, st = order.split(" - ", 1)
                st = st.strip().upper()
                if st in status:
                    status[st] += 1
                    
        print("=== THỐNG KÊ ĐƠN HÀNG ===")
        print(f"PENDING: {status['PENDING']}")
        print(f"DELIVERING: {status['DELIVERING']}")
        print(f"COMPLETED: {status['COMPLETED']}")
        print(f"CANCELLED: {status['CANCELLED']}")
        print(f"Tổng số đơn hàng: {len(order_list)}")
        
    elif main_choice == "4":
            print("Thoát chương trình. Hẹn gặp lại!")
            break
    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập lại (1-4).")
        