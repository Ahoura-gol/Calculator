import customtkinter as ctk

app = ctk.CTk()

app.geometry('400x400')
app.resizable(False,False)
app.title("Calculator")

btn0 = ctk.CTkButton(app,text='0')
btn0.pack()


btn1 = ctk.CTkButton(app,text='1')
btn1.pack()

btn2 = ctk.CTkButton(app,text='2')
btn2.pack()

btn3 = ctk.CTkButton(app,text='3')
btn3.pack()

btn4 = ctk.CTkButton(app,text='4')
btn4.pack()

btn5 = ctk.CTkButton(app,text='5')
btn5.pack()

btn6 = ctk.CTkButton(app,text='6')
btn6.pack()

btn7 = ctk.CTkButton(app,text='7')
btn7.pack()

btn8 = ctk.CTkButton(app,text='8')
btn8.pack()

btn9 = ctk.CTkButton(app,text='9')
btn9.pack()

app.mainloop()