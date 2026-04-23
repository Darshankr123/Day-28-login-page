import tkinter
from tkinter import Tk, Canvas, PhotoImage, image_names, Label, Entry,END
from tkinter import messagebox
# ---------------------------- PASSWORD GENERATOR ------------------------------- #

#Password Generator Project
import random
def generate_password():

    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_letters = [random.choice(letters) for _ in range(nr_letters)]
    password_symbols = [random.choice(symbols) for _ in range(nr_symbols)]
    password_numbers = [random.choice(numbers) for _ in range(nr_numbers)]

    password_list = password_letters + password_symbols + password_numbers

    random.shuffle(password_list)

    password = "".join(password_list)

    print(f"Your password is: {password}")
    password_input.insert(0,password)

# ---------------------------- SAVE PASSWORD ------------------------------- #

def save_data():
    website_name = website_input.get()
    email = email_input.get()
    password = password_input.get()

    if website_name == "" or password == "":
        messagebox.askokcancel(title="OOPS",message="Please don't leave any fields empty!")

    else:

        is_ok = messagebox.askokcancel(title=website_name,
                               message=f"These are the details entered:\nEmail : {email}\n"
                                       f"\nPassword : {password}\n is it ok to save?")

        if is_ok:
            with open("saved_user_data.txt","a") as file:
                file.write(f"""
                website name : {website_name},
                email : {email},
                password : {password}\n
                """)
            website_input.delete(0, END)
            password_input.delete(0, END)
# ---------------------------- UI SETUP ------------------------------- #



window = Tk()
window.title("Password Manager")
window.config(padx=50,pady=20)

canvas = Canvas(width=200,height=200)
password_img =PhotoImage(file="logo.png")
canvas.create_image(100,100,image=password_img)
# canvas.create_image(102,112,image=tomato_img)
canvas.grid(column=1,row=0)

# labels
website_label = Label(text="Website:")
website_label.grid(column=0,row=1)
email_label = Label(text="Email/Username:")
email_label.grid(column=0,row=2)
password_label = Label(text="Password")
password_label.grid(column=0,row=3)

# Entries
website_input = Entry(width=35)
website_input.grid(column=1,row=1,columnspan=2)
website_input.focus()
email_input = Entry(width=35)
email_input.grid(column=1,row=2,columnspan=2)
email_input.insert(0,"angela@gmail.com")
password_input = Entry(width=21)
password_input.grid(column=1,row=3)

generate_password_button = tkinter.Button(text="Generate OTP")
generate_password_button.grid(column=2,row=3)

add_button = tkinter.Button(text="Add",width=36,command=save_data)
add_button.grid(column=1,row=4,columnspan=2)



window.mainloop()