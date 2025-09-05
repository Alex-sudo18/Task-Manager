import tkinter as tk
from tkinter import ttk
from tkinter import *
import json
win = tk.Tk()
win.title("Manager of tasks")
win.geometry("350x350")
win.config(background="CadetBlue4")
win.resizable(width=False,height=False)
photo = PhotoImage("C:\\calculator.png")
str_var = StringVar()
#Functions
def add():
    new_lst_box = ent1.get()
    lst_box.insert(0,new_lst_box)
def del_tasks():
    del_task = lst_box.delete(0)
def save():
    "Saves all tasks as json file"
    elems = lst_box.get(0,END)
    with open("task_json.json","w",encoding="utf-8") as file:
        json.dump(list(elems),file,ensure_ascii=False,indent=3)
def delete_for_entry():
    result = ent1.delete(0,END)
#Style
#Style for button
style_btn = ttk.Style()
style_btn.theme_use("default")
style_btn.configure("My.TButton",background="bisque3")
style_btn_red = ttk.Style()
style_btn_red.theme_use("default")
style_btn_red.configure("Mybutton2.TButton",background="white",foreground="red",font=("Arial",11,"bold"))
#Style for Entry
style_ent = ttk.Style()
style_ent.theme_use("default")
style_ent.configure("My.TEntry",background="CornflowerBlue",foreground="green")
#Entryes
ent1 = ttk.Entry(textvariable=str_var,style="My.TEntry",validate="all")
ent1.place(y=67)
#Labels
main_label = ttk.Label(text="Manage tasks with \nTask manager!",font=("Arial",12,"bold"),foreground="black").pack(anchor="n")
label_tasks1 = ttk.Label(text="List of tasks:",font=("Arial",10,"bold italic"),foreground="black").place(anchor="nw",y=45)
#List of tasks
lst_box = Listbox(bg="cyan3",width=30)
lst_box.place(anchor="nw",y=90)
#Scroll bar (vertical)
scrl_bar = ttk.Scrollbar(command=lst_box.yview,orient="vertical").pack(side=RIGHT,fill="y")
#Buttons
#Add tasks
button_add = ttk.Button(text="Add",command=add,width=7,style="My.TButton")
button_add.place(x=132,y=64)
#Save tasks
button_save = ttk.Button(text="Save",command=save,width=7,style="My.TButton")
button_save.place(anchor="nw",y=257)
#Delete tasks
button_del = ttk.Button(text="Delete",command=del_tasks,width=7,style="My.TButton")
button_del.place(x=132,y=257)
#Delete for entry
button_del_ent = ttk.Button(text="✖",command=delete_for_entry,width=2,style="Mybutton2.TButton")
button_del_ent.place(x=188,y=64)
win.mainloop()
