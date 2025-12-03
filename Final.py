import wx
import random

# Word list used for choosing a random secret word
WORDS = ["apple", "grape", "mango", "chair", "table",
         "spice", "flame", "crane", "sound", "light","about", "beach", "china", "daily", "early", "faith", "going", "happy", "ideal", "joint", "known",
         "large", "magic", "night", "ocean", "paint", "queen", "right", "sound", "table", "under", "value", "waste", "xenon", "yield", "zebra"]


# Game variables
secret_word = random.choice(WORDS)
attmpt_lef = 6
curr_attmpt = 0


# Function that runs when the Submit button is clicked
def on_sub(event):
    global attmpt_lef, curr_attmpt, secret_word

    guess = in_bx.GetValue().strip().lower()

    # Check if input is a 5-letter word
    if len(guess) != 5:
        wx.MessageBox("Enter a 5 letter word!", "Error")
        return

    # If no attempts left
    if attmpt_lef <= 0:
        wx.MessageBox(f"Out of attempts! The word was: {secret_word}", "Game Over")
        return

    # Build result (upper/lower/underscore)
    res_disp = ""
    cp_text = ""   # To show CP (Correct Position)

    for i in range(5):
        if guess[i] == secret_word[i]:
            res_disp += guess[i].upper()   # Correct letter & position
            cp_text += "CP "
        elif guess[i] in secret_word:
            res_disp += guess[i].lower()   # Correct letter but in wrong place
            cp_text += "__ "
        else:
            res_disp += "_"                # Letter not in word
            cp_text += "__ "

    # Display letters for the current attempt
    for i in range(5):
        word_grid[curr_attmpt][i].SetValue(res_disp[i])

    # Display CP indicator row
    cp_labels[curr_attmpt].SetLabel(cp_text)

    # Clear input box for next guess
    in_bx.Clear()

    # If guessed correctly
    if guess == secret_word:
        wx.MessageBox("Correct! You guessed the word!", "Success")
        return

    # Move to next attempt
    curr_attmpt += 1
    attmpt_lef -= 1

    # If attempts over
    if attmpt_lef == 0:
        wx.MessageBox(f"You are out of attempts! The word was: {secret_word}",
                      "Game Over")


#Setting up of Main Gui

app = wx.App()
frame = wx.Frame(None, title="Wordle", size=(500, 600))
panel = wx.Panel(frame)
main_bx = wx.BoxSizer(wx.VERTICAL)

# Title of the game
title = wx.StaticText(panel, label="WORDLE")
main_bx.Add(title, 0, wx.ALL | wx.ALIGN_CENTER, 10)

# Meaning of CP
meaning = wx.StaticText(panel, label="CP = Correct Position")
main_bx.Add(meaning, 0, wx.ALIGN_CENTER | wx.ALL, 5)


# Word grid
word_grid = []
cp_labels = []

grid_box = wx.BoxSizer(wx.VERTICAL)

for _ in range(6):
    row_box = wx.BoxSizer(wx.HORIZONTAL)
    row_cells = []

    for _ in range(5):
        cell = wx.TextCtrl(panel, size=(40, 40),
                           style=wx.TE_READONLY | wx.TE_CENTER)
        font = wx.Font(14, wx.FONTFAMILY_TELETYPE,
                       wx.FONTSTYLE_NORMAL,
                       wx.FONTWEIGHT_BOLD)
        cell.SetFont(font)
        row_cells.append(cell)
        row_box.Add(cell, 0, wx.ALL, 5)

    word_grid.append(row_cells)

    cp_label = wx.StaticText(panel, label="")
    cp_labels.append(cp_label)
    row_box.Add(cp_label, 0, wx.ALIGN_CENTER_VERTICAL | wx.LEFT, 15)

    grid_box.Add(row_box)

main_bx.Add(grid_box, 0, wx.ALIGN_CENTER | wx.ALL, 10)


# Input box for typing guess
in_bx = wx.TextCtrl(panel, size=(200, -1))
main_bx.Add(in_bx, 0, wx.ALL | wx.ALIGN_CENTER, 5)

# Submit button
submit_btn = wx.Button(panel, label="Submit Guess")
submit_btn.Bind(wx.EVT_BUTTON, on_sub)
main_bx.Add(submit_btn, 0, wx.ALL | wx.ALIGN_CENTER, 5)


panel.SetSizer(main_bx)
frame.Show()
app.MainLoop()
