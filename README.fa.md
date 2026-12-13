# Expense Tracker

[![Python CI](https://github.com/arianosrati/expense-tracker/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/arianosrati/expense-tracker/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
![Tests](https://img.shields.io/badge/Unit%20Tests-23-blue)

[English](README.md)

برنامه مدیریت هزینه‌های شخصی در ترمینال که در دو مرحله توسعه داده شده است. در نسخه اول تمرکز روی منطق برنامه و توابع است و در نسخه دوم، ذخیره اطلاعات و ساختار کد توسعه پیدا کرده‌اند.

## نسخه‌ها

| مرحله | نسخه | توضیحات |
| --- | --- | --- |
| ۱ | [Expense Tracker V1](expense_tracker_v1/README.fa.md) | ثبت، نمایش، جست‌وجو، حذف و محاسبه هزینه‌ها با توابع و ساختارهای داده |
| ۲ | [Expense Tracker V2](expense_tracker_v2/README.fa.md) | نسخه شیءگرا با ذخیره‌سازی JSON، ویرایش، گزارش‌گیری و مدیریت خطا |

## تصاویر پروژه

### نسخه اول

![نمای کلی نسخه اول](assets/screenshots/v1-overview.png)

### نسخه دوم

![نمای کلی نسخه دوم](assets/screenshots/v2-overview.png)

<details>
<summary>گزارش دسته‌بندی، گزارش ماهانه و تست‌های خودکار</summary>

### گزارش دسته‌بندی

![گزارش دسته‌بندی](assets/screenshots/v2-category-report.png)

### گزارش ماهانه

![گزارش ماهانه](assets/screenshots/v2-monthly-report.png)

### تست‌های خودکار

![تست‌های خودکار](assets/screenshots/automated-tests.png)

</details>

## اجرا

پایتون ۳.۱۰ یا جدیدتر کافی است. هر نسخه مستقل اجرا می‌شود و به کتابخانه خارجی نیاز ندارد.

نسخه اول:

```bash
cd expense_tracker_v1
python main.py
```

نسخه دوم (از پوشه اصلی پروژه):

```bash
cd expense_tracker_v2
python main.py
```

جزئیات اجرا و ساختار هر نسخه در README همان پوشه نوشته شده است. مبلغ‌ها به‌صورت عدد صحیح و در یک واحد پول ثابت ثبت می‌شوند.

## مجوز

این پروژه تحت مجوز MIT منتشر شده است.
برای اطلاعات بیشتر، فایل [LICENSE](LICENSE) را مشاهده کنید.