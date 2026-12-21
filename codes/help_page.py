"""
صفحه راهنمای مشترک همه صفحات برنامه
------------------------------------------------------------
ظاهر دقیقاً همان راهنمای صفحه اول است:
زمینه #111B2A ، متن سفید با فونت Calibri 15 ، اسکرول عمودی.
اگر برای صفحه‌ای عکس راهنما بگذارید (helps/<نام صفحه>/help.png) بالای
توضیحات نمایش داده می‌شود؛ اگر نباشد فقط توضیحات نمایش داده می‌شود.
"""
import os
from tkinter import *
from tkinter import ttk


BG = "#111B2A"        # زمینه اصلی
TOP_BG = "#0F3672"    # نوار بالا
FG = "#E7EDF5"
FONT = ("Calibri", 15)

# ---------------------------------------------------------------- متن‌های مشترک
_BACK = "دکمه بازگشت (برگشتن به صفحه قبل)"
_HELP = "دکمه راهنما (همین صفحه)"
_USER = "نام کاربری که وارد شده‌اید و ساعت و تاریخ شمسی (هر ثانیه به‌روز می‌شود)"

_SERVICE_NAMES = {"sono": "سونوگرافی", "opg": "OPG", "mamo": "ماموگرافی"}


def _home(service):
    n = _SERVICE_NAMES[service]
    return {
        "title": f"راهنمای منوی {n}",
        "items": [
            _BACK,
            _HELP,
            f"بیمار جدید: ثبت بیمار جدید در بخش {n}",
            f"لیست بیماران: نمایش جدول بیماران {n} بر اساس بازه تاریخ و خروجی Excel",
            f"گزارش مالی: جمع درآمد کارتی، نقدی و کل بخش {n} در یک بازه تاریخ",
            "جست و جو بیمار: پیدا کردن بیمار و ویرایش یا حذف اطلاعات او",
        ],
    }


def _new(service):
    n = _SERVICE_NAMES[service]
    return {
        "title": f"راهنمای ثبت بیمار جدید ({n})",
        "items": [
            _BACK,
            _HELP,
            "نام و نام خانوادگی: فقط با حروف فارسی (بدون فاصله یا نیم‌فاصله در ابتدا و انتها و بدون فاصله‌های پشت سر هم)",
            "شماره تماس: شماره موبایل ۱۱ رقمی که با 09 شروع شود",
            "کد ملی: ۱۰ رقم و معتبر (اگر اشتباه باشد پیام خطا می‌دهد)",
            "دکتر معالج: نام پزشک فرستنده (فقط حروف فارسی)",
            "سن: عدد بین ۱ تا ۱۲۴",
            "نوع بیمه: نام بیمه بیمار (فقط حروف فارسی)",
            f"نوع درخواست: از لیست بخش {n} انتخاب کنید (با تایپ در کادر بالای لیست، گزینه‌ها فیلتر می‌شوند)",
            "مقدار پرداختی با کارت و نقد: فقط عدد؛ مبلغ منفی مجاز نیست و جمع دو مبلغ نباید صفر باشد",
            "دکمه تایید: اگر همه چیز درست باشد پیام سبز «بیمار با موفقیت ثبت شد» و در غیر این‌صورت پیام قرمز علت خطا نمایش داده می‌شود",
            "ثبت بیمار تکراری (همه اطلاعات یکسان در همان روز) پذیرفته نمی‌شود",
        ],
    }


def _list(service):
    n = _SERVICE_NAMES[service]
    return {
        "title": f"راهنمای لیست بیماران ({n})",
        "items": [
            _BACK,
            _HELP,
            "از تاریخ / تا تاریخ: تاریخ شمسی به شکل 1405/09/22 (تاریخ شروع نباید از پایان جلوتر باشد و هیچ‌کدام نباید از امروز رد شود)",
            *(["نوع درخواست: برای دیدن همه، گزینه «همه» را انتخاب کنید"] if service == "sono" else []),
            "دکمه تایید: بیماران بازه انتخاب‌شده را در جدول پایین نمایش می‌دهد",
            "جدول: نام، شماره تماس، کد ملی، دکتر فرستنده، سن، نوع بیمه، نوع درخواست، پول نقد، پول کارتی و تاریخ (با نوار کناری بالا و پایین بروید)",
            "خروجی Excel: لیست نمایش‌داده‌شده را به صورت فایل xlsx در جایی که انتخاب می‌کنید ذخیره می‌کند (نام پیش‌فرض: تاریخ امروز)",
        ],
    }


def _money(service):
    n = _SERVICE_NAMES[service]
    return {
        "title": f"راهنمای گزارش مالی ({n})",
        "items": [
            _BACK,
            _HELP,
            "از تاریخ / تا تاریخ: تاریخ شمسی به شکل 1405/09/22 (هر دو الزامی است و نباید از امروز رد شود)",
            *(["نوع درخواست: گزارش را فقط برای یک نوع درخواست یا «همه» می‌گیرد"] if service != "all" else []),
            "دکمه تایید: جمع‌ها را محاسبه می‌کند",
            "مجموع کارتی: جمع پرداختی‌های کارتی در بازه انتخابی",
            "مجموع نقد: جمع پرداختی‌های نقدی در بازه انتخابی",
            "مجموع کل: جمع کارتی و نقد",
            f"تعداد بیمار: تعداد بیماران ثبت‌شده در بخش {n} در همین بازه",
        ],
    }


def _search(service):
    n = _SERVICE_NAMES[service]
    return {
        "title": f"راهنمای جست و جوی بیمار ({n})",
        "items": [
            _BACK,
            _HELP,
            "جست و جو با: انتخاب کنید بر اساس چه چیزی جست و جو شود (نام، شماره تماس، کد ملی، دکتر فرستنده، سن، نوع بیمه یا نوع درخواست)",
            "مقدار ورودی: مقداری که می‌خواهید پیدا شود را بنویسید",
            "دکمه تایید: نتایج در جدول پایین نمایش داده می‌شود (اگر بیماری پیدا نشود پیامی می‌آید)",
            "روی هر ردیف جدول کلیک کنید تا پنجره کوچک «ویرایش» و «حذف» باز شود",
            "ویرایش: اطلاعات بیمار را در فرم تغییر دهید   |   حذف: بعد از پرسش اطمینان، بیمار پاک می‌شود",
        ],
    }


def _edit(service):
    n = _SERVICE_NAMES[service]
    return {
        "title": f"راهنمای ویرایش بیمار ({n})",
        "items": [
            _BACK,
            _HELP,
            "اطلاعات فعلی بیمار در ستون‌های سمت چپ نمایش داده می‌شود (فقط برای مقایسه)",
            "اطلاعات جدید را در کادرها وارد کنید؛ قوانین کادرها مثل صفحه ثبت بیمار جدید است (نام فارسی، موبایل با 09، کد ملی معتبر، سن ۱ تا ۱۲۴، مبلغ غیرمنفی)",
            "نوع درخواست: از لیست انتخاب کنید",
            "دکمه ویرایش: تغییرات را ذخیره می‌کند؛ پیام سبز یعنی موفق بود و پیام قرمز علت خطا را نشان می‌دهد",
        ],
    }


# ---------------------------------------------------------------- همه صفحه‌ها
HELP_PAGES = {
    "first_page": {
        "title": "راهنمای صفحه ورود",
        "image": ("helps", "first_page", "help.png"),
        "items": [
            "نام کاربری (نام کاربری داده شده را درون کادر قرار دهید)(حساس به حروف کوچک و بزرگ)",
            "دکمه نمایش رمز عبور",
            "رمز عبور (رمز عبور داده شده رو داخل کادر قرار دهید)(حساس به حروف کوچک و بزرگ)",
            "دکمه تایید (اگر رمز عبور پنج بار اشتباه زده شود ، تا 60 ثانیه قفل میشود)",
            "منو راهنما",
        ],
    },
    "home_page": {
        "title": "راهنمای صفحه اصلی",
        "image": ("helps", "home_page", "help.png"),
        "items": [
            "دکمه برگشت (برگشتن به صفحه اول)",
            "دکمه راهنمایی",
            "رفتن به منو سونوگرافی",
            "رفتن به منو OPG",
            "رفتن به منو ماموگرافی",
            "رفتن به منو گزارش مالی کل (جمع کل درآمد (سونو، OPG، ماموگرافی))",
        ],
    },
    "all_money": {
        "title": "راهنمای گزارش مالی کل",
        "items": [
            _BACK,
            _HELP,
            "از تاریخ / تا تاریخ: تاریخ شمسی به شکل 1405/09/22 (هر دو الزامی است و نباید از امروز رد شود)",
            "دکمه تایید: جمع درآمد هر سه بخش (سونوگرافی، OPG و ماموگرافی) را در این بازه حساب می‌کند",
            "مجموع کارتی: جمع پرداختی‌های کارتی همه بخش‌ها",
            "مجموع نقد: جمع پرداختی‌های نقدی همه بخش‌ها",
            "مجموع کل: جمع کارتی و نقد همه بخش‌ها",
        ],
    },
}
for _k in ("sono", "opg", "mamo"):
    HELP_PAGES[f"{_k}_home"] = _home(_k)
    HELP_PAGES[f"{_k}_new"] = _new(_k)
    HELP_PAGES[f"{_k}_list"] = _list(_k)
    HELP_PAGES[f"{_k}_money"] = _money(_k)
    HELP_PAGES[f"{_k}_search"] = _search(_k)
    HELP_PAGES[f"{_k}_edit"] = _edit(_k)
HELP_PAGES["sono_home"]["image"] = ("helps", "sono", "home", "help.png")


# ---------------------------------------------------------------- پنجره راهنما
def _maximize(window):
    try:
        window.state("zoomed")            # ویندوز و مک
    except TclError:
        try:
            window.attributes("-zoomed", True)   # لینوکس
        except TclError:
            window.geometry(f"{window.winfo_screenwidth()}x{window.winfo_screenheight()}+0+0")


def show_help(key):
    """پنجره راهنمای صفحه‌ای با نام key را باز می‌کند."""
    page = HELP_PAGES[key]
    window = Toplevel()
    window.title(page["title"])
    window.configure(bg=BG)
    _maximize(window)

    canvas = Canvas(window, highlightthickness=0, bg=BG)
    scrollbar = ttk.Scrollbar(window, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)

    main_frame = Frame(canvas, bg=BG)
    frame_id = canvas.create_window((0, 0), window=main_frame, anchor="nw")

    # نوار عنوان (همان تم نوار بالای صفحه‌های برنامه)
    top = Frame(main_frame, bg=TOP_BG, bd=15, relief="groove")
    top.pack(fill="x")
    Label(top, text=page["title"], font=("Calibri", 25, "bold"),
          bg=TOP_BG, fg=FG).pack(pady=15)

    # عکس راهنما (اختیاری)
    photo_path = resource_path(*page["image"]) if page.get("image") else None
    if photo_path and os.path.isfile(photo_path):
        try:
            window.photo = PhotoImage(file=photo_path)
            Label(main_frame, image=window.photo, bd=0, bg=BG).pack()
        except TclError:
            pass

    # فریم توضیحات
    info_frame = Frame(main_frame, bg=BG, bd=0)
    info_frame.pack(fill="x")
    Label(info_frame, text="", font=FONT, bg=BG, fg="white").pack(pady=15)
    for number, text in enumerate(page["items"], start=1):
        Label(info_frame, text=f"{number}: {text}", font=FONT,
              bg=BG, fg="white", wraplength=1100, justify="center").pack(pady=10)
    Label(info_frame, text="", font=FONT, bg=BG, fg="white").pack(pady=15)

    # اسکرول
    def update_scroll(event):
        canvas.configure(scrollregion=canvas.bbox("all"))

    def fit_width(event):
        canvas.itemconfigure(frame_id, width=event.width)

    def mouse_scroll(event):
        if getattr(event, "num", None) == 4:
            canvas.yview_scroll(-1, "units")
        elif getattr(event, "num", None) == 5:
            canvas.yview_scroll(1, "units")
        else:
            step = event.delta / 120 if abs(event.delta) >= 120 else event.delta
            canvas.yview_scroll(int(-1 * step) or (-1 if event.delta > 0 else 1), "units")

    main_frame.bind("<Configure>", update_scroll)
    canvas.bind("<Configure>", fit_width)
    window.bind("<MouseWheel>", mouse_scroll)   # ویندوز و مک
    window.bind("<Button-4>", mouse_scroll)     # لینوکس
    window.bind("<Button-5>", mouse_scroll)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    return window
