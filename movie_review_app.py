
from tkinter import *
from tkinter.scrolledtext import *
from tkinter.messagebox import *
from sqlite3 import *

DB_NAME = "mr.db"

# Database setup
def db_setup():
    try:
        with connect(DB_NAME) as con:
            sql = """create table if not exists reviews(
                        id integer primary key autoincrement,
                        name text,
                        review text
                    )"""
            cursor = con.cursor()
            cursor.execute(sql)
            print("done")
    except Exception as e:
        print("issue", e)


db_setup()


# Main window
root = Tk()
root.title("Movie Review App")
root.geometry("750x800+300+20")
root.configure(bg="#EAF3F8")

f = ("Arial", 18)
fh = ("Arial", 28, "bold")

# Main frame
frame = Frame(root, bg="white", padx=35, pady=25)
frame.pack(fill="both", expand=True, padx=30, pady=25)
frame.columnconfigure(0, weight=1)


# Header
lab_header = Label(
    frame,
    text="Movie Review App",
    font=fh,
    bg="white",
    fg="#163A5F"
)
lab_header.grid(row=0, column=0, pady=15)


# Movie name
lab_name = Label(
    frame,
    text="Enter Movie Name",
    font=f,
    bg="white",
    fg="#34495E"
)
lab_name.grid(row=1, column=0, sticky="w", pady=(10, 5))

ent_name = Entry(
    frame,
    font=f,
    bg="#F1F6FA",
    relief="solid",
    bd=1
)
ent_name.grid(row=2, column=0, sticky="ew", pady=5)


# Review
lab_review = Label(
    frame,
    text="Write Your Review",
    font=f,
    bg="white",
    fg="#34495E"
)
lab_review.grid(row=3, column=0, sticky="w", pady=(15, 5))

st_review = ScrolledText(
    frame,
    font=("Arial", 15),
    width=40,
    height=5,
    bg="#F1F6FA",
    relief="solid",
    bd=1
)
st_review.grid(row=4, column=0, sticky="ew", pady=5)


# Display saved reviews
lab_saved = Label(
    frame,
    text="Saved Reviews",
    font=("Arial", 20, "bold"),
    bg="white",
    fg="#163A5F"
)
lab_saved.grid(row=6, column=0, sticky="w", pady=(20, 5))

st_show = ScrolledText(
    frame,
    font=("Arial", 14),
    width=40,
    height=9,
    bg="#F1F6FA",
    relief="solid",
    bd=1,
    wrap=WORD
)
st_show.grid(row=7, column=0, sticky="ew", pady=5)


# View reviews
def view():
    st_show.configure(state=NORMAL)
    st_show.delete("1.0", END)

    try:
        with connect(DB_NAME) as con:
            sql = "select name, review from reviews order by id desc"
            cursor = con.cursor()
            cursor.execute(sql)
            data = cursor.fetchall()

            if not data:
                st_show.insert(END, "No reviews yet.")
            else:
                for d in data:
                    info = "Movie Name: " + str(d[0])
                    info += "\nReview: " + str(d[1]).strip()
                    info += "\n" + "-" * 40 + "\n\n"
                    st_show.insert(END, info)

    except Exception as e:
        print("issue", e)

    st_show.configure(state=DISABLED)


# Save review
def save():
    name = ent_name.get().strip()
    review = st_review.get("1.0", END).strip()

    if name == "":
        showwarning("Warning", "Please enter movie name")
        ent_name.focus()
        return

    if review == "":
        showwarning("Warning", "Please write your review")
        st_review.focus()
        return

    try:
        with connect(DB_NAME) as con:
            sql = "insert into reviews(name, review) values(?, ?)"
            cursor = con.cursor()
            cursor.execute(sql, (name, review))

        showinfo("Success", "Thank you for your review!")

        ent_name.delete(0, END)
        st_review.delete("1.0", END)
        ent_name.focus()

        view()

    except Exception as e:
        showerror("Error", str(e))


# Submit button
btn_submit = Button(
    frame,
    text="Submit Review",
    font=f,
    command=save,
    bg="#2878B5",
    fg="white",
    activebackground="#163A5F",
    activeforeground="white",
    relief="flat",
    padx=20,
    pady=8,
    cursor="hand2"
)
btn_submit.grid(row=5, column=0, pady=15)


view()

root.mainloop()
