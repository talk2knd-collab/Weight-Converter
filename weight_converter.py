from tkinter import*

window=Tk()
window.geometry("500x250")
window.title("Weight Converter")
window.config(background="white")

def convert():
    g=float(sv.get())*1000
    p=float(sv.get())*2.20462
    o=float(sv.get())*35.274

    t1.delete("1.0",END)
    t1.insert(END,g)

    t2.delete("1.0",END)
    t2.insert(END,p)

    t3.delete("1.0",END)
    t3.insert(END,o)

    


enter=Label(window,text="Enter the weight in Kg: ",font=("Arial",12))
enter.grid(row=0,column=0)

sv=StringVar()

entry_box=Entry(window,textvariable=sv,bg="light grey",font=("Arial",12))
entry_box.grid(row=0,column=1,padx=10)

gram=Label(window,text="Grams",font=("Arial",12))
gram.grid(row=1,column=0,pady=10)

pounds=Label(window,text="Pounds",font=("Arial",12))
pounds.grid(row=1,column=1,pady=10)

ounce=Label(window,text="Ounces",font=("Arial",12))
ounce.grid(row=1,column=2,pady=10)

c=Button(window,text="Convert",font=("Arial",12),command=convert)
c.grid(row=0,column=2)

t1=Text(window,height=1,width=20)
t2=Text(window,height=1,width=20)
t3=Text(window,height=1,width=20)
t1.grid(row=2,column=0)
t2.grid(row=2,column=1)
t3.grid(row=2,column=2)







window.mainloop()
