danh_sach_san_pham = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    lua_chon = input("Nhập lựa chọn: ")

    if lua_chon == "1":
        if len(danh_sach_san_pham) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")

            for vi_tri, san_pham in enumerate(danh_sach_san_pham, start=1):

                if san_pham["quantity"] == 0:
                    trang_thai = "Hết hàng"
                elif san_pham["quantity"] <= 5:
                    trang_thai = "Sắp hết hàng"
                else:
                    trang_thai = "Còn hàng"

                print(
                    f"{vi_tri}. Mã SP: {san_pham['product_id']} | "
                    f"Tên: {san_pham['product_name']} | "
                    f"Giá: {san_pham['price']} | "
                    f"Tồn kho: {san_pham['quantity']} | "
                    f"Đã bán: {san_pham['sold']} | "
                    f"Trạng thái: {trang_thai}"
                )

    elif lua_chon == "2":
        ma_san_pham = input(
            "Nhập mã sản phẩm khách muốn mua: "
        ).strip().upper()

        tim_thay = False

        for san_pham in danh_sach_san_pham:
            if san_pham["product_id"] == ma_san_pham:
                tim_thay = True

                so_luong_mua = input(
                    "Nhập số lượng khách mua: "
                )

                if not so_luong_mua.isdigit() or int(so_luong_mua) <= 0:
                    print("Số lượng mua không hợp lệ")
                    break

                so_luong_mua = int(so_luong_mua)

                if so_luong_mua > san_pham["quantity"]:
                    print("Số lượng trong kho không đủ để bán")
                    break

                san_pham["quantity"] -= so_luong_mua
                san_pham["sold"] += so_luong_mua

                thanh_toan = so_luong_mua * san_pham["price"]

                print("Bán hàng thành công")
                print("Khách cần thanh toán:", thanh_toan)
                break

        if not tim_thay:
            print("Không tìm thấy sản phẩm cần bán")

    elif lua_chon == "3":
        ma_san_pham = input(
            "Nhập mã sản phẩm cần nhập thêm: "
        ).strip().upper()

        tim_thay = False

        for san_pham in danh_sach_san_pham:
            if san_pham["product_id"] == ma_san_pham:
                tim_thay = True

                so_luong_nhap = input(
                    "Nhập số lượng nhập thêm: "
                )

                if not so_luong_nhap.isdigit() or int(so_luong_nhap) <= 0:
                    print("Số lượng nhập kho không hợp lệ")
                    break

                san_pham["quantity"] += int(so_luong_nhap)

                print("Nhập kho thành công")
                break

        if not tim_thay:
            print("Không tìm thấy sản phẩm cần nhập kho")

    elif lua_chon == "4":
        tong_doanh_thu = 0
        tong_da_ban = 0

        print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")

        for vi_tri, san_pham in enumerate(danh_sach_san_pham, start=1):
            doanh_thu = san_pham["price"] * san_pham["sold"]

            tong_doanh_thu += doanh_thu
            tong_da_ban += san_pham["sold"]

            print(
                f"{vi_tri}. {san_pham['product_name']} | "
                f"Đã bán: {san_pham['sold']} | "
                f"Doanh thu: {doanh_thu}"
            )

        if tong_da_ban == 0:
            print("Chưa có doanh thu phát sinh.")
        else:
            san_pham_ban_chay = max(
                danh_sach_san_pham,
                key=lambda san_pham: san_pham["sold"]
            )

            print("\nTổng doanh thu:", tong_doanh_thu)
            print(
                "Sản phẩm bán chạy nhất:",
                san_pham_ban_chay["product_name"]
            )

    elif lua_chon == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")