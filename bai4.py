chon = ""
order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]
while chon != "4":
    chon = input("""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Cập nhật danh sách đơn hàng
3. Thống kê đơn hàng theo trạng thái
4. Thoát chương trình
Chọn:     """)
    match chon:
        case "1":
            index = 0
            for o in order_list:
                index += 1
                print(f"{index}.{o}")
        case "2":
            while True:
                chon2 = input("""
----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
1. Thêm đơn hàng mới
2. Sửa đơn hàng theo vị trí
3. Xóa đơn hàng theo vị trí
4. Quay lại menu chính   
Chọn:   """)
                match chon2:
                    case "1":
                        new_o = input("Nhập mã đơn hàng mới")
                        new_o = new_o.strip()
                        new_o = new_o.upper()
                        pding = input("Nhập trang thái")
                        pding = pding.strip()
                        pding = pding.upper()
                        order_list.append(f"{new_o} - {pding}")
                    case "2":
                        id_don = input("Nhập id cần cập nhật")
                        try:
                            index = order_list.index(id_don)
                            if index == -1:
                                print("Không tìm thấy mã")
                            else:
                                new_o = input("Nhập mã đơn hàng mới")
                                new_o = new_o.strip()
                                new_o = new_o.upper()
                                pding = input("Nhập trang thái")
                                pding = pding.strip()
                                pding = pding.upper()
                                text = f"{new_o} - {pding}"
                                order_list[index] = text
                        except:
                            print("Không tìm thấy mã")
                    case "3":
                        id_don = input("Nhập id cần xoá")
                        try:
                            index = order_list.index(id_don)
                            if index == -1:
                                print("Không tìm thấy mã")
                            else:
                                text = order_list.pop(index)
                                print("đã xoá", text)
                        except:
                            print("Không tìm thấy mã")
                    case "4":
                        break
        case "3":
            pending_count = sum(1 for o in order_list if "PENDING" in o)
            delivering_count = sum(1 for o in order_list if "DELIVERING" in o)
            cancelled_count = sum(1 for o in order_list if "CANCELLED" in o)

            print(f"- Chờ xử lý (PENDING): {pending_count}")
            print(f"- Đang giao (DELIVERING): {delivering_count}")
            print(f"- Đã hủy (CANCELLED): {cancelled_count}")
        case _:
            print("Nhập sai")