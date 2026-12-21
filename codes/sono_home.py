
from help_page import show_help
from tkinter import messagebox
from home_page import *
import csv
from sono_pateints_list import *
from sono_new_pateint_page import *
from sono_money import *
from sono_search_patient import *
def sono_page_main():
    try:
        sono_page_tkinter()
    except PermissionError:
        messagebox.showerror("خطا","اجازه خواندن و نوشتن بر روی دیتابیس برداشته شده (زنگ بزن به فائز)")
    except IsADirectoryError:
        messagebox.showerror("خطا","محل دیتابیس اصلی تغییر کرده(زنگ بزن به فائز)")
    except OSError:
        messagebox.showerror("خطا","خطایی در سیستم ذخیره‌سازی رخ داده است. فضای دیسک و دسترسی فایل را بررسی کنید.")
    except csv.Error:
        messagebox.showerror("خطا","ساختار فایل اطلاعات بیماران معتبر نیست.")
    except UnicodeEncodeError:
        messagebox.showerror("خطا","خطا در تبدیل متن برای ذخیره‌سازی اطلاعات رخ داد.")
    except UnicodeDecodeError:
        messagebox.showerror("خطا","خواندن اطلاعات فایل با مشکل مواجه شد.")
    except TclError:
        messagebox.showerror("خطا","خطایی در رابط کاربری رخ داده است. لطفاً دوباره تلاش کنید.")
    except AttributeError:
        messagebox.showerror("خطا","خطای داخلی برنامه رخ داده است. (زنگ بزن به فائز)")
    except TypeError:
        messagebox.showerror("خطا","خطای داخلی در پردازش اطلاعات رخ داده است.")
    except ValueError:
        messagebox.showerror("خطا","مقدار واردشده قابل پردازش نیست. لطفاً اطلاعات را بررسی کنید.")
def sono_page_tkinter(username,window):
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
                        command=sono_home_help)
    btn_help.grid(row=2,column=2,padx=200,pady=10)
    btn_frame=Frame(window3,bg="#111B2A")
    btn_frame.place( relx=0.7,
                            rely=0.7,
                            anchor="center",
                            relwidth=1)
    sono_btn=Button(btn_frame,bg="#263746",
                        width=12,
                        height=1,
                        text="بیمار جدید",
                        font="calibri 40 bold",
                        fg="#E7EDF5",
                        command=lambda:sono_new_pateint_page_tkinter(username,window))
    sono_btn.grid(row=0,column=0,padx=50,pady=15)
    OPG_btn=Button(btn_frame,bg="#263746",
                        width=12,
                        height=1,
                        text="لیست بیماران",
                        font="calibri 40 bold",
                        fg="#E7EDF5",
                        command=lambda: pateints_list(username,window))
    OPG_btn.grid(row=0,column=1,padx=50,pady=15)
    money_btn=Button(btn_frame,bg="#263746",
                            width=12,
                            height=1,
                            text="گزارش مالی",
                            font="calibri 40 bold",
                            fg="#E7EDF5",
                            command=lambda: sono_money(username,window))
    money_btn.grid(row=1,column=1,padx=50,pady=15)
    search_btn=Button(btn_frame,bg="#263746",
                                width=12,
                                height=1,
                                text="جست و جو بیمار",
                                font="calibri 40 bold",
                                fg="#E7EDF5",
                                command=lambda:sono_search(username,window))
    search_btn.grid(row=1,column=0,padx=50,pady=15)
def sono_home_help():
    show_help("sono_home")
def btn_back_func(window):
    window.destroy()
def datetime_top(lbl,window):
    hour=jdatetime.datetime.now()
    time = hour.strftime("%Y/%m/%d - %H:%M:%S")
    lbl.config(text=time)
    window.after(1000,lambda: datetime_top(lbl,window))
    return time
if __name__=="__main__":
    sono_page_main()