from help_page import show_help
from home_page import *
from mamo_home import *
import csv
import os
from tkinter import *
def sono_search_help():
    show_help("sono_search")
def sono_edit_help():
    show_help("sono_edit")
def sono_search(username,window):
    try:
        window4=Frame(window,bg="#111B2A")
        window4.place(relwidth=1,relheight=1)
        frame_top=Frame(window4,bg="#0F3672",bd=15,relief="groove")
        frame_top.place( relx=0.5,
                            rely=0.165,
                            anchor="center",
                            relwidth=1)
        window4.photo=PhotoImage(file=r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\photos\user_photo.png")
        lbl_photo=Label(frame_top,image=window4.photo,bd=0)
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
        btn_back=Button(frame_top,text="بازگشت",font="calibri 16 bold",bg="#263746",fg="#ffffff",command=lambda: mamo_btn_back_func(window4))
        btn_back.grid(row=0,column=3,padx=100,pady=20)
        window4.after(1000,
                        lambda: datetime_top(lbl_time,window4))
        btn_help=Button(frame_top,
                            bg="#111B2A",
                            fg="#E7EDF5",
                            font="clibri 25 bold",
                            text="راهنما",
                            command=sono_search_help)
        btn_help.grid(row=2,column=2,padx=200,pady=10)
        frame_main=Frame(window4,bg="#003483")
        frame_main=Frame(window4,bg="#003483")
        frame_main.place(relx=0,rely=.35,relwidth=1)
        lbl_name=Label(frame_main,text="جست و جو با: ",bg="#003483",fg="#E7EDF5",font="calibri 25 bold")
        lbl_name.grid(row=0,column=0,padx=15)
        mamo_options=["نام","شماره تماس","کد ملی","دکتر فرستنده","سن","نوع بیمه","نوع درخواست"]
        entry_mamo_search_option=CustomDropdown(frame_main,mamo_options,width=17)
        entry_mamo_search_option.grid(row=0,column=1,pady=15,padx=15)
        lbl_name=Label(frame_main,text="مقدار ورودی: ",bg="#003483",fg="#E7EDF5",font="calibri 25 bold")
        lbl_name.grid(row=0,column=2,padx=15)
        entry_name=Entry(frame_main,bg="#0F3672",fg="#E7EDF5",width=14,font="calibri 25")
        entry_name.grid(row=0,column=3,padx=15)
        btn_enter=Button(frame_main,
                            bg="#263746",
                            width=14,
                            height=1,
                            text="تایید",
                            font="calibri 25 bold",
                            fg="#E7EDF5",
                            command=lambda:sono_get_patient(entry_mamo_search_option.get(),entry_name.get(),window4,username)
                        )
        btn_enter.grid(row=0,column=4,padx=45)
    except PermissionError:
        messagebox.showerror("خطا","اجازه خواندن و نوشتن بر روی دیتابیس برداشته شده (زنگ بزن به فائز)")
        return
    except IsADirectoryError:
        messagebox.showerror("خطا","محل دیتابیس اصلی تغییر کرده(زنگ بزن به فائز)")
        return
    #except OSError:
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
def sono_get_patient(by,user,frame,username):
    try:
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
        list_frame=Frame(frame,bg="#111B2A")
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
                "نوع بیمه", "پول نقد", "پول کارتی"):
            tree_view.column(col, width=130, anchor="center", stretch=False)
        tree_view.heading("نام", text="نام بیمار",anchor="center")
        tree_view.heading("شماره تماس", text="شماره تماس",anchor="center")
        tree_view.heading("کد ملی", text="کد ملی",anchor="center")
        tree_view.heading("دکتر فرستنده", text="دکتر فرستنده",anchor="center")
        tree_view.heading("سن", text="سن",anchor="center")
        tree_view.heading("نوع بیمه", text="نوع بیمه",anchor="center")
        tree_view.heading("نوع درخواست", text="نوع درخواست",anchor="center")
        tree_view.column(col, width=130, anchor="center", stretch=False)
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
        list_frame.place(relwidth=1,relx=0,rely=.45,relheight=.57)
        with open(r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv", "r", newline="", encoding="utf-8-sig") as read_file:
                reader=csv.DictReader(read_file)
                rows=[]
                if by.strip()=="":
                    messagebox.showerror("مقدار خالی","مقدار (جست و جو با:) خالی است")
                    return
                if user.strip()=="":
                    messagebox.showerror("مقدار خالی","مقدار فیلد ورودی خالی است")
                    return
                for patient in reader:
                    user=str(user)

                    if str(user) in patient[by]:
                        rows.append(patient)
                        continue
        for patient in rows:
                tree_view.insert("","end",values=(patient["نام"]
                                        ,patient["شماره تماس"]
                                        ,patient["کد ملی"]
                                        ,patient["دکتر فرستنده"]
                                        ,patient["سن"]
                                        ,patient["نوع بیمه"]
                                        ,patient["نوع درخواست"]
                                        ,patient["پول نقد"]
                                        ,patient["پول کارتی"]
                                        ,patient["تاریخ"]))
        if len(rows)==0:
            messagebox.showinfo("بیمار یافت نشد","بیماری با این اسم یافت نشد")
            return
        def on_click(event):
            selected_item = tree_view.identify_row(event.y)

            if selected_item:
                user_info = tree_view.item(selected_item, "values")

                edit_window = Toplevel()
                edit_window.configure(bg="#111B2A")
        # بقیه کدهای پنجره

                edit_btn = Button(
                    edit_window,
                    text="حذف",
                    command=lambda: sono_delete_patient(user_info)
                )
                edit_btn.grid(row=0,column=1)
                delete_btn = Button(
                    edit_window,
                    text="ویرایش",
                    command=lambda: sono_edit(username, frame, user_info)
                )
                delete_btn.grid(row=0,column=0)
        tree_view.bind("<ButtonRelease-1>", on_click)
    except PermissionError:
        messagebox.showerror("خطا","اجازه خواندن و نوشتن بر روی دیتابیس برداشته شده (زنگ بزن به فائز)")
        return
    except IsADirectoryError:
        messagebox.showerror("خطا","محل دیتابیس اصلی تغییر کرده(زنگ بزن به فائز)")
        return
    #except OSError:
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
    #except TclError:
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
def sono_edit(username,window,user_info):
        try:
            window4=Frame(window,bg="#111B2A")
            window4.place(relwidth=1,relheight=1)
            frame_top=Frame(window4,bg="#0F3672",bd=15,relief="groove")
            frame_top.place( relx=0.5,
                                rely=0.165,
                                anchor="center",
                                relwidth=1)
            window4.photo=PhotoImage(file=r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\photos\user_photo.png")
            lbl_photo=Label(frame_top,image=window4.photo,bd=0)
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
            btn_back=Button(frame_top,text="بازگشت",font="calibri 16 bold",bg="#263746",fg="#ffffff",command=lambda: mamo_btn_back_func(window4))
            btn_back.grid(row=0,column=3,padx=100,pady=20)
            window4.after(1000,
                            lambda: datetime_top(lbl_time,window4))
            btn_help=Button(frame_top,
                                bg="#111B2A",
                                fg="#E7EDF5",
                                font="clibri 25 bold",
                                text="راهنما",
                                command=sono_edit_help)
            btn_help.grid(row=2,column=2,padx=200,pady=10)
            frame_entris=Frame(window4,bg="#111B2A",bd=0)
            frame_entris.place( relx=0.5,
                                        rely=0.5,
                                        anchor="center",
                                        relwidth=1)
            vcmd = (window4.register(only_numbers), "%P")
            before_lbl_name=Label(frame_entris,text="نام و نام خانوادگی: ",font="calibri 20 bold",bg="#111B2A",bd=0,fg="#E7EDF5")
            before_lbl_name.grid(row=0,column=0,pady=15)
            before_entry_name=Entry(frame_entris,bg="#0F3672",fg="#E7EDF5",width=14,font="calibri 25")
            before_entry_name.insert(0,user_info[0])
            before_entry_name.grid(row=0,column=1,pady=15)
            before_lbl_phone_number=Label(frame_entris,text="شماره تماس: ",font="calibri 20 bold",bg="#111B2A",bd=0,fg="#E7EDF5")
            before_lbl_phone_number.grid(row=0,column=2,pady=15)
            before_entry_phone_number=Entry(frame_entris,validate="key",validatecommand=vcmd,bg="#0F3672",fg="#E7EDF5",width=14,font="calibri 25")
            before_entry_phone_number.insert(0,int(str(user_info[1])))
            before_entry_phone_number.grid(row=0,column=3,pady=15)
            before_lbl_ID_number=Label(frame_entris,text="کد ملی: ",font="calibri 20 bold",bg="#111B2A",bd=0,fg="#E7EDF5")
            before_lbl_ID_number.grid(row=0,column=4,pady=15)
            before_entry_ID_number=Entry(frame_entris,bg="#0F3672",fg="#E7EDF5",width=14,validate="key",validatecommand=vcmd,font="calibri 25")
            before_entry_ID_number.insert(0,int(user_info[2]))
            before_entry_ID_number.grid(row=0,column=5,pady=15)
            before_lbl_doctor=Label(frame_entris,text="پزشک فرستنده: ",font="calibri 20 bold",bg="#111B2A",bd=0,fg="#E7EDF5")
            before_lbl_doctor.grid(row=1,column=0,pady=15)
            before_entry_doctor=Entry(frame_entris,bg="#0F3672",fg="#E7EDF5",width=14,font="calibri 25")
            before_entry_doctor.insert(0,user_info[3])
            before_entry_doctor.grid(row=1,column=1,pady=15)
            before_lbl_age=Label(frame_entris,text="سن: ",font="calibri 20 bold",bg="#111B2A",bd=0,fg="#E7EDF5")
            before_lbl_age.grid(row=1,column=2,pady=15)
            before_entry_age=Entry(frame_entris,bg="#0F3672",fg="#E7EDF5",width=14,font="calibri 25",validate="key",validatecommand=vcmd)
            before_entry_age.insert(0,int(user_info[4]))
            before_entry_age.grid(row=1,column=3,pady=15)
            before_lbl_insurance=Label(frame_entris,text="نوع بیمه: ",font="calibri 20 bold",bg="#111B2A",bd=0,fg="#E7EDF5")
            before_lbl_insurance.grid(row=1,column=4,pady=15)
            before_entry_insurance=Entry(frame_entris,bg="#0F3672",fg="#E7EDF5",width=14,font="calibri 25")
            before_entry_insurance.insert(0,user_info[5])
            before_entry_insurance.grid(row=1,column=5,pady=15)
            mamo_options=[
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
            before_lbl_mamo_doc=Label(frame_entris,text="نوع درخواست",font="calibri 20 bold",bg="#111B2A",bd=0,fg="#E7EDF5")
            before_lbl_mamo_doc.grid(row=2,column=0,pady=15)
            before_entry_mamo_doc=CustomDropdown(frame_entris,mamo_options,width=17)
            before_entry_mamo_doc.var.set(user_info[6])
            before_entry_mamo_doc.grid(row=2,column=1,pady=15)
            before_lbl_card_money=Label(frame_entris,text="مقدار پرداختی با کارت: ",font="calibri 20 bold",bg="#111B2A",bd=0,fg="#E7EDF5")
            before_lbl_card_money.grid(row=2,column=2,pady=15)
            before_entry_card_money=Entry(frame_entris,bg="#0F3672",fg="#E7EDF5",width=14,font="calibri 25",validate="key",validatecommand=vcmd)
            before_entry_card_money.insert(0,int(user_info[7]))
            before_entry_card_money.grid(row=2,column=3,pady=15)
            before_lbl_cash_money=Label(frame_entris,text="مقدار پرداختی نقد: ",font="calibri 20 bold",bg="#111B2A",bd=0,fg="#E7EDF5")
            before_lbl_cash_money.grid(row=2,column=4,pady=15)
            before_entry_cash_money=Entry(frame_entris,bg="#0F3672",fg="#E7EDF5",width=14,font="calibri 25",validate="key",validatecommand=vcmd)
            before_entry_cash_money.insert(0,int(user_info[8]))
            before_entry_cash_money.grid(row=2,column=5,pady=15)
            frame_info=Frame(window4,bg="#111B2A")
            frame_info.place(anchor="center",relwidth=1,relx=.721,rely=.85)
            info_text=Label(frame_info,font="calibri 25 bold",bg="#111B2A",fg="#E7EDF5",width=50)
            info_text.grid(row=0,column=0)
            frame_btn=Frame(window4,bg="#111B2A")
            frame_btn.place(relx=.4,rely=.7)
            btn_enter=Button(frame_btn,
                                     bg="#263746",
                                     width=14,
                                     height=1,
                                     text="ویرایش",
                                     font="calibri 25 bold",
                                     fg="#E7EDF5",
                                     command=lambda:sono_edit_patient(info_text,[before_entry_name.get(),
                                                                      str(before_entry_phone_number.get()),
                                                                      before_entry_ID_number.get(),
                                                                      before_entry_doctor.get(),
                                                                      before_entry_age.get(),
                                                                      before_entry_insurance.get(),
                                                                      before_entry_mamo_doc.get(),
                                                                      before_entry_cash_money.get(),
                                                                      before_entry_card_money.get(),]
                                                                      ,user_info))
            btn_enter.grid(row=0,column=0)
        except PermissionError:
                messagebox.showerror("خطا","اجازه خواندن و نوشتن بر روی دیتابیس برداشته شده (زنگ بزن به فائز)")
                return
        except IsADirectoryError:
            messagebox.showerror("خطا","محل دیتابیس اصلی تغییر کرده(زنگ بزن به فائز)")
            return
        #except OSError:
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
def sono_edit_patient(info,entris,user_info):
    try:
        for entry in entris:
            if entry.strip()=="":
                    info.config(text="یکی از فیلد ها خالی است",fg="#FF0000")
                    info.grid(row=1,column=0,pady=15)
                    entris[0].delete(0, END)
                    entris[1].delete(0, END)
                    entris[2].delete(0, END)
                    entris[3].delete(0, END)
                    entris[4].delete(0, END)
                    entris[5].delete(0, END)
                    entris[7].delete(0, END)
                    entris[8].delete(0, END)
                    return
            if validate_ID(entris[2])==False:
                info.config(text="کد ملی درست نیست",fg="#FF0000")
                info.grid(row=1,column=0,pady=15)
                return
            if validate_number(entris[1])==False:
                info.config(text="شماره تماس درست نیست",fg="#FF0000")
                info.grid(row=1,column=0,pady=15)
                return
            entris_non_pesian_input=[entris[0],
                            entris[3],
                            entris[5],]
            result_non_persian = non_persian_input(entris_non_pesian_input)
            if result_non_persian != True:
                info.config(text=result_non_persian,fg="#FF0000")
                info.grid(row=1,column=0,pady=15)
                return
            prices=[entris[7],entris[8]]
            result_money = validate_negative_price(prices)
            if result_money!= True:
                info.config(text=result_money,fg="#FF0000")
                info.grid(row=1,column=0,pady=15)
                return
            result_age= validate_age(entris[4])
            if result_age!=True:
                info.config(text=result_age,fg="#FF0000")
                info.grid(row=1,column=0,pady=15)
                return
        a=os.path.exists(r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv")
        if a==False:
            messagebox.showerror("خطا", "دیتابیس اصلی پاک شده است (زنگ بزن به فائز)")
            return
        b=os.path.getsize(r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv")
        items=["نام","شماره تماس","کد ملی","دکتر فرستنده","سن","نوع بیمه","نوع درخواست","پول نقد","پول کارتی","تاریخ"]
        if b<=120:
                with open(r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv", "a", newline="", encoding="utf-8-sig") as create_header:
                    write=csv.DictWriter(create_header,fieldnames=items)
                    write.writeheader()
        with open(
        r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv","r",newline="",encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            patients = []
            for patient in reader:
                if (patient["نام"].strip() == user_info[0].strip() and
                    patient["شماره تماس"].strip() == user_info[1].strip() and
                    patient["کد ملی"].strip() == user_info[2].strip() and
                    patient["دکتر فرستنده"].strip() == user_info[3].strip() and
                    patient["سن"].strip() == user_info[4].strip() and
                    patient["نوع بیمه"].strip() == user_info[5].strip() and
                    patient["نوع درخواست"].strip() == user_info[6].strip() and
                    patient["پول نقد"].strip() == user_info[7].strip() and
                    patient["پول کارتی"].strip() == user_info[8].strip()):
                    patients.append({"نام":entris[0],
                                     "شماره تماس":entris[1],
                                     "کد ملی":entris[2],
                                     "دکتر فرستنده":entris[3],
                                     "سن":entris[4],
                                     "نوع بیمه":entris[5],
                                     "نوع درخواست":entris[6],
                                     "پول نقد":entris[7],
                                     "پول کارتی":entris[8],
                                     "تاریخ":user_info[9]})
                else:
                    patients.append(patient)
        with open(r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv","w",newline="",encoding="utf-8-sig") as file:
            writer = csv.DictWriter(file, fieldnames=items)
            writer.writeheader()
            writer.writerows(patients)
            sono_test_edit(entris)
    except PermissionError:
        messagebox.showerror("خطا","اجازه خواندن و نوشتن بر روی دیتابیس برداشته شده (زنگ بزن به فائز)")
        return
    except IsADirectoryError:
        messagebox.showerror("خطا","محل دیتابیس اصلی تغییر کرده(زنگ بزن به فائز)")
        return
    #except OSError:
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
def only_numbers(value):
            return value.isdigit() or value == ""
def sono_delete_patient(entris):
    try:
        a=messagebox.askyesno("اطمینان","آیا از حذف بیمار اطمینان دارید")
        if a:
            pass
        else:
            return
        a=os.path.exists(r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv")
        if a==False:
            messagebox.showerror("خطا", "دیتابیس اصلی پاک شده است (زنگ بزن به فائز)")
            return
        b=os.path.getsize(r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv")
        items=["نام","شماره تماس","کد ملی","دکتر فرستنده","سن","نوع بیمه","نوع درخواست","پول نقد","پول کارتی","تاریخ"]
        if b<=120:
                with open(r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv", "a", newline="", encoding="utf-8-sig") as create_header:
                    write=csv.DictWriter(create_header,fieldnames=items)
                    write.writeheader()
        with open(
        r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv","r",newline="",encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            patients = []
            deleted = False
            for patient in reader:
                if (patient["نام"].strip() == entris[0].strip() and
                    patient["شماره تماس"].strip() == entris[1].strip() and
                    patient["کد ملی"].strip() == entris[2].strip() and
                    patient["دکتر فرستنده"].strip() == entris[3].strip() and
                    patient["سن"].strip() == entris[4].strip() and
                    patient["نوع بیمه"].strip() == entris[5].strip() and
                    patient["نوع درخواست"].strip() == entris[6].strip() and
                    patient["پول نقد"].strip() == entris[7].strip() and
                    patient["پول کارتی"].strip() == entris[8].strip()):
                    deleted = True
                else:
                    patients.append(patient)
        if not deleted:
            messagebox.showinfo("بیمار یافت نشد", "بیماری با این اطلاعات وجود نداشت")
            return
        with open(r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv","w",newline="",encoding="utf-8-sig") as file:
            writer = csv.DictWriter(file, fieldnames=items)
            writer.writeheader()
            writer.writerows(patients)
            sono_test_delete(entris)
    except PermissionError:
        messagebox.showerror("خطا","اجازه خواندن و نوشتن بر روی دیتابیس برداشته شده (زنگ بزن به فائز)")
        return
    except IsADirectoryError:
        messagebox.showerror("خطا","محل دیتابیس اصلی تغییر کرده(زنگ بزن به فائز)")
        return
    #except OSError:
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
def sono_test_delete(entris):
    with open(r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv", "r", newline="") as file:
        reader=csv.DictReader(file)
        for patient in reader:
            if (patient["نام"].strip() == entris[0].get().strip() and
                                patient["شماره تماس"].strip() == entris[1].strip() and
                                patient["کد ملی"].strip() == entris[2].strip() and
                                patient["دکتر فرستنده"].strip() == entris[3].strip() and
                                patient["سن"].strip() == entris[4].strip() and
                                patient["نوع بیمه"].strip() == entris[5].strip() and
                                patient["نوع درخواست"].strip() == entris[6].strip() and
                                patient["پول نقد"].strip() == entris[7].strip() and
                                patient["پول کارتی"].strip() == entris[8].strip()):
                messagebox.showerror("خطا","بیمار حذف نشد، دوباره تلاش کنید")
                return
        else:
            messagebox.showinfo("با موفقیت حذف شد","بیمار با موفقیت حذف شد")
            return
def sono_test_edit(entris):
    with open(r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\database\sono\sono_pateint.csv", "r", newline="") as file:
        reader=csv.DictReader(file)
        for patient in reader:
            if (patient["نام"].strip() == entris[0].get().strip() and
                                patient["شماره تماس"].strip() == entris[1].strip() and
                                patient["کد ملی"].strip() == entris[2].strip() and
                                patient["دکتر فرستنده"].strip() == entris[3].strip() and
                                patient["سن"].strip() == entris[4].strip() and
                                patient["نوع بیمه"].strip() == entris[5].strip() and
                                patient["نوع درخواست"].strip() == entris[6].strip() and
                                patient["پول نقد"].strip() == entris[7].strip() and
                                patient["پول کارتی"].strip() == entris[8].strip()):
                messagebox.showerror("خطا","بیمار ویرایش نشد، دوباره تلاش کنید")
                return
        else:
            messagebox.showinfo("با موفقیت ویرایش شد","بیمار با موفقیت ویرایش شد")
            return 
def mamo_btn_back_func(window_des):
    window_des.destroy()