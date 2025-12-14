#calculating square root
from tkinter import *

#making a window
window = Tk()
window.title("Square Root Calculator")
window.geometry("400x400")

#adding labels for 2 numbers from user
label1 = Label(window, text="Enter first number : ", bg="blue", fg="white", width=20)
label2 = Label(window, text="Enter second number : ", bg="red", fg="white", width=20)

#two entry widgets to take input from user
Entry1 = Entry(window) 
Entry2 = Entry(window)

#adding a button that will calculate the product
def calculate_product():
    try:
        num1 = float(Entry1.get())
        num2 = float(Entry2.get())
        product = num1 * num2
        textbox.insert(END, str(product))
    except ValueError:
        textbox.insert(END, "Please enter valid numbers")

#adding a text box to display the result
textbox = Text(bg="lightgreen", fg="black")

#button for calcuating product
button = Button(text="Calculate Product", command=calculate_product, height=1, bg="#1261A0", fg="black")

#placing all hte widgets on the window
label1.pack()
Entry1.pack()
label2.pack()
Entry2.pack()
button.pack()
textbox.pack()

window.mainloop()