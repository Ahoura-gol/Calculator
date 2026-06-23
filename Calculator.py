import customtkinter as ctk

def zero():
    # text_var.set('0')
    entry.insert(ctk.END,'0')

def one():
    # text_var.set('1')
    entry.insert(ctk.END,'1')

def two():
    # text_var.set('2')
    entry.insert(ctk.END,'2')

def three():
    # text_var.set('3')
    entry.insert(ctk.END,'3')

def four():
    # text_var.set('4')
    entry.insert(ctk.END,'4')

def five():
    # text_var.set('5')
    entry.insert(ctk.END,'5')

def six():
    # text_var.set('6')
    entry.insert(ctk.END,'6')

def seven():
    # text_var.set('7')
    entry.insert(ctk.END,'7')

def eight():
    # text_var.set('8')
    entry.insert(ctk.END,'8')

def nine():
    # text_var.set('9')
    entry.insert(ctk.END,'9')

def plus():
    # text_var.set('+')
    entry.insert(ctk.END,'+')

def minus():
    # text_var.set('-')
    entry.insert(ctk.END,'-')

def times():
    # text_var.set('*')
    entry.insert(ctk.END,'x')

def division():
    # text_var.set('÷')
    entry.insert(ctk.END,'÷')

def left_par():
    # text_var.set('(')
    entry.insert(ctk.END,'(')

def right_par():
    # text_var.set(')')
    entry.insert(ctk.END,')')

def equal():
    get_entery = entry.get()
    entry.delete(0,ctk.END)
    entry.insert(ctk.END,f'{eval(get_entery)}')

def remove():
    entry.delete(len(entry.get())-1,'end')

def clear():
    entry.delete(0,ctk.END)

def dot():
    # text_var.set('.')
    entry.insert(ctk.END,'.')

app = ctk.CTk()

app.geometry('310x270')
app.resizable(False,False)
app.title("Calculator")

# text_var = StringVar()
# text_var.set('')

entry = ctk.CTkEntry(app,width=260) #,textvariable=text_var
entry.place(x=25,y=50)

btn0 = ctk.CTkButton(app,text='0',command=zero,width=60,height=28)
btn0.place(x=25,y=100)

btn1 = ctk.CTkButton(app,text='1',command=one,width=60,height=28)
btn1.place(x=25,y=130)

btn2 = ctk.CTkButton(app,text='2',command=two,width=60,height=28)
btn2.place(x=25,y=160)

btn3 = ctk.CTkButton(app,text='3',command=three,width=60,height=28)
btn3.place(x=25,y=190)

btn4 = ctk.CTkButton(app,text='4',command=four,width=60,height=28)
btn4.place(x=25,y=220)

btn5 = ctk.CTkButton(app,text='5',command=five,width=60,height=28)
btn5.place(x=90,y=100)

btn6 = ctk.CTkButton(app,text='6',command=six,width=60,height=28)
btn6.place(x=90,y=130)

btn7 = ctk.CTkButton(app,text='7',command=seven,width=60,height=28)
btn7.place(x=90,y=160)

btn8 = ctk.CTkButton(app,text='8',command=eight,width=60,height=28)
btn8.place(x=90,y=190)

btn9 = ctk.CTkButton(app,text='9',command=nine,width=60,height=28)
btn9.place(x=90,y=220)

btn_plus = ctk.CTkButton(app,text='+',command=plus,width=60,height=28)
btn_plus.place(x=155,y=100)

btn_minus = ctk.CTkButton(app,text='-',command=minus,width=60,height=28)
btn_minus.place(x=155,y=130)

btn_times = ctk.CTkButton(app,text='x',command=times,width=60,height=28)
btn_times.place(x=155,y=160)

btn_division = ctk.CTkButton(app,text='÷',command=division,width=60,height=28)
btn_division.place(x=155,y=190)

btn_left_par = ctk.CTkButton(app,text='(',command=left_par,width=60,height=28)
btn_left_par.place(x=155,y=220)

btn_right_par = ctk.CTkButton(app,text=')',command=right_par,width=60,height=28)
btn_right_par.place(x=220,y=100)

btn_equal = ctk.CTkButton(app,text='=',command=equal,width=60,height=28)
btn_equal.place(x=220,y=130)

btn_remove = ctk.CTkButton(app,text='\u232B',command=remove,width=60,height=28)
btn_remove.place(x=220,y=160)

btn_clear = ctk.CTkButton(app,text='C',command=clear,width=60,height=28)
btn_clear.place(x=220,y=190)

btn_dot = ctk.CTkButton(app,text='.',command=clear,width=60,height=28)
btn_dot.place(x=220,y=220)





app.mainloop()