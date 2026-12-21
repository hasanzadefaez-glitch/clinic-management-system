
from help_page import show_help
from tkinter import *
from first_page import *
from home_page import *
from sono_new_pateint_page import CustomDropdown
from tkinter import messagebox
from datetime import timedelta
import jdatetime
from OPG_money import *
from sono_money import *
from sono_money import *
def all_sum_money(username,window):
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
                        command=all_money_help)
    btn_help.grid(row=2,column=2,padx=200,pady=10)
    filter_frame=Frame(window3,bg="#003483")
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
    lbl_frame=Frame(window3,bg="#111B2A")
    lbl_frame.place(relwidth=1,relx=.3,rely=.5)
    card_lbl=Label(lbl_frame,bg="#263746",
                        width=10,
                        height=3,
                        text="مجموع کارتی:\n",
                        font="calibri 20 bold",
                        fg="#E7EDF5")
    card_lbl.grid(row=0,column=0,pady=15,padx=15,ipady=10,ipadx=10)
    cash_lbl=Label(lbl_frame,bg="#263746",
                    width=10,
                    height=3,
                    text="مجموع نقد:\n",
                    font="calibri 20 bold",
                    fg="#E7EDF5")
    cash_lbl.grid(row=0,column=1,pady=15,padx=15,ipady=10,ipadx=10)    
    all_lbl=Label(lbl_frame,bg="#263746",
                    width=10,
                    height=3,
                    text="مجموع کل:\n",
                    font="calibri 20 bold",
                    fg="#E7EDF5")
    all_lbl.grid(row=1,column=0,pady=15,padx=15,ipady=10,ipadx=10)    
    btn_enter=Button(filter_frame,
                             bg="#0F3672",
                             width=14,
                             height=1,
                             text="تایید",
                             font="calibri 20 bold",
                             fg="#E7EDF5",
                             command=lambda:all_money_sum(from_entry.get(),to_entry.get(),card_lbl,cash_lbl,all_lbl))
    btn_enter.grid(row=0,column=6,pady=0,padx=10)
def all_money_sum(_from,to,card_lbl,cash_lbl,all_money):
    sono=sono_money_sum(_from,to,"همه")
    OPG=OPG_money_sum(_from,to,"همه")
    mamo=mamo_money_sum(_from,to,"همه")
    card_money=int(sono["card"])+int(OPG["card"])+int(mamo["card"])
    cash_money=int(sono["cash"])+int(OPG["cash"])+int(mamo["cash"])
    if not _from.strip() or not to.strip():
            messagebox.showerror("خطا","لطفا هر دو تاریخ را ثبت کنید")
            return
    from_year,from_month,from_day=_from.split("/")
    to_year,to_month,to_day=to.split("/")
        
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
    card_lbl.config(text=str(f"مجموع کارتی:\n{format(card_money,",")}"))
    cash_lbl.config(text=str(f"مجموع نقد\n{format(cash_money,",")}"))
    all_money.config(text=f'مجموع کل \n{format(int(cash_money)+int(card_money),",")}')
    return {"card":card_money,"cash":cash_money}
def all_money_help():
    show_help("all_money")
def btn_back_func(window):
    window.destroy()
def datetime_top(lbl,window):
    hour=jdatetime.datetime.now()
    time = hour.strftime("%Y/%m/%d - %H:%M:%S")
    lbl.config(text=time)
    window.after(1000,lambda: datetime_top(lbl,window))
    return time