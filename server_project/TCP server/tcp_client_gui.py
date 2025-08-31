import socket
import threading
import tkinter as tk
import tkinter.scrolledtext
from tkinter import simpledialog

class Clinet:

    def __init__(self,host='127.0.0.1',port=9999):

        self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.client.connect((host,port))

        msg = tk.Tk()
        msg.withdraw()
        # print("Yes")

        self.nick_name = simpledialog.askstring("Nickname","Please choose a nickname",parent=msg)
        
        
        self.gui_done = False
        self.running = True

        gui_thread = threading.Thread(target=self.gui_run)
        recv_thread = threading.Thread(target=self.recieve)
        # write_thread = threading.Thread(target=self.Write)
        gui_thread.start()
        recv_thread.start()
        # write_thread.start()
        
        
    def gui_run(self):
        self.wind = tk.Tk()
        self.wind.configure(bg='lightgray')

        self.chat_label = tk.Label(self.wind, text = "Chat: ", bg="lightgray")
        self.chat_label.config(font=('Arial',14))
        self.chat_label.pack(padx=20, pady=5)

        ## this makes the text history window not able to written by the user it only shows the mssg history
        self.texthist = tk.scrolledtext.ScrolledText(self.wind,state='disabled')
        self.texthist.configure(height=20)
        self.texthist.pack()

        self.msg_label = tk.Label(self.wind, text = "Message : ", bg="lightgray",font=('Arial',14))
        self.msg_label.pack(padx=20, pady=5)

        

        self.input_msg = tk.Text(self.wind, font=('Arial',12))
        self.input_msg.config(height=5)
        self.input_msg.pack(padx=20,pady=5)

        self.send = tk.Button(self.wind,text = "Send" ,font=('Arial',14),bg = "gray",command=self.Write)
        self.send.configure(width=20)
        self.send.pack(padx=20,pady=5)


        self.gui_done = True
        self.wind.protocol("WM_DELETE_WINDOW",self.stop_)

        self.wind.mainloop()

    def recieve(self):
            while self.running:
                try:
                    msg = self.client.recv(1024).decode('utf-8')
                    if msg == "Nick":
                        self.client.send(self.nick_name.encode('utf-8'))
                    else:
                        if self.gui_done:
                            self.texthist.config(state='normal')
                            self.texthist.insert(tk.END,msg)
                            self.texthist.config(state='disabled')
                            self.texthist.yview('end')
                        # print(msg)

                except:
                    print("An Error Occurred!!")
                    self.client.close()
                    break

    def Write(self):
            if self.gui_done:
                mssg = f"{self.nick_name}: {self.input_msg.get('1.0',tk.END)}"
                self.client.send(mssg.encode('utf-8'))
                self.input_msg.delete('1.0',tk.END)
                if mssg == "exit()":
                    self.client.close()

    def stop_(self):
        self.running = False
        self.wind.destroy()
        self.client.close()
        exit()

Clinet()