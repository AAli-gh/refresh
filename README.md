# refresh | فروشگاه تکنولوژی و خدمات تعمیرات

فروشگاه فارسی و راست‌چین برند **refresh** برای فروش موبایل، کامپیوتر، قطعات و لوازم جانبی، همراه با مرکز یکپارچه خدمات تعمیرات.

## هویت محصول
- نام برند: refresh
- شعار: تکنولوژی، دوباره تازه می‌شود!
- سبک طراحی: Hybrid؛ رابط روشن و مینیمال با هویت تکنولوژیک
- زبان: فارسی (fa) و RTL
- فونت: Vazirmatn
- رنگ‌های اصلی: سرمه‌ای #10233F، سبز نعنایی #35C9A5 و پس‌زمینه روشن #F5F8FA

## فناوری
- Frontend: HTML5، CSS و Vanilla JavaScript؛ بدون React/Vue
- Backend: Python، Django و Django REST Framework
- Database: SQLite برای توسعه محلی و PostgreSQL برای محیط‌های staging/production
- API: REST نسخه ۱ زیر `/api/v1/`

## وضعیت قابلیت‌ها
- رابط صفحات خانه، فروشگاه، جزئیات محصول، تعمیرات، ورود، سبد خرید و حساب کاربری وجود دارد.
- API کاتالوگ، حساب کاربری JWT، علاقه‌مندی، مقایسه، درخواست/رهگیری تعمیر، سبد خرید پایدار، آدرس‌ها، checkout، سفارش و کوپن در بک‌اند پایه وجود دارند.
- تست‌های خودکار API و workflow اولیه GitHub Actions وجود دارند.
- محصولات نمونه و تصاویر نمونه برای نمایش UI استفاده می‌شوند.
- بک‌اند هنوز روی سرور عمومی مستقر نشده و فرانت‌اند عملیاتی به API Production متصل نیست.
- درگاه پرداخت واقعی، OTP پیامکی، گردش کامل تعمیر، زیرساخت Production و SEO فنی هنوز تکمیل نشده‌اند.

> **مهم:** GitHub Pages فقط فرانت‌اند استاتیک را میزبانی می‌کند. اجرای Django و PostgreSQL به سرویس میزبانی جداگانه نیاز دارد. تا اتصال و آزمون درگاه پرداخت، خرید واقعی فعال محسوب نمی‌شود.

## اجرای فرانت‌اند محلی
از ریشه پروژه:
```bash
python -m http.server 8000
```
سپس `http://localhost:8000` را باز کنید.

## اجرای بک‌اند محلی
راهنمای کامل در [backend/README.md](backend/README.md) قرار دارد. خلاصه:
```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```
فایل `.env.example` را به `.env` کپی کنید، سپس:
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## مستندات پروژه
- [معماری، ERD، نقشه صفحات و جریان‌های کاربر](docs/ARCHITECTURE.md)
- [راهنمای API و بک‌اند](backend/README.md)
- [نقشه راه پروژه](docs/PROJECT_ROADMAP.md)

## اصول امنیت و کسب‌وکار
- قیمت، موجودی، تخفیف و وضعیت سفارش فقط از سرور معتبرند.
- مالکیت سبد، آدرس و سفارش باید در سمت سرور کنترل شود.
- عملیات مالی باید تراکنشی و idempotent باشد.
- هیچ secret یا داده واقعی مشتری نباید در Git ثبت شود.
- محیط Production باید PostgreSQL، HTTPS، DEBUG خاموش، دامنه‌های مجاز محدود و بکاپ قابل بازیابی داشته باشد.
