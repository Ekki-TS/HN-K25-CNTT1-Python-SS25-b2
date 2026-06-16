class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email: str):
        self.email = email
        self.__password = None
        self.__plan = "Basic"
        self.profiles = []

    @property
    def password(self):
        """Trả về mật khẩu đã che để bảo vệ giá trị thực."""
        return "********"

    @password.setter
    def password(self, new_password: str):
        """Thiết lập mật khẩu chỉ khi đáp ứng quy tắc bảo mật."""
        if not isinstance(new_password, str) or len(new_password) < 6:
            raise ValueError("Password is too short")
        self.__password = new_password

    @property
    def plan(self):
        """Cung cấp quyền truy cập chỉ đọc vào gói cước hiện tại."""
        return self.__plan

    @staticmethod
    def validate_email(email: str):
        """Kiểm tra định dạng email chứa '@' và '.' ."""
        if not isinstance(email, str):
            return False
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit: int):
        """Cập nhật giới hạn số lượng Profile cho tất cả tài khoản NetflixAccount."""
        if isinstance(new_limit, int) and new_limit > 0:
            cls.max_profiles = new_limit
            return True
        return False

    def add_profile(self, profile_name: str):
        """Thêm một profile nếu tài khoản chưa vượt quá giới hạn toàn cầu."""
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return False
        normalized_name = " ".join(str(profile_name).split())
        if not normalized_name:
            print("Tên Profile không được để trống")
            return False
        self.profiles.append(normalized_name)
        return True

    def upgrade_plan(self, new_plan: str):
        """Đổi gói cước chỉ khi giá trị mới hợp lệ."""
        valid_plans = {"Basic", "Standard", "Premium"}
        if new_plan not in valid_plans:
            print("Gói cước không hợp lệ")
            return False
        self.__plan = new_plan
        return True

    def display_info(self):
        """In thông tin tài khoản sử dụng giá trị được đóng gói."""
        print("\n--- THÔNG TIN TÀI KHOẢN NETFLIX ---")
        print(f"Email: {self.email}")
        print(f"Password: {self.password}")
        print(f"Plan: {self.plan}")
        print(f"Profiles: {', '.join(self.profiles) if self.profiles else 'No profiles'}")


def read_int(prompt: str):
    try:
        return int(input(prompt).strip())
    except ValueError:
        return None


def require_account(current_account):
    if current_account is None:
        print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
        return False
    return True


def register_account():
    print("\n--- ĐĂNG KÝ TÀI KHOẢN MỚI ---")
    while True:
        email = input("Nhập Email: ").strip()
        if not NetflixAccount.validate_email(email):
            print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
            continue
        break

    account = NetflixAccount(email)
    while True:
        password = input("Nhập Mật khẩu (>= 6 ký tự): ")
        try:
            account.password = password
            break
        except ValueError as error:
            print(error)
    return account


def add_profile_menu(account):
    print("\n--- THÊM NGƯỜI XEM ---")
    profile_name = input("Nhập tên Profile mới: ").strip()
    if account.add_profile(profile_name):
        print(f"Đã thêm Profile: {profile_name}")


def upgrade_plan_menu(account):
    print("\n--- NÂNG CẤP GÓI CƯỚC ---")
    print("1. Basic")
    print("2. Standard")
    print("3. Premium")
    choice = input("Chọn gói (1-3): ").strip()
    options = {"1": "Basic", "2": "Standard", "3": "Premium"}
    new_plan = options.get(choice)
    if not new_plan:
        print("Chọn gói không hợp lệ")
        return
    if account.upgrade_plan(new_plan):
        print(f"Đã nâng cấp gói cước thành {new_plan}")


def update_policy_menu():
    print("\n--- CẬP NHẬT CHÍNH SÁCH NETFLIX ---")
    limit = read_int("Nhập số lượng Profile tối đa mới: ")
    if limit is None or limit <= 0:
        print("Giới hạn không hợp lệ")
        return
    NetflixAccount.update_max_profiles(limit)
    print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành {NetflixAccount.max_profiles}")


def main():
    current_account = None
    while True:
        print("""
===== NETFLIX ACCOUNT MANAGER =====
1. Đăng ký tài khoản mới
2. Xem thông tin tài khoản
3. Thêm người xem
4. Nâng cấp gói cước
5. Cập nhật chính sách Netflix
6. Thoát chương trình
===================================
""")
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            current_account = register_account()
            print("Đăng ký thành công!")

        elif choice == "2":
            if require_account(current_account):
                current_account.display_info()

        elif choice == "3":
            if require_account(current_account):
                add_profile_menu(current_account)

        elif choice == "4":
            if require_account(current_account):
                upgrade_plan_menu(current_account)

        elif choice == "5":
            update_policy_menu()

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng Netflix Account Manager!")
            break

        else:
            print("Vui lòng chọn từ 1-6")


if __name__ == "__main__":
    main()