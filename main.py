from tkinter import *
import pandas as pd
import random

BACKGROUND_COLOR = "#B1DDC6"

# import words into data from and put them in format {'Spanish': 'hola', 'English': 'hello'}
try:
    data = pd.read_csv("data/words_to_learn.csv")
except FileNotFoundError:
    data = pd.read_csv("data/word_data_full.csv")
words = data.to_dict(orient="records")
current_card = {}

# function that selects a random word from data
def next_card():
    global current_card, flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(words)
    canvas.itemconfig(curr_card_img, image=card_front_img)
    canvas.itemconfig(card_title, text="Spanish", fill="black")
    canvas.itemconfig(card_word, text=current_card['Spanish'], fill="black")
    flip_timer = window.after(3000, func=flip_card)

# after 3 seconds of displaying the Spanish word, flip to english side
def flip_card():
    canvas.itemconfig(curr_card_img, image=card_back_img)
    canvas.itemconfig(card_title, text="English", fill="white")
    canvas.itemconfig(card_word, text=current_card['English'], fill="white") 

# function that removes a word from the df of words to learn
def word_known():
    words.remove(current_card)
    new_data = pd.DataFrame(words)
    new_data.to_csv("data/words_to_learn.csv", index=False)
    next_card()

# window
window = Tk()
window.title("Spanish Flashcard Practice")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

# flip after 3 seconds
flip_timer = window.after(3000, func=flip_card)

# canvas
canvas = Canvas(width=800, height=526)

# front of flashcard and background of canvas
card_front_img = PhotoImage(file="images/card_front.png")
curr_card_img = canvas.create_image(400, 263, image=card_front_img)
card_title = canvas.create_text(400, 150, text="Title", font=("Ariel", 40, "italic"))
card_word = canvas.create_text(400, 263, text="Word", font=("Ariel", 70, "bold"))
canvas.grid(row=0, column=0, columnspan=2)
canvas.config(bg=BACKGROUND_COLOR, highlightthickness=0)

# back of flashcard
card_back_img = PhotoImage(file="images/card_back.png")

# wrong and right buttons
wrong_image = PhotoImage(file="images/wrong.png")
wrong_button = Button(image=wrong_image, highlightthickness=0, command=next_card)
wrong_button.grid(row=1, column=0)

right_image = PhotoImage(file="images/right.png")
right_button = Button(image=right_image, highlightthickness=0, command=word_known)
right_button.grid(row=1, column=1)

# call function to initialize
next_card()
window.mainloop()