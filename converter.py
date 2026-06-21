from tkinter import *
screen=Tk()
screen.geometry("300x300")
def from_kg():
    g=float(value.get())*1000
    p=float(value.get())*2.20462
    o=float(value.get())*35.274
    t1.delete("1.0",END)
    t1.insert(END,g)
    t2.delete("1.0",END)
    t2.insert(END,p)
    t3.delete("1.0",END)
    t3.insert(END,o)

display=Label(screen,text="Enter The wieght in Kg")
value=StringVar()
enter=Entry(screen,textvariable=value)
convert=Button(screen,text="convert",command=from_kg)

grams=Label(screen,text="Grams")
pounds=Label(screen,text="Pounds")
ounce=Label(screen,text="Ounce")
t1=Text(screen,width=10,height=1)
t2=Text(screen,width=10,height=1)
t3=Text(screen,width=10,height=1)

display.place(x=0,y=0)
enter.place(x=140,y=0)
convert.place(x=250,y=0)
grams.place(x=10,y=100)
pounds.place(x=100,y=100)
ounce.place(x=190,y=100)
t1.place(x=10,y=160)
t2.place(x=100,y=160)
t3.place(x=190,y=160)

mainloop()