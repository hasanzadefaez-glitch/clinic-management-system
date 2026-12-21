
from help_page import show_help
from tkinter import *
from first_page import *
from sono_home import *
from home_page import *
from OPG_new_pateint_page import *
from OPG_pateints_list import *
from OPG_money import *
from OPG_search_patient import *
def opg_page_main():
    opg_page_tkinter()
def opg_home_help():
    show_help("opg_home")
def opg_page_tkinter(username,window):
    window4=Frame(window,bg="#111B2A")
    window4.place(relheight=1,relwidth=1)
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
    btn_back=Button(frame_top,text="بازگشت",font="calibri 16 bold",bg="#263746",fg="#ffffff",command=lambda: btn_back_func(window4))
    btn_back.grid(row=0,column=3,padx=100,pady=20)
    window4.after(1000,
                    lambda: datetime_top(lbl_time,window4))
    btn_help=Button(frame_top,
                        bg="#111B2A",
                        fg="#E7EDF5",
                        font="clibri 25 bold",
                        text="راهنما",
                        command=opg_home_help)
    btn_help.grid(row=2,column=2,padx=200,pady=10)
    btn_frame=Frame(window4,bg="#111B2A")
    btn_frame.place( relx=0.7,
                            rely=0.7,
                            anchor="center",
                            relwidth=1)
    new_patient=Button(btn_frame,bg="#263746",
                        width=12,
                        height=1,
                        text="بیمار جدید",
                        font="calibri 40 bold",
                        fg="#E7EDF5",
                        command=lambda:OPG_new_pateint_page_tkinter(username,window))
    new_patient.grid(row=0,column=0,padx=50,pady=15)
    all_patients=Button(btn_frame,bg="#263746",
                        width=12,
                        height=1,
                        text="لیست بیماران",
                        font="calibri 40 bold",
                        fg="#E7EDF5",
                        command=lambda: OPG_pateints_list(username,window))
    all_patients.grid(row=0,column=1,padx=50,pady=15)

    money_btn=Button(btn_frame,bg="#263746",
                            width=12,
                            height=1,
                            text="گزارش مالی",
                            font="calibri 40 bold",
                            fg="#E7EDF5",
                            command=lambda: opg_sum_money(username,window))
    money_btn.grid(row=1,column=1,padx=50,pady=15)
    money_btn=Button(btn_frame,bg="#263746",
                            width=12,
                            height=1,
                            text="جست و جو بیمار",
                            font="calibri 40 bold",
                            fg="#E7EDF5",
                            command=lambda: OPG_search(username,window))
    money_btn.grid(row=1,column=0,padx=50,pady=15)
if __name__=="__main__":
    opg_page_main()