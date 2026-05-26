sender_name = ""
sender_phone = ""
pickup_address = ""
receiver_name = ""
receiver_phone = ""
delivery_address = ""
delivery_note = ""
check = False

while True:
    print("+========================================================+")
    print("|      HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS            |")
    print("+========================================================+")
    print("|1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê        |")
    print("|2. Chuẩn hóa mã đơn hàng                                |")
    print("|3. Ẩn số điện thoại khách hàng để bảo mật               |")
    print("|4. Tìm kiếm và thay thế từ khóa trong ghi chú giao hàng |")
    print("|5. Thoát chương trình                                   |")
    print("+========================================================+")
    
    menu_option = input("> Mời bạn chọn chức năng (1-5): ").strip()
    
    match menu_option:
        case "1":
            print("")
            print("+========================================================+")
            print("|        NHẬP DỮ LIỆU ĐƠN HÀNG VÀ XEM THỐNG KÊ           |")
            print("+========================================================+")
            
            # Tiến hành nhập liệu và kiểm tra ngay lập tức xem có phải là rỗng ko
            sender_name_input = input("Nhập tên người gửi: ")
            if sender_name_input.strip() == "":
                print("\n[LỖI] Tên người gửi không được bỏ trống!\n")
                continue
                
            sender_phone_input = input("Nhập số điện thoại người gửi: ")
            if sender_phone_input.strip() == "":
                print("\n[LỖI] Số điện thoại người gửi không được bỏ trống!\n")
                continue
                
            pickup_address_input = input("Nhập địa chỉ lấy hàng: ")
            if pickup_address_input.strip() == "":
                print("\n[LỖI] Địa chỉ lấy hàng không được bỏ trống!\n")
                continue
                
            receiver_name_input = input("Nhập tên người nhận: ")
            if receiver_name_input.strip() == "":
                print("\n[LỖI] Tên người nhận không được bỏ trống!\n")
                continue
                
            receiver_phone_input = input("Nhập số điện thoại người nhận: ")
            if receiver_phone_input.strip() == "":
                print("\n[LỖI] Số điện thoại người nhận không được bỏ trống!\n")
                continue
                
            delivery_address_input = input("Nhập địa chỉ giao hàng: ")
            if delivery_address_input.strip() == "":
                print("\n[LỖI] Địa chỉ giao hàng không được bỏ trống!\n")
                continue
                
            delivery_note_input = input("Nhập ghi chú giao hàng: ")
            if delivery_note_input.strip() == "":
                print("\n[LỖI] Ghi chú giao hàng không được bỏ trống!\n")
                continue
            
            # Gán dữ liệu thô vào các biến hệ thống sau khi đã vượt qua các bộ lọc trống
            sender_name = sender_name_input
            sender_phone = sender_phone_input
            pickup_address = pickup_address_input
            receiver_name = receiver_name_input
            receiver_phone = receiver_phone_input
            delivery_address = delivery_address_input
            delivery_note = delivery_note_input
            check = True  # đổi biến cờ để hoạt động bthuong
            
            # Chuẩn hóa các chuỗi cần thống kê dữ liệu
            clean_delivery_note = delivery_note.strip()
            
            # Đếm số lượng từ trong ghi chú không dùng list
            word_count_in_note = 0
            if clean_delivery_note != "":
                word_count_in_note = clean_delivery_note.count(" ") + 1
            
            # --- In báo cáo thống kê đơn hàng theo yêu cầu nghiệp vụ ---
            print("\n Hoàn tất thêm thông tin đơn hàng! BÁO CÁO THỐNG KÊ:")
            print(f"- Tên người gửi chuẩn hóa: {sender_name.strip().title()}")
            print(f"- Tên người nhận chuẩn hóa: {receiver_name.strip().title()}")
            print(f"- Địa chỉ lấy hàng chuẩn hóa: {pickup_address.strip()}")
            print(f"- Địa chỉ giao hàng chuẩn hóa: {delivery_address.strip()}")
            print(f"- Ghi chú giao hàng chuẩn hóa: {clean_delivery_note}")
            print(f"  + Độ dài ghi chú giao hàng: {len(clean_delivery_note)} ký tự")
            print(f"  + Số lượng từ trong ghi chú: {word_count_in_note} từ")
            print(f"  + Ghi chú giao hàng dạng chữ thường: {clean_delivery_note.lower()}")
            print(f"  + Ghi chú giao hàng dạng chữ hoa: {clean_delivery_note.upper()}\n")
            
        case "2":
            print("")
            print("+========================================================+")
            print("|                CHUẨN HÓA MÃ ĐƠN HÀNG                   |")
            print("+========================================================+")
            order_code_input = input("Nhập mã đơn hàng cần chuẩn hóa: ")
            
            if order_code_input.strip() == "":
                print("\n[LỖI] Mã đơn hàng nhập vào không được bỏ trống!\n")
                continue
                
            print(f"Mã đơn hàng ban đầu: \"{order_code_input}\"")
            
            # Tiến hành quy trình định dạng yêu cầu đề cho
            normalized_order_code = order_code_input.strip().upper()
            normalized_order_code = normalized_order_code.replace(" ", "-")
            
            # Nếu chuỗi mã chưa bắt đầu bằng "GRAB-" thì tự động thêm vào đầu chuỗi
            if not normalized_order_code.startswith("GRAB-"):
                normalized_order_code = "GRAB-" + normalized_order_code
                
            print(f"Mã đơn hàng sau khi được chuẩn hóa: \"{normalized_order_code}\"\n")
            
        case "3":
            if not check:
                print("\n[CẢNH BÁO] Hệ thống chưa có dữ liệu đơn hàng! Vui lòng chạy Chức năng 1 trước.\n")
                continue
                
            print("")
            print("+========================================================+")
            print("|              ẨN SỐ ĐIỆN THOẠI BẢO MẬT KHÁCH HÀNG       |")
            print("+========================================================+")
            
            clean_sender_phone = sender_phone.strip()
            clean_receiver_phone = receiver_phone.strip()
            
            if not clean_sender_phone.isdigit():
                print(f"[LỖI] Số điện thoại người gửi ({clean_sender_phone}) không hợp lệ! Chỉ được chứa chữ số.\n")
                continue
            if len(clean_sender_phone) != 10:
                print(f"[LỖI] Số điện thoại không hợp lệ: Số điện thoại người gửi phải có đúng 10 ký tự.\n")
                continue
                
            if not clean_receiver_phone.isdigit():
                print(f"[LỖI] Số điện thoại người nhận ({clean_receiver_phone}) không hợp lệ! Chỉ được chứa chữ số.\n")
                continue
            if len(clean_receiver_phone) != 10:
                print(f"[LỖI] Số điện thoại không hợp lệ: Số điện thoại người nhận phải có đúng 10 ký tự.\n")
                continue
            
            hidden_sender_phone = clean_sender_phone[0:3] + "*****" + clean_sender_phone[8:10]
            hidden_receiver_phone = clean_receiver_phone[0:3] + "*****" + clean_receiver_phone[8:10]
            
            print("Xử lý bảo mật thành công:")
            print(f"SĐT người gửi: {hidden_sender_phone}")
            print(f"SĐT người nhận: {hidden_receiver_phone}\n")
            
        case "4":
            if not check:
                print("\n[LỖI] Chưa có ghi chú giao hàng để tìm kiếm! Vui lòng chạy Chức năng 1 trước.\n")
                continue
                
            print("")
            print("+========================================================+")
            print("|       TÌM KIẾM VÀ THAY THẾ TỪ KHÓA TRONG GHI CHÚ       |")
            print("+========================================================+")
            print(f"Ghi chú đơn hàng hiện tại:\n{delivery_note}\n")
            
            find_keyword = input("Từ khóa cần tìm: ")
            replace_keyword = input("Từ khóa thay thế: ")
            
            # Kiểm tra xem từ khóa cần tìm kiếm có tồn tại bên trong chuỗi ghi chú hay không
            if find_keyword in delivery_note:
                # Đếm số lần xuất hiện của từ khóa cũ trong toàn bộ chuỗi văn bản ghi chú
                match_count = delivery_note.count(find_keyword)
                # Thực hiện thay thế hoàn toàn chuỗi cũ thành chuỗi mới
                delivery_note = delivery_note.replace(find_keyword, replace_keyword)
                
                print(f"\nSố lần xuất hiện của từ khóa: {match_count}")
                print(f"Ghi chú đơn hàng sau khi thay thế:\n{delivery_note}\n")
            else:
                print(f"\n[THÔNG BÁO] Không tìm thấy từ khóa \"{find_keyword}\" trong ghi chú giao hàng.\n")
                
        case "5":
            print("\nThoát chương trình!!! Cảm ơn bạn đã sử dụng hệ thống GrabExpress.")
            break
            
        case _:
            print("\nLỰA CHỌN KHÔNG HỢP LỆ!!!!")
            print("VUI LÒNG NHẬP LỰA CHỌN CHÍNH XÁC TỪ 1 ĐẾN 5.\n")