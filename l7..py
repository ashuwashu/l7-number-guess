from tkinter import*
import math 
import tkinter.messagebox
import random

root=Tk()
root.geometry("500x400")

root.title("Geuss the Num,ber")



def check():
    pass
    



title=Label(root, text="Welcome To The Quiz Game", font=("Arial",20,"bold"))
title.pack()
Name=Label(root, text="Name:", font=("Arial",15))
Name.place(x=75, y=120)
Name_Entry=Entry(root, width=20, font=("Arial", 15))
Name_Entry.place(x=150, y=120)
button=Button(root, text="Okay", font=("Arial",15,"bold"))
button.place(x=225, y=170)
show=Label(root, text="Your geuss:", font=("Arial",15))
show.place(x=75, y=210)
show_Entry=Entry(root, width=20, font=("Arial", 15))
show_Entry.place(x=150, y=210)
check=Button(root, text="Okay", font=("Arial",15,"bold"))
check.place(x=225, y=260)



root.mainloop()