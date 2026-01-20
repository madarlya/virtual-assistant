from tkinter import *
from PIL import Image, ImageTk
import action
import speech_to_text
import text_to_speech

root = Tk()
root.title("AI ASSISTANT")
root.geometry("550x675")
root.resizable(False, False)
root.config(bg="#6F8FAF")

def ask():
    try:
        user_val = speech_to_text.speech_to_text()
        bot_val = action.action(user_val)
        text.insert(END, f"user ----> {user_val}\n")
        if bot_val:
            text.insert(END, f"BOT <---- {bot_val}\n")
        if bot_val == "ok sir":
            root.after(1000, root.destroy) 
    except Exception as e:
        text.insert(END, f"Error: {str(e)}\n")

def delete():
    text.delete(1.0, END)

def send():
    user_text = entry.get()
    if user_text.strip():
        bot_val = action.action(user_text)
        text.insert(END, f"user ----> {user_text}\n")
        if bot_val:
            text.insert(END, f"BOT <---- {bot_val}\n")
        entry.delete(0, END)

# Frame
frame = LabelFrame(root, padx=100, pady=7, borderwidth=3, relief="raised")
frame.config(bg="#6F8FAF")
frame.grid(row=0, column=1, padx=55, pady=10)

# Text Label
text_label = Label(frame, text="AI ASSISTANT", font=("comic sans ms", 14, "bold"), 
                   bd=2, relief="solid", fg="#072038", bg="#6F8FAF")
text_label.grid(row=0, column=0, padx=20, pady=10)

# Image
try:
    img = Image.open("image/chat-bot.png")
    img = img.resize((250, 250), Image.LANCZOS)
    photo = ImageTk.PhotoImage(img)
    image_label = Label(frame, image=photo, bg="#6F8FAF")
    image_label.image = photo
    image_label.grid(row=1, column=0, pady=20)
except:
    # Fallback if image not found
    image_label = Label(frame, text="[AI Assistant Image]", bg="#6F8FAF")
    image_label.grid(row=1, column=0, pady=20)

# Text widget
text = Text(root, font=("Courier", 10, "bold"), bg="#215283", fg="white")
text.place(x=100, y=411, width=375, height=100)

# Scrollbar for text widget
scrollbar = Scrollbar(root)
scrollbar.place(x=475, y=411, height=100)
text.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=text.yview)

# Entry widget
entry = Entry(root, justify=CENTER, font=("Arial", 12))
entry.place(x=110, y=525, width=350, height=30)
entry.bind("<Return>", lambda event: send())  

# Buttons
Button1 = Button(root, text="ASK", bg="#356696", fg="white", pady=16, padx=40, 
                 borderwidth=3, relief=SOLID, command=ask, font=("Arial", 10, "bold"))
Button1.place(x=70, y=575)

Button2 = Button(root, text="SEND", bg="#356696", fg="white", pady=16, padx=40, 
                 borderwidth=3, relief=SOLID, command=send, font=("Arial", 10, "bold"))
Button2.place(x=400, y=575)

Button3 = Button(root, text="DELETE", bg="#356696", fg="white", pady=16, padx=40, 
                 borderwidth=3, relief=SOLID, command=delete, font=("Arial", 10, "bold"))
Button3.place(x=225, y=575)

root.mainloop()