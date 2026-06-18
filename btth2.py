class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        self.email = email
        self.__plan = "Basic"
        self.__password = None
        self.profiles = []

    @property
    def password(self):
        return "********"

    @password.setter
    def password(self, new_password):
        if len(new_password) < 6:
            raise ValueError("Password is too short")
        self.__password = new_password

    @property
    def plan(self):
        return self.__plan

    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit):
        cls.max_profiles = new_limit

    def add_profile(self, profile_name):
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("-> Lỗi: Đã đạt giới hạn số lượng Profile trên tài khoản này.")
        else:
            self.profiles.append(profile_name)
            print(f"-> Thêm Profile '{profile_name}' thành công!")

    def upgrade_plan(self, new_plan):
        valid_plans = ["Basic", "Standard", "Premium"]
        if new_plan in valid_plans:
            self.__plan = new_plan
            print(f"-> Nâng cấp gói cước thành '{new_plan}' thành công!")
        else:
            print("-> Lỗi: Gói cước không hợp lệ.")

    def display_info(self):
        print("\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Nền tảng: {self.platform_name}")
        print(f"Email: {self.email}")
        print(f"Mật khẩu: {self.password}")
        print(f"Gói cước: {self.plan}")
        print(f"Danh sách Profile ({len(self.profiles)}/{NetflixAccount.max_profiles}): {self.profiles}")
        print("---------------------------\n")


def main():
    current_account = None

    while True:
        print("""
===== NETFLIX ACCOUNT MANAGER =====
1. Đăng ký tài khoản mới
2. Xem thông tin tài khoản
3. Thêm người xem
4. Nâng cấp gói cước
5. Cập nhật chính sách Netflix (Admin Only)
6. Thoát chương trình
===================================""")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case '1':
                print("\n-- Đăng ký tài khoản mới --")
                email = input("Nhập Email: ")
                if not NetflixAccount.validate_email(email):
                    print("-> Lỗi: Email không hợp lệ, vui lòng chứa ký tự '@' và '.'.")
                    continue
                    
                password = input("Nhập Mật khẩu: ")
                if len(password) < 6:
                    print("-> Lỗi đăng ký: Mật khẩu quá ngắn (ít nhất 6 ký tự).")
                    continue
                
                new_account = NetflixAccount(email)
                new_account.password = password
                current_account = new_account
                print("-> Đăng ký tài khoản thành công!")

            case '2':
                if current_account is None:
                    print("-> Cảnh báo: Vui lòng đăng ký tài khoản trước (Chức năng 1).")
                else:
                    current_account.display_info()

            case '3':
                if current_account is None:
                    print("-> Cảnh báo: Vui lòng đăng ký tài khoản trước (Chức năng 1).")
                    continue
                    
                profile_name = input("Nhập tên Profile mới (VD: Bo Me, Con Gai): ")
                current_account.add_profile(profile_name)

            case '4':
                if current_account is None:
                    print("-> Cảnh báo: Vui lòng đăng ký tài khoản trước (Chức năng 1).")
                    continue
                    
                print("\nCác gói cước hiện có: Basic, Standard, Premium")
                new_plan = input("Nhập tên gói cước muốn nâng cấp: ")
                current_account.upgrade_plan(new_plan)

            case '5':
                print("\n-- Cập nhật chính sách (Admin) --")
                limit_input = input("Nhập số lượng Profile tối đa mới cho hệ thống: ")
                
                if limit_input.isdigit():
                    new_limit = int(limit_input)
                    NetflixAccount.update_max_profiles(new_limit)
                    print(f"-> Đã cập nhật giới hạn Profile toàn hệ thống thành [{new_limit}].")
                else:
                    print("-> Lỗi: Vui lòng nhập một số nguyên hợp lệ.")

            case '6':
                print("Đang thoát chương trình. Tạm biệt!")
                break

            case _:
                print("-> Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 6.")
    main()