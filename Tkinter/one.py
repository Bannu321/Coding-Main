import tkinter as tk

wind = tk.Tk()

wind.geometry('670x620')
wind.title("My first Gui")

label = tk.Label(wind, text = "Hello world",font = ('Arial', 18))
label.pack(padx=20,pady=25)


textbox = tk.Text(wind,font=('Arial',12),height = 5)
textbox.pack(padx=30,pady=25)

button = tk.Button(wind,text='Send',font=('Arial',12))
button.pack(padx=25,pady=12)

## use grid to get buttons next to another other than one below other

buttonframe = tk.Frame(wind)
buttonframe.columnconfigure(0,weight=1)
buttonframe.columnconfigure(1,weight=1)
buttonframe.columnconfigure(2,weight=1)
# buttonframe.columnconfigure(3,weight=1)

# btn1.grid(row=0,column=0,sticky="we")
btn1 = tk.Button(buttonframe,text='1',font=('Arial', 10))
btn1.grid(row=0,column=0,sticky=tk.W+tk.E)

btn2 = tk.Button(buttonframe,text='2',font=('Arial', 10))
btn2.grid(row=0,column=1,sticky=tk.W+tk.E)

btn3 = tk.Button(buttonframe,text='3',font=('Arial', 10))
btn3.grid(row=0,column=2,sticky=tk.W+tk.E)

btn4 = tk.Button(buttonframe,text='4',font=('Arial', 10))
btn4.grid(row=1,column=0,sticky=tk.W+tk.E)

btn5 = tk.Button(buttonframe,text='5',font=('Arial', 10))
btn5.grid(row=1,column=1,sticky=tk.W+tk.E)

btn6 = tk.Button(buttonframe,text='6',font=('Arial', 10))
btn6.grid(row=1,column=2,sticky=tk.W+tk.E)

btn7 = tk.Button(buttonframe,text='7',font=('Arial', 10))
btn7.grid(row=2,column=0,sticky=tk.W+tk.E)

btn8 = tk.Button(buttonframe,text='8',font=('Arial', 10))
btn8.grid(row=2,column=1,sticky=tk.W+tk.E)

btn9 = tk.Button(buttonframe,text='9',font=('Arial', 10))
btn9.grid(row=2,column=2,sticky=tk.W+tk.E)

buttonframe.pack(fill='x')

anorbnt = tk.Button(wind, text = 'Test')
anorbnt.place(x=200,y=200, height=100,width=80)

wind.mainloop()
