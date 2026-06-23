class Booking:
    def __init__(self, id, customer_name, room_number, room_price, nights, service_fee, discount):
        self.id = id
        self.customer_name = customer_name
        self.room_number = room_number
        self.room_price = room_price
        self.nights = nights
        self.service_fee = service_fee
        self.discount = discount

        self.total_rent = 0
        self.rent_type = ""
        self.update_booking()

    def calculate_total_rent(self):
        total = self.room_price * self.nights + self.service_fee - self.discount
        self.total_rent = max(0, total)

    def classify_rent(self):
        if self.total_rent < 1000000:
            self.rent_type = 'Tiết kiệm'
        elif self.total_rent < 3000000:
            self.rent_type = 'Tiêu chuẩn'
        elif self.total_rent < 7000000:
            self.rent_type = 'Cao cấp'
        else:
            self.rent_type = 'VIP'

    def update_booking(self):
        self.calculate_total_rent()
        self.classify_rent()


class BookingManager:
    def __init__(self):
        self.bookings = []

    def _find_by_id(self, booking_id):
        for b in self.bookings:
            if b.id == booking_id:
                return b
        return None

    def add_booking(self, booking):
        self.bookings.append(booking)

    def show_all(self):
        if not self.bookings:
            print("Danh sách đặt phòng đang rỗng!")
            return

        header = (
            "{:<15} | {:<25} | {:<10} | {:<15} | {:<10} | {:<18} | {:<10} | {:<15} | {:<15}".format(
                "Mã đặt phòng", "Họ tên khách hàng", "Số phòng", "Giá phòng/đêm", "Số đêm",
                "Phụ phí dịch vụ", "Giảm giá", "Tổng tiền thuê", "Phân loại"
            )
        )
        print(header)
        print('-' * len(header))

        for b in self.bookings:
            row = "{:<15} | {:<25} | {:<10} | {:<15} | {:<10} | {:<18} | {:<10} | {:<15} | {:<15}".format(
                b.id,
                b.customer_name,
                b.room_number,
                b.room_price,
                b.nights,
                b.service_fee,
                b.discount,
                b.total_rent,
                b.rent_type
            )
            print(row)

    def update_booking(self, booking_id, room_price, nights, service_fee, discount):
        booking = self._find_by_id(booking_id)
        if booking is None:
            print("Không tìm thấy đặt phòng cần cập nhật!")
            return False

        booking.room_price = room_price
        booking.nights = nights
        booking.service_fee = service_fee
        booking.discount = discount
        booking.update_booking()

        print("Cập nhật đặt phòng thành công!")
        return True

    def delete_booking(self, booking_id):
        booking = self._find_by_id(booking_id)
        if booking is None:
            print("Không tìm thấy đặt phòng cần xóa!")
            return False

        confirm = input("Bạn có chắc muốn xóa đặt phòng này không? (Y/N): ").strip().lower()
        if confirm == 'y':
            self.bookings.remove(booking)
            print("Xóa đặt phòng thành công!")
            return True
        elif confirm == 'n':
            print("Đã hủy thao tác xóa!")
            return False
        else:
            print("Lựa chọn không hợp lệ")
            return False

    def search_booking(self, keyword):
        keyword = keyword.strip().lower()
        results = []

        room_number_search = None
        try:
            room_number_search = int(keyword)
        except ValueError:
            pass

        for b in self.bookings:
            name_match = keyword in b.customer_name.lower()
            room_match = (room_number_search is not None and b.room_number == room_number_search)
            if name_match or room_match:
                results.append(b)

        if not results:
            print("Không tìm thấy đặt phòng phù hợp!")
            return []

        print("Kết quả tìm kiếm:")
        for b in results:
            print(f"{b.customer_name} - Phòng {b.room_number} | Mã: {b.id} | Tổng: {b.total_rent} | {b.rent_type}")
        return results


def input_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value == "":
            print("Không được để trống!")
            continue
        return value


def input_int(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Nhập sai kiểu dữ liệu, vui lòng nhập số nguyên!")


def input_int_in_range(prompt, min_v, max_v):
    while True:
        value = input_int(prompt)
        if value < min_v or value > max_v:
            print(f"Giá trị phải nằm trong khoảng từ {min_v} đến {max_v}!")
            continue
        return value


def input_non_negative_number(prompt):
    while True:
        try:
            value = int(input(prompt).strip())
            if value < 0:
                print("Giá trị không được âm!")
                continue
            return value
        except ValueError:
            print("Nhập sai kiểu dữ liệu, vui lòng nhập số nguyên!")


def show_menu():
    print('\n================ MENU ================')
    print('1. Hiển thị danh sách đặt phòng')
    print('2. Thêm đặt phòng mới')
    print('3. Cập nhật đặt phòng')
    print('4. Xóa đặt phòng')
    print('5. Tìm kiếm đặt phòng')
    print('6. Thoát')
    print('=====================================')


def main():
    manager = BookingManager()

    while True:
        show_menu()
        choice = input('Nhập lựa chọn của bạn: ').strip()

        if choice == '1':
            manager.show_all()

        elif choice == '2':
            booking_id = input_non_empty('Mã đặt phòng: ')

            if manager._find_by_id(booking_id) is not None:
                print("Mã đặt phòng không được trùng!")
                continue

            customer_name = input_non_empty('Họ tên khách hàng: ')
            room_number = input_int('Số phòng: ')
            if room_number == 0:
                print("Số phòng không được rỗng!")
                continue

            room_price = input_non_negative_number('Giá phòng một đêm: ')
            nights = input_int_in_range('Số đêm thuê (1-365): ', 1, 365)
            service_fee = input_non_negative_number('Phụ phí dịch vụ: ')
            discount = input_non_negative_number('Giảm giá: ')

            booking = Booking(
                id=booking_id,
                customer_name=customer_name,
                room_number=room_number,
                room_price=room_price,
                nights=nights,
                service_fee=service_fee,
                discount=discount
            )
            manager.add_booking(booking)
            print("Thêm đặt phòng thành công!")

        elif choice == '3':
            booking_id = input_non_empty('Nhập mã đặt phòng cần cập nhật: ')

            if manager._find_by_id(booking_id) is None:
                print("Không tìm thấy đặt phòng cần cập nhật!")
                continue

            room_price = input_non_negative_number('Giá phòng một đêm: ')
            nights = input_int_in_range('Số đêm thuê (1-365): ', 1, 365)
            service_fee = input_non_negative_number('Phụ phí dịch vụ: ')
            discount = input_non_negative_number('Giảm giá: ')

            manager.update_booking(booking_id, room_price, nights, service_fee, discount)

        elif choice == '4':
            booking_id = input_non_empty('Nhập mã đặt phòng cần xóa: ')
            manager.delete_booking(booking_id)

        elif choice == '5':
            keyword = input('Nhập từ khóa tìm kiếm (tên khách hàng hoặc số phòng): ')
            manager.search_booking(keyword)

        elif choice == '6':
            print('Thoát chương trình!')
            break

        else:
            print('Lựa chọn không hợp lệ!')

main()

