# نقشه راه فنی refresh

## دامنه
1. Commerce: کاتالوگ، سبد خرید، سفارش، پرداخت، تخفیف و انبار
2. Repair Service: پذیرش دستگاه، عیب‌یابی، برآورد، تأیید مشتری، تعمیر، کنترل کیفیت و تحویل

## اپلیکیشن‌های پیشنهادی Django
- config: تنظیمات پروژه و محیط‌ها
- accounts: کاربر، پروفایل، نشانی‌ها، OTP و مجوزها
- catalog: محصول، دسته‌بندی، برند، ویژگی و تصویر
- inventory: انبار، گردش موجودی و رزرو کالا
- cart: سبد خرید و آیتم‌ها
- orders: سفارش، اقلام و تاریخچه وضعیت
- payments: تراکنش و callback
- promotions: کوپن و کمپین
- repairs: درخواست تعمیر، دستگاه مشتری، پذیرش و وضعیت
- workshop: تکنسین، تخصیص کار و قطعات مصرفی
- support: تیکت و پشتیبانی
- content: صفحات، بنرها و مقاله‌ها
- analytics: گزارش‌های مدیریتی

## گردش وضعیت تعمیر
REQUESTED → RECEIVED → DIAGNOSING → WAITING_FOR_APPROVAL → APPROVED → IN_REPAIR → QUALITY_CHECK → READY_FOR_PICKUP → COMPLETED

حالت‌های جایگزین: REJECTED، CANCELLED و WAITING_FOR_PARTS. هر تغییر وضعیت باید زمان، عامل تغییر و توضیح داشته باشد. شروع تعمیر پس از برآورد باید منوط به ثبت تصمیم مشتری باشد.

## مدل‌های دامنه اولیه
### Commerce
Category، Brand، Product، ProductVariant، Stock، Cart، CartItem، Order، OrderItem، PaymentTransaction، Coupon و Promotion.

### Repair
CustomerDevice، RepairRequest، RepairIntake، Diagnosis، CustomerApproval، RepairJob، RepairPartUsage، RepairStatusEvent و RepairInvoice.

## APIهای پیشنهادی
- GET /api/v1/products/
- GET /api/v1/products/{slug}/
- GET /api/v1/categories/
- POST /api/v1/cart/items/
- POST /api/v1/orders/
- GET /api/v1/orders/{number}/
- POST /api/v1/repairs/requests/
- GET /api/v1/repairs/track/{tracking_code}/
- POST /api/v1/repairs/{id}/approval/

برای رهگیری عمومی فقط اطلاعات امن و لازم نمایش داده می‌شود؛ یادداشت داخلی تعمیرکار، اطلاعات تماس و شناسه حساس دستگاه عمومی نیست.

## نقش‌ها
- Customer: محصولات، سفارش‌ها و تعمیرهای خودش
- Support: پاسخ‌گویی و هماهنگی
- Technician: کارهای تخصیص‌یافته، عیب‌یابی و عملیات
- Inventory: موجودی و قطعات
- Finance: تراکنش‌ها و فاکتورها
- Manager: دسترسی مدیریتی بر اساس سیاست مجوز

## امنیت و عملیات
- قیمت و موجودی در سمت سرور اعتبارسنجی می‌شوند.
- ایجاد سفارش و callback پرداخت باید idempotent باشد.
- تغییر وضعیت تعمیر نیازمند مجوز و ثبت رویداد است.
- کد رهگیری غیرقابل حدس و endpoint محدودشده از نظر نرخ درخواست است.
- فایل‌های آپلودی از نظر نوع، حجم و دسترسی اعتبارسنجی می‌شوند.
- اطلاعات شخصی در logها ثبت نمی‌شوند.
- تنظیمات و رازها از environment خوانده می‌شوند.
- برای عملیات حساس audit log و تست دسترسی نوشته می‌شود.
