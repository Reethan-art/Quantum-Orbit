from tkinter import *
from math import sqrt 
root = Tk()
root.title("Quantum Orbit Calculator")
root.configure(bg="#1E1E2E")
def button_click(number):
    entry.insert('end',str(number))
def button_AC():
    entry.delete(0,END)
def button_Back():
    entry.delete(len(entry.get())-1,END)
def Button_mult():
    global f_num
    global math_operation
    first_number=entry.get()
    math_operation = "multiplication"
    f_num=int(first_number)
    entry.delete(0,'end')
def button_equ():
    second_number = entry.get()
    entry.delete(0,'end')
    if  math_operation == "multiplication":
        ans = f_num * int(second_number)
        if ans == 49:
            entry.insert('end'," RCB ALL-OUT")
        else:
            entry.insert('end',ans)
    elif math_operation == "subtraction":       
        ans = s_num - int(second_number)
        entry.insert('end',ans)   
    elif math_operation == "addtion":
        ans = a_num + int(second_number)
        if  ans == 7:
            entry.insert('end'," MS DHONI")
        else:
            entry.insert('end',ans)
    elif math_operation == "Division":
        ans = d_num / float(second_number)
        entry.insert('end',ans)
    elif math_operation == "square":
        ans = q_num **2
        if ans == 49:
            entry.insert('end'," RCB ALL-OUT")
        else:
            entry.insert('end',ans)
    elif math_operation == "square root":
        ans = sqrt(r_num)
        entry.insert('end',ans)
def button_sub():
    global s_num
    global math_operation
    math_operation = "subtraction"
    first_num = entry.get()
    s_num = int(first_num)
    entry.delete(0,'end')
def button_X():
    global a_num
    global math_operation
    math_operation = "addtion"
    first_num = entry.get()
    a_num = int(first_num)
    entry.delete(0,'end')
def buttondiv():
    global d_num
    global math_operation
    math_operation = "Division"
    first_num = entry.get()
    d_num = float(first_num)
    entry.delete(0,'end')
def buttonsquroot():
    global q_num
    global math_operation
    math_operation = "square"
    first_num = entry.get()
    q_num = float(first_num)
    entry.delete(0,'end')
def buttonsqu():
    global r_num
    global math_operation
    math_operation = "square root"
    first_num = entry.get()
    r_num = float(first_num)
    entry.delete(0,'end')

entry = Entry(root,font=('Arial',20),bg="#11111B",fg="white",justify="right")
entry.grid(row=0,column=0,columnspan=4)
button1 = Button(root ,text = '1',font =('Arial',14),padx=10,command=lambda: button_click(1),
                 bg="#313244",fg="white",width=5,height=2)
button1.grid(row=1,column=0)
button2 = Button(root ,text = '2',font =('Arial',14),padx=10,command=lambda: button_click(2),
                 bg="#313244",fg="white",width=5,height=2)
button2.grid(row=1,column=1)
button3 = Button(root ,text = '3',font =('Arial',14),padx=10,command=lambda: button_click(3),
                 bg="#313244",fg="white",width=5,height=2)
button3.grid(row=1,column=2)
button4 = Button(root ,text = '4',font =('Arial',14),padx=10,command=lambda: button_click(4),
                 bg="#313244",fg="white",width=5,height=2)
button4.grid(row=2,column=0)
button5 = Button(root ,text = '5',font =('Arial',14),padx=10,command=lambda: button_click(5),
                 bg="#313244",fg="white",width=5,height=2)
button5.grid(row=2,column=1)
button6 = Button(root ,text = '6',font =('Arial',14),padx=10,command=lambda: button_click(6),
                 bg="#313244",fg="white",width=5,height=2)
button6.grid(row=2,column=2)
button7 = Button(root ,text = '7',font =('Arial',14),padx=10,command=lambda: button_click(7),
                 bg="#313244",fg="white",width=5,height=2)
button7.grid(row=3,column=0)
button8 = Button(root ,text = '8',font =('Arial',14),padx=10,command=lambda: button_click(8),
                 bg="#313244",fg="white",width=5,height=2)
button8.grid(row=3,column=1)
button9 = Button(root ,text = '9',font =('Arial',14),padx=10,command=lambda: button_click(9),
                 bg="#313244",fg="white",width=5,height=2)
button9.grid(row=3,column=2)
button0 = Button(root ,text = '0',font =('Arial',14),padx=10,command=lambda: button_click(0),
                 bg="#313244",fg="white",width=5,height=2)
button0.grid(row=4,column=0)
buttonAC = Button(root,text = 'AC',font =('Arial',10),padx=20,command= button_AC,
                  bg="#F38BA8",fg="black")
buttonAC.grid(row=4,column=1)
buttonBack = Button(root ,text = 'Back',font =('Arial',10),padx=10,command= button_Back)
buttonBack.grid(row=4,column=2)
buttonX = Button(root ,text = '*',font =('Arial',10),padx=10,command=Button_mult,
                 bg="#89B4FA",fg="black")
buttonX.grid(row=1,column=3)
buttonsub = Button(root ,text = '-',font =('BoldArial',10),padx=10,command= button_sub,
                   bg="#89B4FA",fg="black")
buttonsub.grid(row=2,column=3)
buttonadd = Button(root ,text = '+',font =('Arial',10),padx=10,command=button_X,
                   bg="#89B4FA",fg="black")
buttonadd.grid(row=3,column=3)
buttonequ = Button(root , text = '=',font=('Arial',10),padx=20,command=button_equ,
                   bg="#F38BA8",fg="black")
buttonequ.grid(row=4,column=3)
buttondiv = Button(root , text = '%',font=('Arial',10),padx=20,command=buttondiv,
                   bg="#89B4FA",fg="black")
buttondiv.grid(row=5,column=1)
buttondot = Button(root,text = '.',font =('Arial',14),padx=10,command=lambda: button_click('.'),
                 bg="#313244",fg="white",width=5,height=2)
buttondot.grid(row=5,column=0)
buttonsquroot = Button(root , text = 'n\u00B2',font=('Arial',10),padx=20,command=buttonsquroot,
                   bg="#89B4FA",fg="black")
buttonsquroot.grid(row=5,column=2)
buttonsqu = Button(root , text = '\u221A',font=('Arial',10),padx=20,command=buttonsqu,
                   bg="#89B4FA",fg="black")
buttonsqu.grid(row=5,column=3)


root.mainloop()
