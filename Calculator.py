import customtkinter as ctk

def zero():
    text_var.set('0')

def one():
    text_var.set('1')

def two():
    text_var.set('2')

def three():
    text_var.set('3')

def four():
    text_var.set('4')

def five():
    text_var.set('5')

def six():
    text_var.set('6')

def seven():
    text_var.set('7')

def eight():
    text_var.set('8')

def nine():
    text_var.set('9')



app = ctk.CTk()

app.geometry('400x400')
app.resizable(False,False)
app.title("Calculator")

text_var = StringVar()
text_var.set('')

entry = ctk.CTkEntry(app,textvariable=text_var)
entry.pack()

btn0 = ctk.CTkButton(app,text='0',command=zero)
btn0.pack()

btn1 = ctk.CTkButton(app,text='1',command=one)
btn1.pack()

btn2 = ctk.CTkButton(app,text='2',command=two)
btn2.pack()

btn3 = ctk.CTkButton(app,text='3',command=three)
btn3.pack()

btn4 = ctk.CTkButton(app,text='4',command=four)
btn4.pack()

btn5 = ctk.CTkButton(app,text='5',command=five)
btn5.pack()

btn6 = ctk.CTkButton(app,text='6',command=six)
btn6.pack()

btn7 = ctk.CTkButton(app,text='7',command=seven)
btn7.pack()

btn8 = ctk.CTkButton(app,text='8',command=eight)
btn8.pack()

btn9 = ctk.CTkButton(app,text='9',command=nine)
btn9.pack()

app.mainloop()