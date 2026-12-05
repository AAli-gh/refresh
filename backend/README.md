# بک‌اند refresh

زیرساخت اولیه فروشگاه و مرکز تعمیرات با Django و Django REST Framework.

## راه‌اندازی محلی
1. Python 3.11 یا جدیدتر نصب کنید.
2. وارد پوشه `backend` شوید و محیط مجازی بسازید:
   ```bash
   python -m venv .venv
   # Windows: .venv\\Scripts\\activate
   # Linux/macOS: source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. فایل `.env.example` را به `.env` کپی و مقادیر را تنظیم کنید.
4. بدون `DATABASE_URL` برای توسعه از SQLite استفاده می‌شود. برای PostgreSQL مقدار `DATABASE_URL` را تنظیم کنید:
   `postgresql://refresh_user:password@localhost:5432/refresh_db`
5. اجرا:
   ```bash
   python manage.py makemigrations accounts catalog repairs
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```

## احراز هویت و نقش‌ها
- `POST /api/v1/auth/register/` ثبت‌نام با شماره موبایل و رمز عبور
- `POST /api/v1/auth/token/` دریافت access و refresh token با شماره موبایل و رمز عبور
- `POST /api/v1/auth/token/refresh/` تمدید access token
- `GET /api/v1/auth/me/` مشاهده پروفایل کاربر واردشده (نیازمند Bearer token)

نقش‌ها: مشتری، پشتیبانی، تعمیرکار، انباردار، مالی و مدیر. نقش پیش‌فرض ثبت‌نام مشتری است و تغییر نقش از پنل ادمین انجام می‌شود. ورود پیامکی/OTP هنوز به سرویس‌دهنده پیامک متصل نشده است.

## API نسخه ۱
- `GET /api/v1/categories/`
- `GET /api/v1/brands/`
- `GET /api/v1/products/`
- `GET /api/v1/products/{slug}/`
- `POST /api/v1/repairs/requests/`
- `GET /api/v1/repairs/track/{tracking_code}/`

فیلتر محصولات: `?category__slug=mobile&brand__slug=apple&ordering=price`
جست‌وجو: `?search=iphone`

قیمت در API به ریال ذخیره می‌شود؛ فیلد `price_toman` نیز برای نمایش راحت‌تر در رابط فارسی ارائه می‌شود.

## محدودیت‌های نسخه فعلی
ثبت درخواست و رهگیری اولیه تعمیر فعال است؛ تأیید هزینه و تغییر وضعیت تعمیر هنوز API عمومی ندارند. برای استقرار عمومی، HTTPS، کلید محرمانه امن، تنظیم دامنه‌ها، محدودیت نرخ و کنترل دسترسی ادمین الزامی است.
