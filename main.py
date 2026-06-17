# (1) Phân tích lỗi (Code Review)
# Nếu để thuộc tính points tự do (public), hậu quả đối với cơ sở dữ liệu và các phép toán cộng trừ điểm sau này là gì?

# Dữ liệu dễ bị gán sai lệch từ bên ngoài (nhập số âm, nhập chuỗi thay vì số). Điều này phá vỡ tính toàn vẹn dữ liệu (Data Integrity), khiến hệ thống tính toán sai lệch hoặc gây lỗi crash chương trình khi thực hiện các phép toán cộng/trừ điểm.

# Để tạo ra một "bộ lọc" kiểm tra dữ liệu trước khi cho phép gán giá trị mới vào __points, ta cần sử dụng Decorator nào?

# Cần sử dụng Decorator @property_name.setter (cụ thể trong bài này là @points.setter).

# Tại sao việc truyền tham số self vào hàm is_eligible_for_voucher lại bị coi là dư thừa và thiết kế tồi?

# Vì logic của hàm này chỉ kiểm tra số tiền bill_amount có lớn hơn hoặc bằng 200,000 hay không, hoàn toàn không sử dụng bất kỳ thuộc tính hay dữ liệu cá nhân nào của thẻ thành viên (như tên hay điểm). Việc ép dùng self buộc thu ngân phải tạo ra một đối tượng (instance) thẻ thành viên mới có thể dùng được hàm, điều này rất vô lý trong nghiệp vụ.

# Để hàm hoạt động như một hàm tiện ích độc lập gọi trực tiếp bằng MemberCard.is_eligible_for_voucher(250000), ta cần dùng Decorator nào? Sự khác biệt giữa Decorator này và @classmethod là gì?

# Ta cần dùng Decorator @staticmethod.

# Sự khác biệt: @staticmethod không nhận tham số ngầm định nào (self hoặc cls) và hoạt động như một hàm bình thường được gom nhóm vào class. Trong khi đó, @classmethod bắt buộc nhận tham số ngầm định cls đại diện cho chính class đó, thường dùng khi cần đọc/ghi biến của class (class variables).

class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        self.points = points

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        self.points += amount

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


card1 = MemberCard("Le Van C", 100)

card1.points = -50

result = MemberCard.is_eligible_for_voucher(250000)

print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}")
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")