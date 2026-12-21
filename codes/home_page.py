from help_page import show_help
from first_page import *
from sono_home import *
from OPG_home import *
from mamo_home import *
from all_money import *
def home_page_tkinter(username,window1):
    window2=Frame(window1,bg="#111B2A")
    window2.place(relheight=1,relwidth=1)
    frame_top=Frame(window2,bg="#0F3672",bd=15,relief="groove")
    frame_top.place( relx=0.5,
                     rely=0.165,
                     anchor="center",
                     relwidth=1)
    window2.photo=PhotoImage(file=r"C:\Users\hasan\OneDrive\Desktop\clinic_app_updated\codes\photos\user_photo.png")
    lbl_photo=Label(frame_top,image=window2.photo,bd=0)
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
    btn_back=Button(frame_top,text="بازگشت",font="calibri 16 bold",bg="#263746",fg="#ffffff",command=lambda: btn_back_func(window2))
    btn_back.grid(row=0,column=3,padx=100,pady=20)
    window2.after(1000,
                 lambda: datetime_top(lbl_time,window2))
    btn_help=Button(frame_top,
                        bg="#111B2A",
                        fg="#E7EDF5",
                        font="clibri 25 bold",
                        text="راهنما",
                        command=home_page_help)
    btn_help.grid(row=2,column=2,padx=200,pady=10)
    btn_frame=Frame(window2,bg="#111B2A")
    btn_frame.place( relx=0.6,
                            rely=0.7,
                            anchor="center",
                            relwidth=1)
    sono_btn=Button(btn_frame,bg="#263746",
                        width=10,
                        height=1,
                        text="سونوگرافی",
                        font="calibri 40 bold",
                        fg="#E7EDF5",
                        command=lambda: sono_page_tkinter(username,window1))
    sono_btn.grid(row=0,column=0,padx=35)
    OPG_btn=Button(btn_frame,bg="#263746",
                        width=10,
                        height=1,
                        text="OPG",
                        font="calibri 40 bold",
                        fg="#E7EDF5",
                        command=lambda: opg_page_tkinter(username,window1))
    OPG_btn.grid(row=0,column=1,padx=35)
    mamo_btn=Button(btn_frame,bg="#263746",
                        width=10,
                        height=1,
                        text="ماموگرافی",
                        font="calibri 40 bold",
                        fg="#E7EDF5",
                        command=lambda: mamo_page_tkinter(username,window1))
    mamo_btn.grid(row=0,column=2,padx=35)
    money_btn=Button(btn_frame,bg="#263746",
                            width=10,
                            height=1,
                            text="گزارش مالی کل",
                            font="calibri 40 bold",
                            fg="#E7EDF5",
                            command=lambda: all_sum_money(username,window1))
    money_btn.grid(row=1,column=1,padx=35,pady=25)
def home_page_help():
    show_help("home_page")
def btn_back_func(window):
    window.destroy()
if __name__=="__main__":
    main_home_page()