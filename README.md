# Fine Tuner

**Fine Tuner** یک پروژه‌ی آموزشی و پژوهشی برای **آموزش، بهینه‌سازی و مدیریت مدل‌های یادگیری عمیق** است. این پروژه امکان مدیریت چند مدل آموزش دیده، بارگذاری تنظیمات از فایل‌های JSON، و صادرات مدل‌ها به فرمت‌های مختلف مانند ONNX و TensorRT را فراهم می‌کند.

---

## ویژگی‌ها

- آموزش مدل‌ها از صفر یا ادامه آموزش روی مدل‌های از پیش آموزش دیده
- پشتیبانی از حالت‌های مختلف **Fine-Tuning**:
  - Feature Extraction
  - Full Fine-Tuning
  - Layer-Wise Fine-Tuning
- ذخیره و مدیریت مدل‌ها به صورت خودکار با نامگذاری تاریخی
- امکان بارگذاری تنظیمات از فایل JSON برای هر مدل
- تبدیل مدل‌های PyTorch به ONNX و TensorRT
- رابط گرافیکی PySide6 برای مدیریت آسان مدل‌ها و تنظیمات
- مانیتورینگ استفاده از RAM و دیگر منابع سیستم

---

## پیش‌نیازها

- Python 3.10+
- PyTorch
- ONNX
- PySide6
- (اختیاری) TensorRT و PyCUDA برای ساخت فایل `.engine`

برای نصب پیش‌نیازها می‌توانید از دستور زیر استفاده کنید:

```bash
pip install -r requirements.txt
```

---

## ساختار پروژه

```
fine_tuner/
│
├─ app.py                 
├─ train.py             
├─ export_engine.py     
├─ configs/             
│   └─ config_data.json
├─ train_log/            
│   └─ YYYY-MM-DD_HH-MM-SS/
│       ├─ weights/
│       │   └─ best.pt
│       └─ config_data.json
├─ utils/              
│   ├─ data_loader.py
│   ├─ visualization.py
│   └─ helpers.py
├─ UIFiles/                 
│   ├─ main_window.py
│   ├─ main_window.ui
│   └─ hyperparams_dialog.py
├─ requirements.txt   
├─ README.md             
└─ .gitignore           
```

**config_data.json** شامل اطلاعات زیر است:

```json
{
    "venv_path": null,
    "log_path": "/مسیر/به/فولدر/مدل",
    "training_mode": "from_scratch",
    "fine_tuning_mode": "feature_extract",
    "model_params": {...}
}
```

---

## نحوه اجرا

برای اجرای رابط گرافیکی پروژه:

```bash
python app.py
```
---

## نکات مهم

1. هر مدل آموزش دیده در یک پوشه با نام تاریخ و ساعت ساخته می‌شود.
2. تنظیمات مدل‌ها از طریق فایل‌های JSON قابل تغییر است.
3. حالت‌های مختلف Fine-Tuning به شما امکان کنترل دقیق روی آموزش مدل‌ها را می‌دهند.
4. رابط گرافیکی به شما اجازه می‌دهد تنظیمات مدل‌ها را بارگذاری و مدیریت کنید، بدون نیاز به تغییر مستقیم کد.

---
