import re


class MenuItem:
    # Class Attribute
    service_charge = 0.0

    def __init__(self, item_id, item_name, base_price):
        self.item_id = item_id
        self.item_name = item_name
        self.__base_price = base_price
        self.__is_available = True

    # Getter base price
    @property
    def base_price(self):
        return self.__base_price

    # Setter base price
    @base_price.setter
    def base_price(self, new_price):
        if new_price > 0:
            self.__base_price = new_price
            print("Cập nhật giá gốc thành công!")
        else:
            print("Giá đồ uống phải lớn hơn 0!")
            print("Giá cũ được giữ nguyên.")

    # Getter trạng thái
    @property
    def is_available(self):
        return self.__is_available

    # Instance Method
    def toggle_availability(self):
        self.__is_available = not self.__is_available

    # Instance Method
    def calculate_selling_price(self):
        return int(self.__base_price * (1 + MenuItem.service_charge))

    # Class Method
    @classmethod
    def update_service_charge(cls, new_rate):
        if new_rate >= 0:
            cls.service_charge = new_rate

    # Static Method
    @staticmethod
    def is_valid_item_id(item_code):
        return bool(re.match(r"^[A-Z]{2}[0-9]{2}$", item_code))


# Dữ liệu mẫu
menu_db = [
    MenuItem("CF01", "Cà Phê Đen", 30000),
    MenuItem("CF02", "Bạc Xỉu", 45000),
    MenuItem("TE01", "Trà Đào Cam Sả", 50000)
]


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====")
    print("1. Xem thực đơn & Giá niêm yết")
    print("2. Thêm món mới vào menu")
    print("3. Cập nhật trạng thái (Hết hàng/Còn hàng)")
    print("4. Điều chỉnh giá gốc của món")
    print("5. Cập nhật phụ phí dịch vụ toàn hệ thống")
    print("6. Thoát chương trình")
    print("======================================================")

    choice = input("Chọn chức năng (1-6): ")

    # Chức năng 1
    if choice == "1":
        print("\n--- THỰC ĐƠN RIKKEI COFFEE ---")

        for i, item in enumerate(menu_db, start=1):
            status = "Đang bán" if item.is_available else "Hết hàng"

            print(
                f"{i}. Mã: {item.item_id} | "
                f"Tên: {item.item_name:<15} | "
                f"Trạng thái: {status} | "
                f"Giá niêm yết: {item.calculate_selling_price():,} VNĐ"
            )

    # Chức năng 2
    elif choice == "2":
        print("\n--- THÊM MÓN MỚI VÀO MENU ---")

        item_id = input("Nhập mã món: ")

        if not MenuItem.is_valid_item_id(item_id):
            print("Mã món không hợp lệ!")
            print("Mã món phải gồm 2 chữ cái in hoa và 2 chữ số. Ví dụ: CF01.")
            continue

        duplicate = False
        for item in menu_db:
            if item.item_id == item_id:
                duplicate = True
                break

        if duplicate:
            print("Mã món đã tồn tại trong hệ thống!")
            continue

        item_name = input("Nhập tên món: ")
        price = int(input("Nhập giá gốc: "))

        if price <= 0:
            print("Giá đồ uống phải lớn hơn 0!")
            continue

        menu_db.append(MenuItem(item_id, item_name, price))
        print("Thêm món mới thành công!")

    # Chức năng 3
    elif choice == "3":
        print("\n--- CẬP NHẬT TRẠNG THÁI MÓN ---")

        code = input("Nhập mã món cần cập nhật: ")

        found = False

        for item in menu_db:
            if item.item_id == code:
                item.toggle_availability()

                status = "ĐANG BÁN" if item.is_available else "HẾT HÀNG"

                print(f">> Đã cập nhật {item.item_name} thành {status}!")

                found = True
                break

        if not found:
            print("Không tìm thấy món có mã này!")

    # Chức năng 4
    elif choice == "4":
        print("\n--- ĐIỀU CHỈNH GIÁ GỐC CỦA MÓN ---")

        code = input("Nhập mã món cần đổi giá: ")

        found = False

        for item in menu_db:
            if item.item_id == code:
                new_price = int(input("Nhập giá tiền mới: "))

                item.base_price = new_price

                found = True
                break

        if not found:
            print("Không tìm thấy món!")

    # Chức năng 5
    elif choice == "5":
        print("\n--- CẬP NHẬT PHỤ PHÍ DỊCH VỤ TOÀN HỆ THỐNG ---")

        print(f"Phụ phí hiện tại: {MenuItem.service_charge * 100:.0f}%")

        new_rate = float(input("Nhập phụ phí mới (VD 0.1 = 10%): "))

        MenuItem.update_service_charge(new_rate)

        print("Cập nhật phụ phí dịch vụ thành công!")

    # Chức năng 6
    elif choice == "6":
        print("Cảm ơn bạn đã sử dụng hệ thống Rikkei Coffee!")
        break

    else:
        print("Lựa chọn không hợp lệ!")