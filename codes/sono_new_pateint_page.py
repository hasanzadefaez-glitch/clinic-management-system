
from help_page import show_help
from tkinter import messagebox
from home_page import *
from first_page import *
import csv
import os
import re
class CustomDropdown(Frame):
    def __init__(self, parent, options, width=14):
        super().__init__(parent,bg="#0F3672",bd=1,relief="sunken")

        self.options = options
        self.var = StringVar()

        self.entry = Entry(
            self,
            textvariable=self.var,
            bg="#0F3672",
            fg="#E7EDF5",
            readonlybackground="#0F3672",
            insertbackground="#E7EDF5",
            width=width,
            font="calibri 18",
            relief="flat",
            state="readonly"
        )
        self.entry.pack(side="left", ipady=5)

        self.btn = Button(
            self,
            text="▼",
            bg="#0F3672",
            fg="#E7EDF5",
            font="calibri 16",
            relief="flat",
            command=self.open_list
        )
        self.btn.pack(side="right", fill="y")

    def open_list(self):
        popup = Toplevel(self)
        popup.overrideredirect(True)
        popup.configure(bg="#0F3672")

        x = self.winfo_rootx()
        y = self.winfo_rooty() + self.winfo_height()

        popup.geometry(f"+{x}+{y}")

        search_var = StringVar()

        search_entry = Entry(
            popup,
            textvariable=search_var,
            bg="#0F3672",
            fg="#E7EDF5",
            insertbackground="#E7EDF5",
            font="calibri 16",
            relief="flat"
        )
        search_entry.pack(fill="x", ipady=5)

        listbox = Listbox(
            popup,
            bg="#0F3672",
            fg="#E7EDF5",
            font="calibri 16",
            relief="groove",
            selectbackground="#263746",
            selectforeground="white",
            height=min(len(self.options), 7)
        )
        listbox.pack()

        def search_options(*args):
            query = search_var.get().lower()

            listbox.delete(0, END)

            for option in self.options:
                if query in option.lower():
                    listbox.insert(END, option)

        search_var.trace_add("write", search_options)

        search_options()

        def choose(event):
            selection = listbox.curselection()
            if selection:
                self.var.set(listbox.get(selection[0]))
                popup.destroy()

        listbox.bind("<<ListboxSelect>>", choose)

    def get(self):
        return self.var.get()
def sono_new_help():
    show_help("sono_new")
def sono_new_pateint_page_tkinter(username,window):
    window3=Frame(window,bg="#111B2A")
    window3.place(relheight=1,relwidth=1)
    frame_top=Frame(window3,bg="#0F3672",bd=15,relief="groove")
    frame_top.place( relx=0.5,
                        rely=0.165,
                        anchor="center",
                        relwidth=1)
    window3.photo=PhotoImage(file=r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\photos\user_photo.png")
    lbl_photo=Label(frame_top,image=window3.photo,bd=0)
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
    btn_back=Button(frame_top,text="بازگشت",font="calibri 16 bold",bg="#263746",fg="#ffffff",command=lambda: btn_back_func(window3))
    btn_back.grid(row=0,column=3,padx=100,pady=20)
    window3.after(1000,
                    lambda: datetime_top(lbl_time,window3))
    btn_help=Button(frame_top,
                        bg="#111B2A",
                        fg="#E7EDF5",
                        font="clibri 25 bold",
                        text="راهنما",
                        command=sono_new_help)
    btn_help.grid(row=2,column=2,padx=200,pady=10)
    frame_entris=Frame(window3,bg="#111B2A",bd=0)
    frame_entris.place( relx=0.5,
                            rely=0.5,
                            anchor="center",
                            relwidth=1)
    vcmd = (window3.register(only_numbers), "%P")
    lbl_name=Label(frame_entris,text="نام و نام خانوادگی: ",font="calibri 20 bold",bg="#111B2A",bd=0,fg="#E7EDF5")
    lbl_name.grid(row=0,column=0,pady=15)
    entry_name=Entry(frame_entris,bg="#0F3672",fg="#E7EDF5",width=14,font="calibri 25")
    entry_name.grid(row=0,column=1,pady=15)
    lbl_phone_number=Label(frame_entris,text="شماره تماس: ",font="calibri 20 bold",bg="#111B2A",bd=0,fg="#E7EDF5")
    lbl_phone_number.grid(row=0,column=2,pady=15)
    entry_phone_number=Entry(frame_entris,validate="key",validatecommand=vcmd,bg="#0F3672",fg="#E7EDF5",width=14,font="calibri 25")
    entry_phone_number.grid(row=0,column=3,pady=15)
    lbl_ID_number=Label(frame_entris,text="کد ملی: ",font="calibri 20 bold",bg="#111B2A",bd=0,fg="#E7EDF5")
    lbl_ID_number.grid(row=0,column=4,pady=15)
    entry_ID_number=Entry(frame_entris,bg="#0F3672",fg="#E7EDF5",width=14,validate="key",validatecommand=vcmd,font="calibri 25")
    entry_ID_number.grid(row=0,column=5,pady=15)
    lbl_doctor=Label(frame_entris,text="دکتر معالج: ",font="calibri 20 bold",bg="#111B2A",bd=0,fg="#E7EDF5")
    lbl_doctor.grid(row=1,column=0,pady=15)
    entry_doctor=Entry(frame_entris,bg="#0F3672",fg="#E7EDF5",width=14,font="calibri 25")
    entry_doctor.grid(row=1,column=1,pady=15)
    lbl_age=Label(frame_entris,text="سن: ",font="calibri 20 bold",bg="#111B2A",bd=0,fg="#E7EDF5")
    lbl_age.grid(row=1,column=2,pady=15)
    entry_age=Entry(frame_entris,bg="#0F3672",fg="#E7EDF5",width=14,font="calibri 25",validate="key",validatecommand=vcmd)
    entry_age.grid(row=1,column=3,pady=15)
    lbl_insurance=Label(frame_entris,text="نوع بیمه: ",font="calibri 20 bold",bg="#111B2A",bd=0,fg="#E7EDF5")
    lbl_insurance.grid(row=1,column=4,pady=15)
    entry_insurance=Entry(frame_entris,bg="#0F3672",fg="#E7EDF5",width=14,font="calibri 25")
    entry_insurance.grid(row=1,column=5,pady=15)
    sono_options=[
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
    lbl_request=Label(frame_entris,text="نوع درخواست: ",font="calibri 20 bold",bg="#111B2A",bd=0,fg="#E7EDF5")
    lbl_request.grid(row=2,column=0,pady=15)
    entry_request=CustomDropdown(frame_entris,sono_options,width=17)
    entry_request.grid(row=2,column=1,pady=15)
    lbl_card_money=Label(frame_entris,text="مقدار پرداختی با کارت: ",font="calibri 20 bold",bg="#111B2A",bd=0,fg="#E7EDF5")
    lbl_card_money.grid(row=2,column=2,pady=15)
    entry_card_money=Entry(frame_entris,bg="#0F3672",fg="#E7EDF5",width=14,font="calibri 25",validate="key",validatecommand=vcmd)
    entry_card_money.grid(row=2,column=3,pady=15)
    lbl_cash_money=Label(frame_entris,text="مقدار پرداختی نقد: ",font="calibri 20 bold",bg="#111B2A",bd=0,fg="#E7EDF5")
    lbl_cash_money.grid(row=2,column=4,pady=15)
    entry_cash_money=Entry(frame_entris,bg="#0F3672",fg="#E7EDF5",width=14,font="calibri 25",validate="key",validatecommand=vcmd)
    entry_cash_money.grid(row=2,column=5,pady=15)
    frame_btn=Frame(window3,bg="#111B2A")
    frame_btn.place(relx=.4,rely=.7)
    frame_info=Frame(window3,bg="#111B2A")
    frame_info.place(anchor="center",relwidth=1,relx=.721,rely=.85)
    btn_enter=Button(frame_btn,
                        bg="#263746",
                        width=14,
                        height=1,
                        text="تایید",
                        font="calibri 25 bold",
                        fg="#E7EDF5",
                        command=lambda:save_sono_pateint(entry_name,
                                                        entry_phone_number,
                                                        entry_ID_number,
                                                        entry_doctor,
                                                        entry_age,
                                                        entry_insurance,
                                                        entry_request,
                                                        entry_cash_money,
                                                        entry_card_money,
                                                        frame_info))
    btn_enter.grid(row=0,column=0)
def only_numbers(value):
        return value.isdigit() or value == ""
def save_sono_pateint(entry_name,
                    entry_phone_number,
                    entry_ID_number,
                    entry_doctor,
                    entry_age,
                    entry_insurance,
                    entry_request,
                    entry_cash_money,
                    entry_card_money,
                    window):
    try:
        info_text=Label(window,
                                text="",
                                font="calibri 20 bold",
                                fg="#E7EDF5",
                                bg="#111B2A",
                                width=50)
        entris=[entry_name,
                        entry_phone_number,
                        entry_ID_number,
                        entry_doctor,
                        entry_age,
                        entry_insurance,
                        entry_request,
                        entry_cash_money,
                        entry_card_money,]
        items=["نام","شماره تماس","کد ملی","دکتر فرستنده","سن","نوع بیمه","نوع درخواست","پول نقد","پول کارتی","تاریخ"]
        a=os.path.exists(r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv")
        if a==False:
            info_text.config(text="دیتا بیس اصلی پاک شده است!!!(زنگ بزن به فائز)")
            info_text.grid(row=1,column=0,pady=15)
            messagebox.showerror("خطا", "دیتابیس اصلی پاک شده است (زنگ بزن به فائز)")
            return
        b=os.path.getsize(r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv")
        if b<=125:
                with open(r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv", "a", newline="", encoding="utf-8-sig") as create_header:
                    write=csv.DictWriter(create_header,fieldnames=items)
                    write.writeheader()
        for entry in entris:
            if entry.get().strip()=="":
                info_text.config(text="یکی از فیلد ها خالی است",fg="#FF0000")
                info_text.grid(row=1,column=0,pady=15)
                entry_name.delete(0, END)
                entry_phone_number.delete(0, END)
                entry_ID_number.delete(0, END)
                entry_doctor.delete(0, END)
                entry_age.delete(0, END)
                entry_insurance.delete(0, END)
                entry_card_money.delete(0, END)
                entry_cash_money.delete(0, END)
                return
        if validate_ID(entry_ID_number.get())==False:
            info_text.config(text="کد ملی درست نیست",fg="#FF0000")
            info_text.grid(row=1,column=0,pady=15)
            return
        if validate_number(entry_phone_number.get())==False:
            info_text.config(text="شماره تماس درست نیست",fg="#FF0000")
            info_text.grid(row=1,column=0,pady=15)
            return
        entris_non_pesian_input=[entry_name.get(),
                        entry_doctor.get(),
                        entry_insurance.get(),]
        result_non_persian = non_persian_input(entris_non_pesian_input)
        if result_non_persian != True:
            info_text.config(text=result_non_persian,fg="#FF0000")
            info_text.grid(row=1,column=0,pady=15)
            return
        prices=[entry_card_money.get(),entry_cash_money.get()]
        result_money = validate_negative_price(prices)
        if result_money!= True:
            info_text.config(text=result_money,fg="#FF0000")
            info_text.grid(row=1,column=0,pady=15)
            return
        result_age= validate_age(entry_age.get())
        if result_age!=True:
            info_text.config(text=result_age,fg="#FF0000")
            info_text.grid(row=1,column=0,pady=15)
            return
        dublicate_pateint_result=test_dublicate_pateint(entris)
        if dublicate_pateint_result!=True:
             info_text.config(text=dublicate_pateint_result,fg="#FF0000")
             info_text.grid(row=1,column=0,pady=15)
             return
        with open(r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv", "a", newline="") as file:
                write=csv.DictWriter(file,fieldnames=items)
                write.writerow({"نام":str(entry_name.get()),
                                "شماره تماس":str(entry_phone_number.get()),
                                "کد ملی":str(entry_ID_number.get()),
                                "دکتر فرستنده":str(entry_doctor.get()),
                                "سن":str(entry_age.get()),
                                "نوع بیمه":str(entry_insurance.get()),
                                "نوع درخواست":str(entry_request.get()),
                                "پول نقد":str(entry_cash_money.get()),
                                "پول کارتی":str(entry_card_money.get()),
                                "تاریخ":sono_patient_time()})
        submit_result=test_submit(entris)
        if submit_result!=True:
            info_text.config(text=submit_result,fg="#FF0000")
            info_text.grid(row=1,column=0,pady=15)
        else:
            info_text.config(text=f"بیمار با موفقیت ثبت شد",fg="#1B4E03")
            info_text.grid(row=1,column=0,pady=15)
    except PermissionError:
        messagebox.showerror("خطا","اجازه خواندن و نوشتن بر روی دیتابیس برداشته شده (زنگ بزن به فائز)")
        return
    except IsADirectoryError:
        messagebox.showerror("خطا","محل دیتابیس اصلی تغییر کرده(زنگ بزن به فائز)")
        return
    except OSError:
        messagebox.showerror("خطا","خطایی در سیستم ذخیره‌سازی رخ داده است. فضای دیسک و دسترسی فایل را بررسی کنید.")
        return
    except csv.Error:
        messagebox.showerror("خطا","ساختار فایل اطلاعات بیماران معتبر نیست.")
        return
    except UnicodeEncodeError:
        messagebox.showerror("خطا","خطا در تبدیل متن برای ذخیره‌سازی اطلاعات رخ داد.")
        return
    except UnicodeDecodeError:
        messagebox.showerror("خطا","خواندن اطلاعات فایل با مشکل مواجه شد.")
        return
    except TclError:
        messagebox.showerror("خطا","خطایی در رابط کاربری رخ داده است. لطفاً دوباره تلاش کنید.")
        return
    except AttributeError:
        messagebox.showerror("خطا","خطای داخلی برنامه رخ داده است. (زنگ بزن به فائز)")
        return
    except TypeError:
        messagebox.showerror("خطا","خطای داخلی در پردازش اطلاعات رخ داده است.")
        return
    #except ValueError:
        messagebox.showerror("خطا","مقدار واردشده قابل پردازش نیست. لطفاً اطلاعات را بررسی کنید.")
        return
def test_dublicate_pateint(entris):
    try:
        with open(r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv", "r", encoding="utf-8-sig") as file:
                pateints=csv.DictReader(file)
                for pateint in pateints:
                    if (pateint["نام"].strip()==entris[0].get().strip() and 
                        pateint["شماره تماس"].strip()==entris[1].get().strip() and 
                        pateint["کد ملی"].strip()==entris[2].get().strip() and 
                        pateint["دکتر فرستنده"].strip()==entris[3].get().strip() and
                        pateint["سن"].strip()==entris[4].get().strip() and
                        pateint["نوع بیمه"].strip()==entris[5].get().strip() and
                        pateint["نوع درخواست"].strip()==entris[6].get().strip() and
                        pateint["پول نقد"].strip()==entris[7].get().strip() and
                        pateint["پول کارتی"].strip()==entris[8].get().strip() and
                        pateint["تاریخ"]==sono_patient_time()):
                        return "بیمار تکراری است"
                else:
                    return True
    except PermissionError:
        messagebox.showerror("خطا","اجازه خواندن و نوشتن بر روی دیتابیس برداشته شده (زنگ بزن به فائز)")
        return
    except IsADirectoryError:
        messagebox.showerror("خطا","محل دیتابیس اصلی تغییر کرده(زنگ بزن به فائز)")
        return
    except OSError:
        messagebox.showerror("خطا","خطایی در سیستم ذخیره‌سازی رخ داده است. فضای دیسک و دسترسی فایل را بررسی کنید.")
        return
    except csv.Error:
        messagebox.showerror("خطا","ساختار فایل اطلاعات بیماران معتبر نیست.")
        return
    except UnicodeEncodeError:
        messagebox.showerror("خطا","خطا در تبدیل متن برای ذخیره‌سازی اطلاعات رخ داد.")
        return
    except UnicodeDecodeError:
        messagebox.showerror("خطا","خواندن اطلاعات فایل با مشکل مواجه شد.")
        return
    except TclError:
        messagebox.showerror("خطا","خطایی در رابط کاربری رخ داده است. لطفاً دوباره تلاش کنید.")
        return
    except AttributeError:
        messagebox.showerror("خطا","خطای داخلی برنامه رخ داده است. (زنگ بزن به فائز)")
        return
    except TypeError:
        messagebox.showerror("خطا","خطای داخلی در پردازش اطلاعات رخ داده است.")
        return
    #except ValueError:
        messagebox.showerror("خطا","مقدار واردشده قابل پردازش نیست. لطفاً اطلاعات را بررسی کنید.")
        return
def test_submit(entris):
    try:
        with open(r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv", "r", encoding="utf-8-sig") as file:
            pateints=csv.DictReader(file)
            for pateint in pateints:
                if (pateint["نام"]==entris[0].get() and 
                    pateint["شماره تماس"]==entris[1].get() and 
                    pateint["کد ملی"]==entris[2].get() and 
                    pateint["دکتر فرستنده"]==entris[3].get() and
                    pateint["سن"]==entris[4].get() and
                    pateint["نوع بیمه"]==entris[5].get() and
                    pateint["نوع درخواست"]==entris[6].get() and
                    pateint["پول نقد"]==entris[7].get() and
                    pateint["پول کارتی"]==entris[8].get() 
                    ):
                    if pateint["تاریخ"]==sono_patient_time():
                        entris[0].delete(0, END)
                        entris[1].delete(0, END)
                        entris[2].delete(0, END)
                        entris[3].delete(0, END)
                        entris[4].delete(0, END)
                        entris[5].delete(0, END)
                        entris[7].delete(0, END)
                        entris[8].delete(0, END)
                        return True
            else:
                    return "بیمار ثبت نشد، دوباره تلاش کنید"
    except PermissionError:
        messagebox.showerror("خطا","اجازه خواندن و نوشتن بر روی دیتابیس برداشته شده (زنگ بزن به فائز)")
        return
    except IsADirectoryError:
        messagebox.showerror("خطا","محل دیتابیس اصلی تغییر کرده(زنگ بزن به فائز)")
        return
    except OSError:
        messagebox.showerror("خطا","خطایی در سیستم ذخیره‌سازی رخ داده است. فضای دیسک و دسترسی فایل را بررسی کنید.")
        return
    except csv.Error:
        messagebox.showerror("خطا","ساختار فایل اطلاعات بیماران معتبر نیست.")
        return
    except UnicodeEncodeError:
        messagebox.showerror("خطا","خطا در تبدیل متن برای ذخیره‌سازی اطلاعات رخ داد.")
        return
    except UnicodeDecodeError:
        messagebox.showerror("خطا","خواندن اطلاعات فایل با مشکل مواجه شد.")
        return
    except TclError:
        messagebox.showerror("خطا","خطایی در رابط کاربری رخ داده است. لطفاً دوباره تلاش کنید.")
        return
    except AttributeError:
        messagebox.showerror("خطا","خطای داخلی برنامه رخ داده است. (زنگ بزن به فائز)")
        return
    except TypeError:
        messagebox.showerror("خطا","خطای داخلی در پردازش اطلاعات رخ داده است.")
        return
    #except ValueError:
        messagebox.showerror("خطا","مقدار واردشده قابل پردازش نیست. لطفاً اطلاعات را بررسی کنید.")
        return
def sono_patient_time():
    hour=jdatetime.datetime.today()
    return hour.strftime("%Y/%m/%d") 
def validate_negative_price(moneys):
    all_money=0
    for money in moneys:
        all_money+=int(money)
        if 0>int(money):
            return "مبلغ منفی است"
    if 0>=all_money:
        return "جمع مبالغ نمیتواند صفر یا منفی باشد"
    else:
        return True
def validate_ID(entry_ID_number):
    for letter in entry_ID_number:
        if letter not in "0123456789":
            return False
    digits = [int(digit) for digit in entry_ID_number]

    if len(digits) != 10:
        return False
    else:
        sum = digits[0]*10 + digits[1]*9 + digits[2]*8 + digits[3]*7 + digits[4]*6 + digits[5]*5 + digits[6]*4 + digits[7]*3 + digits[8]*2
        rem = sum % 11

        if rem < 2:
            if digits[9] == rem:
                return True
        else:
            if digits[9] == (11-rem):
                return True
            else:
               return False
def validate_age(age):
    if 0>=int(age):
        return "سن نامعتبر است"
    elif int(age)>=125:
        return "سن نامعتبر است"
    else:
        return True
def validate_number(number):
    a=re.fullmatch(r"09\d{9}$",number)
    return bool(a)
def non_persian_input(inputs):
    for input in inputs:
        if input.startswith("\u200c") or input.startswith(" "):
            return "ورودی نباید با فاصله یا نیم فاصله شروع بشود"
        elif input.endswith("\u200c") or input.endswith(" "):
            return "ورودی نباید با فاصله یا نیم فاصله پایان یابد"
        previous_letter=False
        for letter in input:
            if previous_letter==True and (letter=="\u200c" or letter==" "):
                return "در اسم نباید چند فاصله یا نمی فاصله پشت سر هم باشند"
            if letter=="\u200c" or letter==" ":
                previous_letter=True
            else:
                previous_letter=False
            if letter not in "  فائز حسن زادهی و ضصثقفغعهخحجچشسیبلاتنمکگپظطزرذدئژءويك \u200c":
                return "اسم باید تماما از حروف فارسی باشد"
    else:
        return True
def btn_back_func(window):
    window.destroy()