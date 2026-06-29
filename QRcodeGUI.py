import pyqrcode
from tkinter import *
import os
import png
def create():
    s=entvar.get()
    url=pyqrcode.create(s)
    url.png("myqr.png",scale=8)
    os.system("myqr.png")

root=Tk()
Label(root,text="Enter QR Code Text").grid(row=0,padx=20)
entvar=StringVar()
Entry(root,textvariable=entvar).grid(row=1,padx=10,pady=10)
Button(root,text="Create",command=create).grid(row=2,padx=20)
mainloop()