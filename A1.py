
from tkinter import *
root = Tk()
root.title("login app")
root.geometry("400x400")
frame=Frame(master=root,height=400,width=360,bg="lightblue")
lbl1=Label(master=frame,text="Username",bg="red",fg="white",font=("Arial",12))
lbl2=Label(master=frame,text="email id",bg="red",fg="white",font=("Arial",12))
lbl3=Label(master=frame,text="Password",bg="red",fg="white",font=("Arial",12))
name=Entry(master=frame,width=30)
email=Entry(master=frame,width=30) 
password=Entry(master=frame,width=30,show="*")
def display():
    names=name.get()
    greet="hey"+names
    message="\n Congratulations! You have successfully logged in."
    textbox.insert(END,greet+message)
textbox=Text(master=frame,bg="lightblue",fg="black",font=("Arial",12))
btn = Button(master=frame,text="create account",command=display,bg="red")
frame.place(x=20,y=0)
lbl1.place(x=20,y=20)
name.place(x=150,y=20)
lbl2.place(x=20,y=80)
email.place(x=150,y=80)
lbl3.place(x=20,y=140)
password.place(x=150,y=140)
btn.place(x=150,y=200)
textbox.place(y=250)
root.mainloop()