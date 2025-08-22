import tkinter #the graphical interface library

button_values = [
    ["AC", "+/-", "%", "+"],
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "−", "＋", "="]
top_symbols = ["AC", "+/-", "%"]

row_count = len(button_values) #5
column_count = len(button_values[0]) #4

color_Granite_Gray = "#5F6368"
color_Old_Silver = "#80868B"
color_Arsenic = "#3C4043"
color_gray = "#666B72"
#windows setup
window = tkinter.Tk() #create the window
window.title("Calculator") #title of the window
window.resizable(False,False) #disable resizing

frame = tkinter.Frame(window) 
label = tkinter.Label(frame, text="0", bg=color_Arsenic, fg=color_Old_Silver, font=("Arial", 45), foreground=color_Old_Silver, anchor="e")

label.grid(row=0, column=0, columnspan=column_count, sticky="we")#we means west east

for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]
        button = tkinter.Button(frame, text=button_values[row][column], font=("Arial", 30), width=column_count-1, height=1, command=lambda value=value: button_clicked(value))
        button.grid(row=row+1,column=column)  
frame.pack()

def button_clicked(value):
    label.config(text=value)  # Update the label text with the button value

window.mainloop()
