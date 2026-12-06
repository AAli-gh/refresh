# چک‌لیست اجرایی پروژه Refresh

این فایل وضعیت اجرایی را از شواهد موجود در مخزن جدا می‌کند. «انجام‌شده» یعنی در کد یا مستندات قابل مشاهده است؛ تست Production یا قابلیت مستقرشده بدون اجرای واقعی تیک نمی‌خورد.

راهنمای وضعیت: [x] انجام‌شده، [~] نیمه‌کاره/نیازمند تکمیل، [ ] انجام‌نشده.

## فاز ۰ — برنامه‌ریزی و معماری
- [x] هدف محصول و گروه‌های کاربری
- [~] KPIهای اولیه تعریف شده‌اند؛ نیاز به خط مبنا و اتصال Analytics دارند
- [x] Sitemap اولیه و جریان خرید/تعمیر/مدیریت مستند شده
- [x] نقش‌های کاربری و محدوده دسترسی مورد انتظار مستند شده
- [~] ERD مفهومی ایجاد شده؛ باید با مدل‌های نهایی و Migrationها همگام شود
- [x] Modular Monolith با Django REST و فرانت‌اند HTML/Vanilla JS انتخاب شده
- [x] تصمیم SQLite توسعه و PostgreSQL عملیاتی مستند شده
- [x] README و مستند معماری ایجاد/به‌روزرسانی شده
- [x] نمونه تنظیمات محیط و Git ignore ایجاد شده
- [x] الگوی Pull Request ایجاد شده
- [~] Black/Ruff/pre-commit پیکربندی شده؛ هنوز در CI enforce نشده
- [ ] استراتژی branch protection و قواعد merge در تنظیمات GitHub

## فاز ۱ — Frontend
- [x] صفحات اصلی، فروشگاه، محصول، تعمیرات، ورود، سبد و حساب کاربری در مخزن وجود دارند
- [x] ساختار فارسی و RTL در صفحات اصلی
- [~] فونت Vazirmatn استفاده می‌شود؛ self-host و preload نشده
- [~] تصاویر نمونه WebP محلی اضافه شده‌اند؛ responsive srcset و lazy loading کامل نیست
- [~] CSS و JS مشترک و helperهای مشترک وجود دارند؛ partial/component system کامل نیست
- [ ] استانداردسازی Tailwind و design tokens
- [ ] ممیزی semantic HTML و یک H1 برای همه صفحات
- [ ] پوشش hover/focus/active/disabled/loading/empty/error برای همه کنترل‌ها
- [ ] صفحات اختصاصی 403/404/500
- [ ] ممیزی کامل فرم‌ها، Toast و اعتبارسنجی سمت کلاینت
- [ ] تست WCAG AA، keyboard، axe و prefers-reduced-motion
- [ ] Lighthouse و Core Web Vitals
- [ ] تست واقعی Chrome/Firefox/Edge/Safari و عرض 320 تا 1920
- [ ] minify/bundle، cache immutable و noscript

## فاز ۲ — Backend
- [x] Django و DRF و API نسخه‌بندی‌شده
- [x] مدل‌های پایه حساب، کاتالوگ، تعمیر، علاقه‌مندی، مقایسه، سبد و سفارش
- [x] ثبت‌نام/ورود JWT و نقش‌های اولیه
- [x] سبد پایدار، مالکیت کاربر، آدرس‌ها، checkout، snapshot قیمت و کوپن
- [x] transaction.atomic و idempotency برای checkout
- [~] تست‌های API و CI پایه وجود دارند؛ باید بعد از تثبیت Migrationها دوباره اجرا شوند
- [~] PostgreSQL driver و تنظیم DATABASE_URL وجود دارد؛ Production DB راه‌اندازی نشده
- [ ] Migrationهای واقعی و commitشده برای تمام اپ‌ها
- [ ] ایندکس/constraint و query plan ممیزی‌شده
- [ ] Seed/fixture استاندارد
- [ ] بررسی کامل N+1 و لایه‌بندی service/selector
- [ ] OpenAPI قابل انتشار و فرمت یکدست خطا
- [ ] پوشش جامع throttling و permissionها
- [ ] OTP، بازیابی رمز و ابطال/خروج از همه دستگاه‌ها
- [ ] گردش کامل وضعیت تعمیر و تاریخچه اقدامات
- [ ] پرداخت، verify سمت سرور و ثبت رویداد تراکنش
- [ ] Celery/Redis، ایمیل/SMS و retry
- [ ] مدیریت امن آپلودها
- [ ] Admin سفارشی و محدودسازی دسترسی/مسیر

## فاز ۳ — امنیت
- [x] تنظیمات محیطی و عدم نیاز به secret واقعی در Git
- [x] Production اکنون برای Secret، DEBUG خاموش، ALLOWED_HOSTS و PostgreSQL اجباری fail-closed است
- [x] baseline هدرهای nosniff، X-Frame، Referrer-Policy و cookie flags
- [x] CORS با originهای صریح
- [~] HTTPS redirect، secure cookies و HSTS فقط در حالت production پیکربندی شده‌اند؛ هنوز روی سرور آزموده نشده‌اند
- [ ] اجرای check --deploy روی تنظیمات و دامنه واقعی
- [ ] CSP بدون unsafe-inline
- [ ] تست XSS/CSRF/IDOR/redirect/mass assignment و upload
- [ ] محدودیت تلاش ورود و 2FA مدیر
- [ ] Gitleaks، pip-audit/Dependabot و اسکن وابستگی‌ها
- [ ] WAF، فایروال، SSH و جداسازی شبکه دیتابیس
- [ ] Backup خودکار و تست Restore
- [ ] Audit log و مانیتورینگ خطا

## فاز ۴ — SEO
- [~] HTML صفحات عمومی موجود است؛ محتوای داینامیک محصول باید server-render یا pre-render شود
- [ ] robots.txt و sitemap.xml
- [ ] canonical و redirect policy
- [ ] URLهای تمیز محصول و pagination قابل crawl
- [ ] title و description یکتا برای همه صفحات
- [ ] Schemaهای Organization/WebSite/Product/Service/Breadcrumb
- [ ] Open Graph، favicon کامل و manifest
- [ ] Search Console، Bing و Analytics با رویدادهای تبدیل
- [ ] تحقیق کلمات کلیدی و محتوای اصیل
- [ ] Google Business Profile در صورت فعالیت محلی

## فاز ۵ — DevOps و انتشار
- [x] GitHub Pages برای فرانت‌اند استاتیک
- [~] GitHub Actions برای syntax JS و تست بک‌اند پایه
- [ ] میزبانی جداگانه API و PostgreSQL
- [ ] Docker/Compose، Gunicorn و Nginx
- [ ] collectstatic و media storage
- [ ] staging مشابه production
- [ ] CI lint/test/migration check و deploy/rollback
- [ ] مانیتورینگ uptime، Sentry و health check
- [ ] backup و CDN/cache

## موارد خارج از دامنه فعلی یا اختیاری
- Dark mode تا زمان نیاز محصول
- hreflang تا زمانی که سایت چندزبانه نشده
- React/Vue و Kubernetes/Microservices؛ با معماری فعلی لازم نیستند
- FAQ/Article schema تا پیش از ایجاد محتوای مربوطه

## گام بعدی اجباری
1. ساخت و commit کردن Migrationهای واقعی؛ تا قبل از آن انتشار بک‌اند ممنوع.
2. بازبینی تنظیمات امنیتی و تست کامل CI.
3. تکمیل گردش تعمیر و اتصال درگاه پرداخت sandbox.
4. انتخاب میزبان API/PostgreSQL و اتصال فرانت‌اند به API staging.
