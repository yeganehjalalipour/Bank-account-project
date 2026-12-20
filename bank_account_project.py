"""
پروژه پایانی کارگاه کامپیوتر
موضوع: توسعه سیستم مدیریت حساب‌های بانکی در فازهای متوالی

برای اجرا:
    python bank_account_project.py
"""


class BankAccount:
    """مدیریت یک حساب بانکی، موجودی و تاریخچه تراکنش‌ها."""

    def __init__(self, owner, balance, is_active=True):
        # نام صاحب حساب طبق صورت پروژه به‌صورت عمومی ذخیره می‌شود.
        self.owner = owner

        # تاریخچه از بیرون مستقیماً قابل دستکاری نیست.
        self._history = []

        # وضعیت حساب در حالت عادی فعال است.
        self.is_active = is_active

        # هنگام ساخت شیء، موجودی اولیه اعتبارسنجی می‌شود.
        # مقدار اولیه حتی برای حسابی که از ابتدا غیرفعال ساخته شده،
        # قابل تنظیم است؛ محدودیت حساب غیرفعال مربوط به تغییرات بعدی است.
        self._check_balance_value(balance)
        self._balance = balance

    @staticmethod
    def _check_balance_value(value):
        """بررسی می‌کند مقدار موجودی عددی و غیرمنفی باشد."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("موجودی باید یک عدد باشد")

        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")

    @staticmethod
    def _check_positive_amount(amount, operation_name):
        """اعتبارسنجی مبلغ واریز یا برداشت."""
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise ValueError("مبلغ باید یک عدد باشد")

        if amount <= 0:
            if operation_name == "deposit":
                raise ValueError("مبلغ واریزی باید مثبت باشد")
            raise ValueError("مبلغ برداشت باید مثبت باشد")

    # -------------------- مدیریت موجودی با property --------------------

    @property
    def balance(self):
        """Getter: برگرداندن موجودی حساب."""
        return self._balance

    @balance.setter
    def balance(self, value):
        """Setter: جلوگیری از موجودی منفی و تغییر حساب غیرفعال."""
        if not self.is_active:
            raise ValueError("حساب مسدود است")

        self._check_balance_value(value)
        self._balance = value

    # -------------------- تاریخچه تراکنش‌ها --------------------

    @property
    def history(self):
        """برگرداندن یک کپی از تاریخچه برای حفظ امنیت اطلاعات."""
        return self._history.copy()

    # -------------------- عملیات بانکی --------------------

    def deposit(self, amount):
        """واریز وجه؛ فقط در صورت موفقیت، تراکنش ثبت می‌شود."""
        if not self.is_active:
            raise ValueError("حساب مسدود است")

        self._check_positive_amount(amount, "deposit")

        # استفاده از property setter برای اعمال اعتبارسنجی موجودی
        self.balance = self.balance + amount

        # ثبت تراکنش بعد از انجام موفق عملیات
        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount):
        """برداشت وجه با کنترل مبلغ و کافی بودن موجودی."""
        if not self.is_active:
            raise ValueError("حساب مسدود است")

        self._check_positive_amount(amount, "withdraw")

        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")

        self.balance = self.balance - amount
        self._history.append(f"Withdraw: {amount}")

    def close_account(self):
        """غیرفعال کردن حساب بانکی."""
        self.is_active = False

    # -------------------- متدهای جادویی مربوط به تاریخچه --------------------

    def __len__(self):
        """تعداد تراکنش‌های موفق ثبت‌شده را برمی‌گرداند."""
        return len(self._history)

    def __getitem__(self, index):
        """امکان دسترسی به تراکنش‌ها با اندیس، مانند لیست."""
        return self._history[index]

    # -------------------- نمایش اطلاعات حساب --------------------

    def __str__(self):
        """نمایش خوانای اطلاعات حساب برای کاربر."""
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"

    def __repr__(self):
        """نمایش فنی شیء به شکلی نزدیک به دستور ساخت آن."""
        if self.is_active:
            return f"BankAccount({self.owner!r}, {self.balance!r})"

        return (
            f"BankAccount({self.owner!r}, {self.balance!r}, "
            f"is_active=False)"
        )

    # -------------------- مقایسه حساب‌ها --------------------

    def __eq__(self, other):
        """برابری دو حساب فقط بر اساس موجودی بررسی می‌شود."""
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance == other.balance

    def __lt__(self, other):
        """کمتر بودن موجودی این حساب نسبت به حساب دیگر."""
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance < other.balance

    # -------------------- عملگرهای ریاضی --------------------

    def __add__(self, other):
        """ساخت حساب جدید با نام ترکیبی و مجموع موجودی دو حساب."""
        if not isinstance(other, BankAccount):
            return NotImplemented

        combined_owner = f"{self.owner} & {other.owner}"
        combined_balance = self.balance + other.balance

        # شیء جدید ساخته می‌شود و حساب‌های اولیه تغییر نمی‌کنند.
        return BankAccount(combined_owner, combined_balance)

    def __iadd__(self, amount):
        """افزایش موجودی با همان منطق واریز معمولی."""
        self.deposit(amount)
        return self

    # -------------------- تبدیل نوع و وضعیت منطقی --------------------

    def __float__(self):
        """تبدیل موجودی حساب به عدد اعشاری."""
        return float(self.balance)

    def __bool__(self):
        """حساب فقط وقتی فعال و دارای موجودی باشد True است."""
        return self.is_active and self.balance != 0


def main():
    """اجرای سناریوهای تست خواسته‌شده در صورت پروژه."""

    print("=" * 60)
    print("پروژه مدیریت حساب‌های بانکی")
    print("=" * 60)

    # 1) ساخت حساب و نمایش اطلاعات
    print("\n1) ساخت حساب و نمایش اطلاعات")
    account = BankAccount("Ali", 5000)
    print(account)
    print("نمایش فنی:", repr(account))

    # 2) واریز، برداشت و بررسی تاریخچه
    print("\n2) عملیات بانکی و تاریخچه تراکنش‌ها")
    account.deposit(2000)
    account.withdraw(1000)
    print("موجودی فعلی:", account.balance)
    print("تاریخچه:", account.history)
    print("تعداد تراکنش‌ها:", len(account))
    print("تراکنش اول:", account[0])
    print("تراکنش دوم:", account[1])

    # بررسی اینکه تغییر کپی تاریخچه، لیست اصلی را تغییر نمی‌دهد.
    copied_history = account.history
    copied_history.append("تراکنش آزمایشی")
    print("تاریخچه اصلی پس از تغییر کپی:", account.history)

    # 3) تلاش برای ثبت موجودی منفی
    print("\n3) تست موجودی منفی")
    try:
        account.balance = -500
    except ValueError as error:
        print("خطای مورد انتظار:", error)

    # تست واریز نامعتبر و برداشت بیش از موجودی
    print("\n4) تست تراکنش‌های ناموفق")
    history_count_before = len(account)

    try:
        account.deposit(0)
    except ValueError as error:
        print("خطای واریز:", error)

    try:
        account.withdraw(100000)
    except ValueError as error:
        print("خطای برداشت:", error)

    print("آیا تراکنش ناموفق ثبت شده است؟",
          len(account) != history_count_before)

    # 5) ساخت حساب دوم و مقایسه
    print("\n5) ساخت حساب دوم و مقایسه حساب‌ها")
    acc2 = BankAccount("Reza", 3000)
    print("حساب دوم:", acc2)
    print("برابری موجودی دو حساب:", account == acc2)
    print("موجودی حساب اول بیشتر است:", account > acc2)
    print("موجودی حساب اول کمتر است:", account < acc2)

    # 6) جمع دو حساب
    print("\n6) جمع دو حساب با عملگر +")
    acc3 = account + acc2
    print("حساب حاصل از جمع:", acc3)
    print("حساب اول بعد از جمع:", account)
    print("حساب دوم بعد از جمع:", acc2)

    # 7) افزایش موجودی با عملگر +=
    print("\n7) افزایش موجودی با عملگر +=")
    account += 1000
    print("موجودی پس از افزایش:", account.balance)
    print("تاریخچه پس از افزایش:", account.history)

    # 8) غیرفعال کردن حساب و آزمایش محدودیت‌ها
    print("\n8) غیرفعال کردن حساب")
    account.close_account()
    print("وضعیت فعال بودن حساب:", account.is_active)

    try:
        account.deposit(500)
    except ValueError as error:
        print("خطای واریز به حساب غیرفعال:", error)

    try:
        account.balance = 7000
    except ValueError as error:
        print("خطای تغییر مستقیم موجودی:", error)

    # 9) تبدیل نوع و بررسی وضعیت منطقی
    print("\n9) تبدیل نوع و بررسی وضعیت منطقی")
    print("موجودی به صورت float:", float(account))

    if account:
        print("حساب فعال است و موجودی دارد.")
    else:
        print("حساب غیرفعال است یا موجودی ندارد.")

    print("\nتعداد نهایی تراکنش‌های موفق:", len(account))
    print("تاریخچه نهایی:", account.history)

    print("\n" + "=" * 60)
    print("پایان اجرای تست‌ها")
    print("=" * 60)


if __name__ == "__main__":
    main()
