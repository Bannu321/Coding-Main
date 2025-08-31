import tkinter as tk
from tkinter import messagebox

class MyGUI:
    def __init__(self):
        self.wind = tk.Tk()


        self.menu_bar = tk.Menu(self.wind)

        self.filemenu = tk.Menu(self.menu_bar, tearoff=0)
        self.filemenu.add_command(label="Close",command=self.on_closing)
        self.filemenu.add_separator()
        self.filemenu.add_command(label="Close withot question",command=exit)
        
        self.actionmenu = tk.Menu(self.menu_bar, tearoff=0)
        self.actionmenu.add_command(label="Show message", command = self.show_mssg)


        self.menu_bar.add_cascade(menu = self.filemenu, label='File')
        self.menu_bar.add_cascade(menu = self.actionmenu, label = "Action")

        self.wind.config(menu=self.menu_bar)



        self.label = tk.Label(self.wind, text="Your Message",font=('Arial',18))
        self.label.pack(padx=18,pady=20)

        self.textbox = tk.Text(self.wind, font=('Arial', 18),height = 5)
        ## TO GET some action to so something for example clicking ctrl+Entr send the mssg we bind it
        self.textbox.bind("<KeyPress>", self.shortcut)
        
        self.textbox.pack(padx=10,pady=10)
        
        self.check_state = tk.IntVar()
        self.check = tk.Checkbutton(self.wind, text='Show Message Box',font=('Arial',10),variable = self.check_state)
        self.check.pack(padx=10,pady=10)

        self.button = tk.Button(self.wind, text = 'Show Message', font=('Arial',18), command=self.show_mssg)
        self.button.pack(padx=10,pady=10)

        self.wind.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        
        self.clearbtn = tk.Button(self.wind, text= "Clear",font=('Arial',15), command=self.clear)
        self.clearbtn.pack(padx=10,pady=10)

        self.wind.mainloop()


    def show_mssg(self):
        # print("Hello world")
        # print(self.check_state.get())
        if self.check_state.get() == 0:
            ## we need to specify the beginning and end so we use '1.0' and tk.END
            print(self.textbox.get('1.0',tk.END))

        else:
            messagebox.showinfo(title="Message", message=self.textbox.get('1.0',tk.END))

    def shortcut(self, event):
        # print(event.keysym)
        # print(event.state)
        if event.state == 12 and event.keysym == "Return":
            # print("Hello world")
            self.show_mssg()
    
    def clear(self):
        self.textbox.delete('1.0',tk.END)

    def on_closing(self):
        if messagebox.askyesno(title="Quit?", message="Do you really want to quit? :"):
            self.wind.destroy()
    


MyGUI()

# print("Hello world")