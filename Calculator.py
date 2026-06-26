import customtkinter as ctk
import os
import sys

app = ctk.CTk()

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# icon:
try:
    app.iconbitmap(resource_path("assets/icon.ico"))
except Exception as e:
    print(e)
# app.iconbitmap('icon.ico')
# icon = tk.PhotoImage(file=resource_path("icon2.png"))
# app.iconphoto(True, icon)


app.geometry('310x270')
app.resizable(False,False)
app.title("Calculator")

# text_var = StringVar()
# text_var.set('')

entry = ctk.CTkEntry(app,width=260,font=('Arial',17,'bold')) #,textvariable=text_var
entry.place(x=25,y=50)
entry.insert(0,0)


def zero():
    lbl_show.place_forget()
    if entry.get()=='0':
        entry.delete(0,ctk.END)
    # text_var.set('0')
    entry.insert(ctk.END,'0')

def one():
    lbl_show.place_forget()
    if entry.get()=='0':
        entry.delete(0,ctk.END)
    # text_var.set('1')
    entry.insert(ctk.END,'1')

def two():
    lbl_show.place_forget()
    if entry.get()=='0':
        entry.delete(0,ctk.END)
    # text_var.set('2')
    entry.insert(ctk.END,'2')

def three():
    lbl_show.place_forget()
    if entry.get()=='0':
        entry.delete(0,ctk.END)
    # text_var.set('3')
    entry.insert(ctk.END,'3')

def four():
    lbl_show.place_forget()
    if entry.get()=='0':
        entry.delete(0,ctk.END)
    # text_var.set('4')
    entry.insert(ctk.END,'4')

def five():
    lbl_show.place_forget()
    if entry.get()=='0':
        entry.delete(0,ctk.END)
    # text_var.set('5')
    entry.insert(ctk.END,'5')

def six():
    lbl_show.place_forget()
    if entry.get()=='0':
        entry.delete(0,ctk.END)
    # text_var.set('6')
    entry.insert(ctk.END,'6')

def seven():
    lbl_show.place_forget()
    if entry.get()=='0':
        entry.delete(0,ctk.END)
    # text_var.set('7')
    entry.insert(ctk.END,'7')

def eight():
    lbl_show.place_forget()
    if entry.get()=='0':
        entry.delete(0,ctk.END)
    # text_var.set('8')
    entry.insert(ctk.END,'8')

def nine():
    lbl_show.place_forget()
    if entry.get()=='0':
        entry.delete(0,ctk.END)
    # text_var.set('9')
    entry.insert(ctk.END,'9')

def plus():
    # text_var.set('+')
    global output
    # lbl_show.configure(text='')
    l = []
    for i in entry.get():
        l.append(i)
    if l[-1]!='+' or l[-1]!='-' or l[-1]!='/' or l[-1]!='*':
        if entry.get()!='':
            entry.insert(ctk.END,'+')
            output += entry.get()
            entry.delete(0,ctk.END)
    
    lbl_show.configure(text=f'{equal2()}+')
    lbl_show.place(x=25,y=22)
    
def minus():
    global output
    # lbl_show.configure(text='')
    l = []
    for i in entry.get():
        l.append(i)
    # text_var.set('-')
    if l[-1]!='+' or l[-1]!='-' or l[-1]!='/' or l[-1]!='*':
        if entry.get()!='':
            entry.insert(ctk.END,'-')
            output += entry.get()
            entry.delete(0,ctk.END)    
    lbl_show.configure(text=f'{equal2()}-')
    lbl_show.place(x=25,y=22)

def times():
    global output
    # lbl_show.configure(text='')
    l = []
    for i in entry.get():
        l.append(i)
    # text_var.set('*')
    if l[-1]!='+' or l[-1]!='-' or l[-1]!='/' or l[-1]!='*':
        if entry.get()!='':
            # entry.insert(ctk.END,'x')
            entry.insert(ctk.END,'*')
            output += entry.get()
            entry.delete(0,ctk.END)

    lbl_show.configure(text=f'{equal2()}x')
    lbl_show.place(x=25,y=22)

def division():
    global output
    # lbl_show.configure(text='')
    l = []
    for i in entry.get():
        l.append(i)
    # text_var.set('÷')
    if l[-1]!='+' or l[-1]!='-' or l[-1]!='/' or l[-1]!='*':
        if entry.get()!='':
            # entry.insert(ctk.END,'÷')
            entry.insert(ctk.END,'/')
            output += entry.get()
            entry.delete(0,ctk.END)
    lbl_show.configure(text=f'{equal2()}÷')
    lbl_show.place(x=25,y=22)

def left_par():
    if entry.get()=='0':
        entry.delete(0,ctk.END)
    # text_var.set('(')
    entry.insert(ctk.END,'(')


def right_par():
    if entry.get()=='0':
        entry.delete(0,ctk.END)
    # text_var.set(')')
    entry.insert(ctk.END,')')

def equal():
    global output,output2
    if entry.get()!='':
        # get_entery = entry.get()
        output+=entry.get()
        entry.delete(0,ctk.END)
        entry.insert(ctk.END,f'{eval(output)}')
    output=''
    output2=''
  
output2 = ''
def equal2():
    global output2,output
    output2=output
    output2+=entry.get()
    l = []
    for i in output2:
        l.append(i)
    l.pop(-1)
    # print(l)
    output2 = ''.join(l)
    return eval(output2)
    
    # l = []
    # for i in entry.get():
    #     l.append(i)
    # if l[-1]!='+' or l[-1]!='-' or l[-1]!='/' or l[-1]!='*':
    #     return eval(output)
    # else:
    #     return output

def remove():
    entry.delete(len(entry.get())-1,'end')

def clear():
    if entry.get()!='0':
        entry.delete(0,ctk.END)

def dot():
    # # text_var.set('.')
    # if entry.get()!='':
    #     entry.insert(ctk.END,'.')
    lbl_show.place_forget()
    if entry.get()=='0':
        entry.delete(0,ctk.END)
    # text_var.set('4')
    entry.insert(ctk.END,'.')

output = ''


btn0 = ctk.CTkButton(app,text='0',command=zero,width=60,height=28,font=('Arial',17,'bold'))
btn0.place(x=90,y=220)

btn1 = ctk.CTkButton(app,text='1',command=one,width=60,height=28,font=('Arial',17,'bold'))
btn1.place(x=25,y=100)

btn2 = ctk.CTkButton(app,text='2',command=two,width=60,height=28,font=('Arial',17,'bold'))
btn2.place(x=25,y=130)

btn3 = ctk.CTkButton(app,text='3',command=three,width=60,height=28,font=('Arial',17,'bold'))
btn3.place(x=25,y=160)

btn4 = ctk.CTkButton(app,text='4',command=four,width=60,height=28,font=('Arial',17,'bold'))
btn4.place(x=25,y=190)

btn5 = ctk.CTkButton(app,text='5',command=five,width=60,height=28,font=('Arial',17,'bold'))
btn5.place(x=25,y=220)

btn6 = ctk.CTkButton(app,text='6',command=six,width=60,height=28,font=('Arial',17,'bold'))
btn6.place(x=90,y=100)

btn7 = ctk.CTkButton(app,text='7',command=seven,width=60,height=28,font=('Arial',17,'bold'))
btn7.place(x=90,y=130)

btn8 = ctk.CTkButton(app,text='8',command=eight,width=60,height=28,font=('Arial',17,'bold'))
btn8.place(x=90,y=160)

btn9 = ctk.CTkButton(app,text='9',command=nine,width=60,height=28,font=('Arial',17,'bold'))
btn9.place(x=90,y=190)

btn_plus = ctk.CTkButton(app,text='+',command=plus,width=60,height=28,font=('Arial',17,'bold'))
btn_plus.place(x=155,y=100)

btn_minus = ctk.CTkButton(app,text='-',command=minus,width=60,height=28,font=('Arial',17,'bold'))
btn_minus.place(x=155,y=130)

btn_times = ctk.CTkButton(app,text='x',command=times,width=60,height=28,font=('Arial',17,'bold'))
btn_times.place(x=155,y=160)

btn_division = ctk.CTkButton(app,text='÷',command=division,width=60,height=28,font=('Arial',17,'bold'))
btn_division.place(x=155,y=190)

btn_left_par = ctk.CTkButton(app,text='(',command=left_par,width=60,height=28,font=('Arial',17,'bold'))
btn_left_par.place(x=220,y=130)

btn_right_par = ctk.CTkButton(app,text=')',command=right_par,width=60,height=28,font=('Arial',17,'bold'))
btn_right_par.place(x=220,y=160)

btn_equal = ctk.CTkButton(app,text='=',command=equal,width=60,height=28,font=('Arial',17,'bold'))
btn_equal.place(x=220,y=220)

btn_remove = ctk.CTkButton(app,text='\u232B',command=remove,width=60,height=28,font=('Arial',17,'bold'))
btn_remove.place(x=220,y=100)

btn_clear = ctk.CTkButton(app,text='C',command=clear,width=60,height=28,font=('Arial',17,'bold'))
btn_clear.place(x=220,y=190)

btn_dot = ctk.CTkButton(app,text='.',command=dot,width=60,height=28,font=('Arial',17,'bold'))
btn_dot.place(x=155,y=220)

lbl_show = ctk.CTkLabel(app,text='',font=('Arial',14,'bold'))




app.mainloop()