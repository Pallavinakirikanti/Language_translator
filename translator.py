from tkinter import *
from tkinter import ttk, messagebox
from googletrans import Translator, LANGUAGES
from PIL import Image, ImageTk

root = Tk()
root.title("Google Translator")
root.geometry("1080x400")
root.configure(bg="white")

translator=Translator()

def label_change():
    c=combo1.get()
    c1=combo2.get()
    label1.configure(text=c)
    label2.configure(text=c1)
    root.after(1000,label_change)


def translate_now():
    try:
        text_=text1.get(1.0, END).strip()
        dest_language=combo2.get()

        if text_=="":
            messagebox.showwarning("Warning","Please enter text")
            return

        for code,lang in LANGUAGES.items():
            if lang.lower()==dest_language.lower():
                dest_code=code
                break

        translated=translator.translate(text_,dest=dest_code)

        text2.delete(1.0,END)
        text2.insert(END,translated.text)

    except Exception as e:
        messagebox.showerror("Error","Translation Failed! Please try again.")

img=Image.open("arrow2.png")
new_width=150
ratio=new_width/img.width
new_height = int(img.height*ratio)
img=img.resize((new_width,new_height))
arrow_image=ImageTk.PhotoImage(img)

image_label=Label(root,image=arrow_image, bg="white")
image_label.place(x=460,y=60)


icon=PhotoImage(file="google.png")
root.iconphoto(False,icon)

language=list(LANGUAGES.values())

combo1=ttk.Combobox(root,values=language,font="Roboto 14",state="readonly")
combo1.place(x=110,y=20)
combo1.set("english")

label1=Label(root,text="english",font="Segoe 20 bold",bg="white",width=18,bd=5,relief=GROOVE)
label1.place(x=70,y=50)

frame1 = Frame(root,bg="black",bd=5)
frame1.place(x=10,y=108,width=440,height=210)

text1=Text(frame1,font="Roboto 16",bg="white",relief=GROOVE,wrap=WORD)
text1.place(x=0,y=0,width=430,height=200)

scrollbar1=Scrollbar(frame1,command=text1.yview)
scrollbar1.pack(side="right",fill="y")
text1.configure(yscrollcommand=scrollbar1.set)

combo2=ttk.Combobox(root,values=language,font="Roboto 14",state="readonly")
combo2.place(x=730,y=20)
combo2.set("hindi")

label2=Label(root,text="hindi",font="Segoe 20 bold",bg="white",width=18,bd=5,relief=GROOVE)
label2.place(x=690,y=50)

frame2 = Frame(root,bg="black",bd=5)
frame2.place(x=620,y=108,width=440,height=210)

text2 = Text(frame2,font="Roboto 16",bg="white",relief=GROOVE,wrap=WORD)
text2.place(x=0,y=0,width=430,height=200)

scrollbar2=Scrollbar(frame2,command=text2.yview)
scrollbar2.pack(side="right",fill="y")
text2.configure(yscrollcommand=scrollbar2.set)

translate_btn=Button(root,text="Translate",font="Roboto 15 bold",activebackground="purple",cursor="hand2",bd=5, bg="red",fg="white",command=translate_now)

translate_btn.place(x=480,y=250)

label_change()

root.mainloop()
