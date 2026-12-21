
from help_page import show_help
from tkinter import *
from first_page import *
from home_page import *
from sono_new_pateint_page import CustomDropdown
from tkinter import messagebox
from datetime import timedelta
import jdatetime
import csv
def mamo_sum_money(username,window):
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
                        command=mamo_money_help)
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
    mamo_options=["همه","عابد میرزایی","زهرا رهبر"]
    mamo_doc=CustomDropdown(filter_frame,mamo_options,width=17)
    mamo_doc.grid(row=0,column=5,pady=0,padx=20)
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
    patient_lbl=Label(lbl_frame,bg="#263746",
                    width=10,
                    height=3,
                    text="تعدا بیمار\n",
                    font="calibri 20 bold",
                    fg="#E7EDF5")
    patient_lbl.grid(row=1,column=1,pady=15,padx=15,ipady=10,ipadx=10)    
    btn_enter=Button(filter_frame,
                             bg="#0F3672",
                             width=14,
                             height=1,
                             text="تایید",
                             font="calibri 20 bold",
                             fg="#E7EDF5",
                             command=lambda:mamo_money_sum_tkinter(from_entry.get(),to_entry.get(),mamo_doc.get(),card_lbl,cash_lbl,all_lbl,patient_lbl))
    btn_enter.grid(row=0,column=6,pady=0,padx=10)
def mamo_money_sum_tkinter(_from,to,request,card,cash,all,patient):
        a=mamo_money_sum(_from,to,request)
        card_money=a["card"]
        cash_money=a["cash"]
        all_pateints=a["patient"]
        card.config(text=str(f"مجموع کارتی:\n{format(card_money,",")}"))
        cash.config(text=str(f"مجموع نقد\n{format(cash_money,",")}"))
        all_money=int(cash_money)+int(card_money)
        all.config(text=str(f"مجموع کل:\n{format(all_money,",")}"))
        patient.config(text=str(f"تعداد بیمار:\n{format(all_pateints,",")}"))
def mamo_money_sum(from_entry,to_entry,mamo_doc):
    card_money=0
    cash_money=0
    all_pateints=0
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
    with open(r"database/Mamo/Mamo_pateint.csv","r",encoding="utf-8-sig") as file:
        pateints=csv.DictReader(file)
        for pateint in pateints:
            
            if mamo_doc=="همه":
                pass
            else:
                if pateint["تاریخ"] in dates and pateint["دکتر معالج"]==mamo_doc:
                    card_money+=(int(pateint["پول کارتی"]))
                    cash_money+=(int(pateint["پول نقد"]))
                    all_pateints+=1
                    continue
                if mamo_doc != "همه" and pateint["دکتر معالج"] != mamo_doc:
                    continue
            if pateint["تاریخ"] in dates:
                card_money+=(int(pateint["پول کارتی"]))
                cash_money+=(int(pateint["پول نقد"]))
                all_pateints+=1
                continue

    return {"card":card_money,"cash":cash_money,"patient":all_pateints}
def mamo_money_help():
    show_help("mamo_money")
def btn_back_func(window):
    window.destroy()
def datetime_top(lbl,window):
    hour=jdatetime.datetime.now()
    time = hour.strftime("%Y/%m/%d - %H:%M:%S")
    lbl.config(text=time)
    window.after(1000,lambda: datetime_top(lbl,window))
    return time