
from help_page import show_help
from tkinter import ttk
from sono_home import *
from sono_new_pateint_page import CustomDropdown
from datetime import timedelta
from openpyxl import Workbook
from tkinter import filedialog,messagebox
from sono_new_pateint_page import *
def sono_list_help():
    show_help("sono_list")
def pateints_list(username,window1):
    style = ttk.Style()
    style.theme_use("clam")
    style.configure(
    "Treeview",
    background="#111B2A",
    foreground="#E7EDF5",
    font=("Calibri 15"),
    rowheight=45,
    fieldbackground="#111B2A")
    style.configure(
    "Treeview.Heading",
    background="#111B2A",
    foreground="#E7EDF5",
    font=("Calibri 14 bold"),
    padding=10
    )
    window=Frame(window1,bg="#111B2A")
    window.place(relheight=1,relwidth=1)

    list_frame=Frame(window,bg="#111B2A")
    tree_view=ttk.Treeview(list_frame,
                            columns=("نام",
                                            "شماره تماس"
                                            ,"کد ملی"
                                            ,"دکتر فرستنده"
                                            ,"سن"
                                            ,"نوع بیمه"
                                            ,"نوع درخواست"
                                            ,"پول نقد"
                                            ,"پول کارتی"
                                            ,"تاریخ"),
                            show="headings"
                                            )
    for col in ("نام", "شماره تماس", "کد ملی", "دکتر فرستنده", "سن",
            "نوع بیمه", "نوع درخواست", "پول نقد", "پول کارتی"):
        tree_view.column(col, width=130, anchor="center", stretch=False)
    tree_view.heading("نام", text="نام بیمار",anchor="center")
    tree_view.heading("شماره تماس", text="شماره تماس",anchor="center")
    tree_view.heading("کد ملی", text="کد ملی",anchor="center")
    tree_view.heading("دکتر فرستنده", text="دکتر فرستنده",anchor="center")
    tree_view.heading("سن", text="سن",anchor="center")
    tree_view.heading("نوع بیمه", text="نوع بیمه",anchor="center")
    tree_view.heading("نوع درخواست", text="نوع درخواست",anchor="center")
    tree_view.heading("پول نقد", text="پول نقد",anchor="center")
    tree_view.heading("پول کارتی", text="پول کارتی",anchor="center")
    tree_view.heading("تاریخ", text="تاریخ",anchor="center")
    scrollbar = ttk.Scrollbar(
    list_frame,
    orient="vertical",
    command=tree_view.yview
    )

    tree_view.configure(
    yscrollcommand=scrollbar.set
    )

    tree_view.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    list_frame.place(relwidth=1,relx=0,rely=.43,relheight=.57)
    frame_top=Frame(window,bg="#0F3672",bd=15,relief="groove")
    frame_top.place( relx=0.5,
                        rely=0.165,
                        anchor="center",
                        relwidth=1)
    window.photo=PhotoImage(file=r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\photos\user_photo.png")
    lbl_photo=Label(frame_top,image=window.photo,bd=0)
    lbl_photo.grid(pady=20,
                    padx=40,
                    row=0,
                    column=0)
    lbl_username=Label(frame_top,text=username,font="calibri 25 bold",bg="#0F3672",fg="#E7EDF5")
    lbl_username.grid(pady=20,
                    padx=10,
                    row=0,
                    column=1)
    lbl_time=Label(frame_top,
                        text="",
                        font=("arial 25 bold"),
                        bg="#0F3672",
                        fg="#E7EDF5")
    lbl_time.grid(pady=20
                        ,padx=200,
                        ipady=5,
                        ipadx=5,
                        row=0,
                        column=2)
    btn_back=Button(frame_top,text="بازگشت",font="calibri 16 bold",bg="#263746",fg="#ffffff",command=lambda: btn_back_func(window))
    btn_back.grid(row=0,column=3,padx=100,pady=20)
    window.after(1000,
                    lambda: datetime_top(lbl_time,window))
    btn_help=Button(frame_top,
                        bg="#111B2A",
                        fg="#E7EDF5",
                        font="clibri 25 bold",
                        text="راهنما",
                        command=sono_list_help)
    btn_help.grid(row=2,column=2,padx=200,pady=10)
    filter_frame=Frame(window,bg="#003483")
    filter_frame.place(relwidth=1,relx=0,rely=.35)
    from_lbl=Label(filter_frame,text="از تاریخ: ",fg="#E7EDF5",bg="#003483",font="calibri 15")
    from_lbl.grid(row=0,column=0,pady=0,padx=5)
    from_entry=Entry(filter_frame,bg="#0F3672",fg="#E7EDF5",width=14,font="calibri 20")
    from_entry.grid(row=0,column=1,pady=0,padx=5)
    lbl=Label(filter_frame,text="",fg="#E7EDF5",bg="#000000",width=1,font="calibri 20")
    lbl.grid(row=0,column=2,pady=0,padx=5)
    to_lbl=Label(filter_frame,text="تا تاریخ: ",fg="#E7EDF5",bg="#003483",font="calibri 15")
    to_lbl.grid(row=0,column=3,pady=0,padx=10)
    to_entry=Entry(filter_frame,bg="#0F3672",fg="#E7EDF5",width=14,font="calibri 20")
    to_entry.grid(row=0,column=4,pady=0,padx=0)
    sono_options=["همه",
    "آنومالی",
    "آنومالی حاملگی سه‌ماهه دوم",
    "NT-NB",
    "NT جنین CRL",
    "بارداری",
    "بررسی عروق کاروتید",
    "بررسی فیستول شریانی‌وریدی اندام",
    "بررسی سن استخوانی",
    "بیوفیزیک",
    "پانکراس",
    "پستان",
    "پروستات و مثانه",
    "تعیین سن استخوانی",
    "جفت اکرته",
    "چشم",
    "داپلر",
    "داپلر حاملگی",
    "داپلر کلیه",
    "داپلر واریکوسل",
    "داپلر وریدی اندام فوقانی",
    "رحم و ضمائم",
    "ساک حاملگی MSD",
    "شکم",
    "شکم و لگن آقایان",
    "شکم و لگن خانم‌ها",
    "سینه‌ها",
    "سونوگرافی تیروئید",
    "کالر داپلر عروق گردن",
    "کالر داپلر عروق کاروتید دوطرف",
    "کالر داپلر عروق کاروتید",
    "کالر داپلر کلیه پیوندی",
    "کالر داپلر رحم و ضمائم",
    "کالر داپلر شریان‌های اندام تحتانی",
    "کالر داپلر شریان‌های اندام فوقانی",
    "کالر داپلر شریان‌های هر دو اندام تحتانی",
    "کالر داپلر وریدهای اندام تحتانی",
    "کالر داپلر وریدهای هر دو اندام تحتانی",
    "کالر داپلر اسکروتوم و بیضه‌ها",
    "کالر داپلر عروق گردن و کاروتید",
    "کبد و رحم",
    "کبد، کلیه و رحم",
    "کبد و کیسه صفرا",
    "کلیه‌ها و مثانه",
    "کلیه پلی‌کیستیک",
    "کلیه، مثانه و پروستات",
    "کلیه، مثانه و رحم",
    "کلیه و اسکروتوم",
    "گردن",
    "لومبوساکرال",
    "مثانه نوزاد",
    "مثانه و پروستات",
    "حاملگی سه‌ماهه اول",
    "حاملگی سه‌ماهه دوم",
    "حاملگی دوقلویی",
    "حاملگی دوقلویی CRL",
    "حاملگی دوقلویی NT و CRL",
    "حاملگی دوقلویی سه‌ماهه اول"
    ]
    request=CustomDropdown(filter_frame,sono_options,width=17)
    request.grid(row=0,column=5,pady=0,padx=20)
    btn_enter=Button(filter_frame,
                             bg="#0F3672",
                             width=14,
                             height=1,
                             text="تایید",
                             font="calibri 20 bold",
                             fg="#E7EDF5",
                             command=lambda:add_pateint(from_entry.get(),to_entry.get(),request.get(),tree_view))
    btn_enter.grid(row=0,column=6,pady=0,padx=10)
    btn_save=Button(filter_frame,text="خروجی Excel",command=lambda: list_to_excel(tree_view),bg="#0F3672",font="calibri 20 bold", fg="#E7EDF5")
    btn_save.grid(row=0,column=7,pady=0,padx=0)
def add_pateint(from_entry,to_entry,request,tree_view):
    if not from_entry.strip() or not to_entry.strip():
        messagebox.showerror("خطا","لطفا هر دو تاریخ را ثبت کنید")
        return
    from_year,from_month,from_day=from_entry.split("/")
    to_year,to_month,to_day=to_entry.split("/")
    
    date1=jdatetime.date(int(from_year),int(from_month),int(from_day))
    date2=jdatetime.date(int(to_year),int(to_month),int(to_day))
    today=jdatetime.date.today()
    if date1>date2:
        messagebox.showerror("خطا","تاریخ شروع نمیتواند از تاریخ پایان جلو تر باشد")
        return
    if date2>today or date1>today:
        messagebox.showerror("خطا","تاریخ از امروز رد شده است")
        return
    dates = []
    current_date = date1

    while current_date <= date2:
        dates.append(current_date.strftime("%Y/%m/%d"))
        current_date += timedelta(days=1)
    with open(r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv","r",encoding="utf-8-sig") as file:
        pateints=csv.DictReader(file)
        tree_view.delete(*tree_view.get_children())
        for pateint in pateints:
            if request=="همه":
                pass
            else:
                if pateint["تاریخ"] in dates and pateint["نوع درخواست"]==request:
                    tree_view.insert("","end",values=(pateint["نام"]
                                                        ,pateint["شماره تماس"]
                                                        ,pateint["کد ملی"]
                                                        ,pateint["دکتر فرستنده"]
                                                        ,pateint["سن"]
                                                        ,pateint["نوع بیمه"]
                                                        ,pateint["نوع درخواست"]
                                                        ,pateint["پول نقد"]
                                                        ,pateint["پول کارتی"]
                                                        ,pateint["تاریخ"]))
                    continue
                if request != "همه" and pateint["نوع درخواست"] != request:
                    continue
            if pateint["تاریخ"] in dates:
                tree_view.insert("","end",values=(pateint["نام"]
                                                  ,pateint["شماره تماس"]
                                                  ,pateint["کد ملی"]
                                                  ,pateint["دکتر فرستنده"]
                                                  ,pateint["سن"]
                                                  ,pateint["نوع بیمه"]
                                                  ,pateint["نوع درخواست"]
                                                  ,pateint["پول نقد"]
                                                  ,pateint["پول کارتی"]
                                                  ,pateint["تاریخ"]))
                continue
def list_to_excel(tree_view):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "لیست بیماران"
    sheet.append([
    "نام بیمار",
    "شماره تماس",
    "کد ملی",
    "دکتر معالج",
    "سن",
    "نوع بیمه",
    "نوع درخواست",
    "پول نقد",
    "پول کارتی",
    "تاریخ"
    ])
    for item in tree_view.get_children():
        values = tree_view.item(item, "values")
        sheet.append(values)

    file_path = filedialog.asksaveasfilename(
        defaultextension=".xlsx",
        filetypes=[("Excel Files", "*.xlsx")],

        initialfile=f"{sono_patient_time()}.xlsx"
    )

    if not file_path:
        return

    workbook.save(file_path)
    messagebox.showinfo("موفقیت", "فایل Excel ذخیره شد")

def btn_back_func(window):
    window.destroy()