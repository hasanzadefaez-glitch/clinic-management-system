"""
1:مدیریت فیلد خالی
2: مدیریت راهنما های تمامی صفحات
"""

from help_page import show_help
import hashlib
import jdatetime
from tkinter import *
from tkinter import ttk
import home_page
def main_first_page():
    vaildation_tkinter()
def validation_page_help():
    show_help("first_page")
def vaildation_tkinter():
        window=Tk()
        window.state("zoomed")
        window.resizable(0,0)
        window_Validation=Frame(window,bg="#111B2A")
        window_Validation.place(relheight=1,relwidth=1,relx=0,rely=0)
        frame0 = Frame(window_Validation,
                    bg="#111B2A")
        frame0.place(relx=0.5,
                    rely=0.1,
                    anchor="center")
        frame1 = Frame(window_Validation,
                    bg="#111B2A")
        frame1.place(relx=0.5,
                    rely=0.5,
                    anchor="center",)
        frame2 = Frame(window_Validation,
                    bg="#111B2A")
        frame2.place(relx=0.5,
                    rely=0.75,
                    anchor="center",)
        window.title("مدیریت بیمار کلینیک رادیولوژی و سونوگرافی سینا")
        lbl_intro=Label(frame0,
                        text="برنامه مدیریت بیماران کلینیک سینا",
                        bg="#1C2A3B",
                        fg="#E7EDF5",
                        font=("calibri 30 bold"),
                        bd=10,
                        relief="groove")
        lbl_intro.grid(pady=20,
                    ipady=5,
                    ipadx=5,
                    row=1,
                    column=0)
        lbl_time=Label(window_Validation,
                    text="",
                    font=("arial 25 bold"),
                    bg="#111B2A",
                    fg="#E7EDF5")
        lbl_time.grid(pady=45
                    ,padx=30,
                    ipady=5,
                    ipadx=5,
                    row=2,
                    column=0)
        window_Validation.after(1000,
                                lambda: datetime_top(lbl_time,window_Validation))
        usename_label=Label(frame1,
                            text="نام کاربری: ",
                            font=("calibri 20 bold"),
                            bg="#111B2A",
                            fg="#E7EDF5")
        usename_label.grid(row=1,
                        column=0,
                        padx=10,
                        pady=20)
        username_entry=Entry(frame1,
                            bg="#243449",
                            font="calibri 20 bold",
                            fg="#E7EDF5")
        username_entry.grid(row=1,
                            column=1)
        password_label=Label(frame1,
                            text="رمز عبور: ",
                            font=("calibri 20 bold"),
                            bg="#111B2A" ,
                            fg="#E7EDF5")
        password_label.grid(row=2,
                            column=0,
                            padx=10,
                            pady=20)
        password_showing_var=IntVar()
        password_showing=Checkbutton(frame1
                                    ,font=("calibri 20 bold")
                                    ,bg="#111B2A"
                                    ,activebackground="#111B2A"
                                    ,activeforeground="#E7EDF5"
                                    ,fg="#E7EDF5"
                                    ,selectcolor="#111B2A"
                                    ,variable=password_showing_var
                                    ,command=lambda: show_password(password_showing_var.get(),password_entry))
        password_showing.grid(row=2,
                            column=2)
        password_entry=Entry(frame1,
                            bg="#243449",
                            font="calibri 20 bold",
                            show="*",
                            fg="#E7EDF5")
        password_entry.grid(row=2,
                            column=1)
        btn_enter=Button(frame2,
                        bg="#263746",
                        width=10,
                        height=1,
                        text="تایید",
                        font="calibri 20 bold",
                        fg="#E7EDF5",
                        command=lambda: check_login(username_entry,password_entry,window_Validation,btn_enter,window))
        btn_enter.grid(row=3,
                    column=1,
                    pady=10)
        btn_help=Button(frame2,
                        bg="#111B2A",
                        fg="#E7EDF5",
                        font="clibri 25 bold",
                        text="راهنما",
                        command=validation_page_help)
        btn_help.grid(row=4,
                    column=1)
        window_Validation.mainloop()
def datetime_top(lbl,window):
    hour=jdatetime.datetime.now()
    time = hour.strftime("%Y/%m/%d - %H:%M:%S")
    lbl.config(text=time)
    window.after(1000,lambda: datetime_top(lbl,window))
    return time
chance_of_wrong_validation=5
def check_login(username_entry,password_entry,window,btn_enter,window1):
    global chance_of_wrong_validation
    vaildation_text=Label(window,
                          text="",
                          font="calibri 20 bold",
                          fg="#E7EDF5",
                          bg="#111B2A")
    if chance_of_wrong_validation<=0:
        vaildation_text.config(text="شما از تعداد دفعات ممکن عبور کردید(60 ثانبه)",
                                width=500,fg="#FF0000")
        vaildation_text.place(relx=.4,rely=.6)
        validation_text_error_editor(vaildation_text,window)
        window.after(60000, lambda:time_retake(btn_enter,vaildation_text))
        btn_enter.config(state="disabled")
        return
    vailds=[{"username":"Faez1100","password":"2930415207"},
            {"username":"Sina1399","password":"13617"},
            {"username":"Jacob1356","password":"2938817738"},
            {"username":"Hamideh1358","password":"2938817924"},]
    if password_entry.get().strip()=="" or username_entry.get().strip()=="":
                vaildation_text.config(text="نام کاربری یا رمز عبور خالی است",fg="#FF0000")
                vaildation_text.place(relx=.4,rely=.6)
                username_entry.delete(0, END)
                password_entry.delete(0, END)
                chance_of_wrong_validation-=1
                return
    for vaild in vailds:
        if vaild["username"]==username_entry.get() and vaild["password"]==str(password_entry.get()):
            home_page.home_page_tkinter(username_entry.get(),window1)
            vaildation_text.config(text="",fg="#1B4E03")
            vaildation_text.place(relx=.5,rely=.6)
            username_entry.delete(0, END)
            password_entry.delete(0, END)

            break
            
        else:
            continue
    else:
        chance_of_wrong_validation-=1
        vaildation_text.config(text="نام کاربری یا رمز عبور اشتباه است",fg="#FF0000")
        vaildation_text.place(relx=.4,rely=.6)
        username_entry.delete(0, END)
        password_entry.delete(0, END)
wrong_validation_time_number=60
def validation_text_error_editor(validation_text,window):
    window.after(1000, lambda:editor(validation_text))
    def editor(validation_text):
        global wrong_validation_time_number
        wrong_validation_time_number-=1
        validation_text.config(text=f"شما از تعداد دفعات ممکن رد شدید({wrong_validation_time_number} ثانیه)",fg="#FF0000")
        if wrong_validation_time_number==0:
            wrong_validation_time_number=60
            return
        window.after(1000, lambda:editor(validation_text))
def time_retake(btn_enter,validation_text):
    global chance_of_wrong_validation
    chance_of_wrong_validation=5
    validation_text.grid_remove()
    btn_enter.config(state="normal")
def show_password(password_showing_var,password_entry):
    if password_showing_var == 1:
        password_entry.config(show="")
    else:
        password_entry.config(show="*")
if __name__=="__main__":
    main_first_page()