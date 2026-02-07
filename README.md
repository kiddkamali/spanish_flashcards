# Spanish Flashcards!
This is a simple flashcard app I made for relearning the top 500 most frequently used Spanish words!


![alt text](images/readme_image.png)

## How It's Made:

**Tech used:** Python

The word data is from here: https://github.com/hermitdave/FrequencyWords

This was a simple project I made because I am going to Cuba in a few months and wanted to relearn the most common Spanish words. I used a Google Sheet to translate all the words and make a 2-column csv out of them, then made a pandas DataFrame out of the data. Tkinter was used for GUI.

Each flashcard selects a word from the DF and flips to its translation after three seconds. If the red button is clicked, then the program moves on to the next word. If the green button is clicked, then the current word is removed from DF and saved to a csv of words to learn, so subsequent uses of this program will have a list of words that ommits the ones you learned previously.

Largely wanted to do this as a refresher for pandas and tkinter. I've been wanting to get back into solo projects, so I thought this would be a nice starting point.

## Lessons Learned:

I learned how tkinter's window.after() function worked, and got a solid refresher for pandas and tkinter.
