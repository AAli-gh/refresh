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
   python manage.py makemigrations accounts catalog repairs wishlist cart orders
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
- `GET /api/v1/banners/` بنرهای فعال؛ فیلتر موقعیت با `?position=home`
- `GET /api/v1/compare/` مشاهده کالاهای انتخاب‌شده برای مقایسه در نشست مرورگر
- `POST /api/v1/compare/` با بدنه `{\"slug\": \"product-slug\"}` افزودن/حذف کالا از مقایسه (حداکثر ۴ کالا)
- `DELETE /api/v1/compare/` پاک کردن فهرست مقایسه
- `GET /api/v1/wishlist/` فهرست علاقه‌مندی‌های کاربر واردشده
- `POST /api/v1/wishlist/toggle/` با بدنه `{\"slug\": \"product-slug\"}` افزودن/حذف علاقه‌مندی
- `DELETE /api/v1/wishlist/{id}/` حذف یک مورد علاقه‌مندی

### توسعه کاتالوگ
- تنوع محصول با SKU، قیمت، قیمت قبلی، موجودی، تصویر و وضعیت فعال مستقل (مثلاً رنگ یا ظرفیت)
- گالری تصاویر محصولات
- بنرهای قابل مدیریت برای صفحه اصلی و جایگاه‌های دیگر
- پنل ادمین شامل inline برای تنوع‌ها و تصاویر محصول
- `POST /api/v1/repairs/requests/`
- `GET /api/v1/repairs/track/{tracking_code}/`

فیلتر محصولات: `?category__slug=mobile&brand__slug=apple&ordering=price`
جست‌وجو: `?search=iphone`

قیمت در API به ریال ذخیره می‌شود؛ فیلد `price_toman` نیز برای نمایش راحت‌تر در رابط فارسی ارائه می‌شود.

### سبد خرید و سفارش
- `GET /api/v1/cart/` مشاهده سبد خرید کاربر واردشده
- `POST /api/v1/cart/` افزودن کالا با بدنه `{"product_slug":"phone-slug","quantity":1,"variant_id":null}`
- `PATCH /api/v1/cart/items/{id}/` تغییر تعداد با بدنه `{"quantity":2}`
- `DELETE /api/v1/cart/items/{id}/` حذف قلم از سبد
- `GET|POST /api/v1/orders/addresses/` فهرست و ایجاد آدرس متعلق به مشتری
- `GET|PUT|PATCH|DELETE /api/v1/orders/addresses/{id}/` مدیریت آدرس خود مشتری
- `POST /api/v1/orders/checkout/` ثبت سفارش با `address_id` و گزینه‌های `coupon_code`، `customer_note` و `idempotency_key`
- `GET /api/v1/orders/` تاریخچه سفارش‌های مشتری
- `GET /api/v1/orders/{order-number}/` جزئیات سفارش متعلق به مشتری

قیمت و موجودی فقط از دیتابیس خوانده می‌شوند؛ قیمت ارسالی از مرورگر پذیرفته نمی‌شود. ثبت سفارش داخل تراکنش انجام می‌شود و موجودی محصول یا تنوع آن قفل و کنترل می‌شود. قیمت و مشخصات قلم سفارش به‌صورت snapshot ذخیره می‌شود. سفارش فعلاً با وضعیت «در انتظار پرداخت» ثبت می‌شود و هزینه ارسال در این نسخه صفر است.

### کوپن تخفیف
کوپن‌ها از پنل ادمین مدیریت می‌شوند و می‌توانند درصدی یا مبلغ ثابت، تاریخ شروع/پایان، حداقل مبلغ سفارش، سقف تخفیف، سقف کل استفاده و سقف استفاده هر مشتری داشته باشند. مبلغ تخفیف سمت سرور محاسبه می‌شود.

لغو سفارش پرداخت‌نشده از طریق action پنل ادمین انجام می‌شود و موجودی رزروشده و سهمیه کوپن بازگردانده می‌شود. لغو سفارش پرداخت‌شده/ارسال‌شده و بازپرداخت وجه نیازمند گردش‌کار مالی جداگانه است.

## محدودیت‌های نسخه فعلی
ثبت درخواست و رهگیری اولیه تعمیر فعال است؛ تأیید هزینه و تغییر وضعیت تعمیر هنوز API عمومی ندارند. برای استقرار عمومی، HTTPS، کلید محرمانه امن، تنظیم دامنه‌ها، محدودیت نرخ و کنترل دسترسی ادمین الزامی است.


## اتصال فرانت‌اند استاتیک
- فایل `assets/js/api.js` آدرس API را از `window.REFRESH_API_BASE` می‌خواند؛ مقدار پیش‌فرض توسعه `http://127.0.0.1:8000/api/v1` است.
- برای استقرار، قبل از بارگذاری `api.js` مقدار `window.REFRESH_API_BASE` را به آدرس واقعی API تغییر بده؛ مثلاً `https://api.example.com/api/v1`.
- در بک‌اند، `CORS_ALLOWED_ORIGINS` باید شامل origin دقیق سایت فرانت‌اند باشد، بدون مسیر و بدون اسلش انتهایی؛ مثال: `https://aali-gh.github.io`.
- JWT در مرورگر نگهداری می‌شود و درخواست‌های محافظت‌شده با Bearer token ارسال می‌شوند. برای محیط عملیاتی حتماً HTTPS فعال باشد.
- مسیرهای فرانت‌اند: `auth.html` ورود/ثبت‌نام، `cart.html` سبد و ثبت سفارش، `account.html` پروفایل، نشانی‌ها و تاریخچه سفارش.
- فرم پذیرش و رهگیری تعمیر در `repair.html` و صفحه اصلی نیز به `/api/v1/repairs/requests/` و `/api/v1/repairs/track/{tracking_code}/` متصل شده‌اند.
- پرداخت آنلاین هنوز متصل نیست؛ checkout فقط سفارش با وضعیت «در انتظار پرداخت» می‌سازد.
