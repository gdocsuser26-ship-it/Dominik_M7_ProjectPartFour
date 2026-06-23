import tkinter as gui                                                                         #imports the nesecceary      Library for GUI as gui
from tkinter import ttk                                                                       #                            theme widgets 
from tkinter import messagebox                                                                #                            message boxes


def add_to_cart():                                                                           #function to add item to the cart
    item = item_entry.get()                                                                  #item takes the strings from the user entry
    quantity = quantity_entry.get()
    category = category_var.get()                                                            #category takes the value from radio button

    if item and quantity:                                                                    # if there are any entries in item and quantity
        try:
            quantity_number = int(quantity)                                                  #tries to pull integer from quantity
            if quantity_number <= 0:                                                         # checks if qty is acceptable
                messagebox.showerror("Invalid Quantity", "Quantity must be greater than 0.")  
                return

            cart_listbox.insert(gui.END, f"{quantity_number} x {item} ({category})")         # adds the item to the bottom of the Listbox widget "cart_listbox"
            item_entry.delete(0, gui.END)                                                    # clears  Enter item box
            quantity_entry.delete(0, gui.END)                                                # clears Quantity box
            update_total()                                                                  # executes update_total function

        except ValueError:                                                                   # handles the non integer quantity
            messagebox.showerror("Invalid Quantity", "Please enter a whole number for quantity.")


def clear_cart():                           
    cart_listbox.delete(0, gui.END)                                                         # delets the items in cart_lisbox from 0 to the last one
    update_total()                                                                           # recalculates the total


def update_total():                         # 
    total_items = 0

    for entry in cart_listbox.get(0, gui.END):                                               # entry takes value of every item in the cart_listbox from 0 to the last
        quantity = int(entry.split(" x ")[0])                                                # splits item string using "x" as delimiter, quantity takes value of the first(0) element in string
        total_items += quantity                                                             # keep runing total of quantities as the loop progresses 

    total_label.config(text=f"Total Items: {total_items}")                                  # changes the text displayed by total_label
    progress["value"] = total_items                                                         # changes the value displayed by the progress


def about():
    messagebox.showinfo("About", "Nosh & Nibbles Grocery Store Application v1.0")           # creates showinfo popup window with title "About" and content "Nosh  ....."


def new_order():                                                                            
    clear_cart()                                                                           # clears the cart
    item_entry.focus()                                                                     # places cursor in item_entry


root = gui.Tk()                                                                             # creates the main window 
root.title("Nosh & Nibbles Grocery Store")

menubar = gui.Menu(root)                                                                   # creates Menu widget named menubar in main window
root.config(menu=menubar)                                                                  # places menubar as menu for the main window

file_menu = gui.Menu(menubar, tearoff=0)                                                   # creates Menu widget file_menu in menubar, and keeps it attached
file_menu.add_command(label="New Order", command=new_order)                                # adds an option in file_menu named "New Order" linked to the new_order function
file_menu.add_command(label="Clear Cart", command=clear_cart)
file_menu.add_separator()                                                                 # adds a separator line 
file_menu.add_command(label="Exit", command=root.quit)                                    # adds "Exit" to close the main window
menubar.add_cascade(label="File", menu=file_menu)                                         # displays file_menu as "File" in menubar

help_menu = gui.Menu(menubar, tearoff=0)
help_menu.add_command(label="About", command=about)
menubar.add_cascade(label="Help", menu=help_menu)

content = ttk.Frame(root, padding=(10, 10, 10, 10))                                     # creates the Frame widget named "content" with 10 pixels inside margin around the edges
content.grid(column=0, row=0, sticky=(gui.W, gui.E, gui.N, gui.S))                      # places content in first column and first row and stretches it to all four window borders

root.columnconfigure(0, weight=1)                                                       # enables "content" to change size when the window changes size
root.rowconfigure(0, weight=1)

content.columnconfigure(0, weight=1)                                                   # enables the columns in "content" to change size at equal rate 
content.columnconfigure(1, weight=1)
content.columnconfigure(2, weight=1)

item_label = ttk.Label(content, text="Enter Item:")                                    # creates label displaying "Enter Item:" inside "content"
item_label.grid(column=0, row=0, padx=5, pady=5, sticky=gui.W)                         # places the label in first row, first column with 5 pixel "padding" and attaches it to the left side off the cell

item_entry = ttk.Entry(content, width=20)                                             # creaes entry box inside "content" to the right of "Enter Item" label and allows to stretch left to right
item_entry.grid(column=1, row=0, padx=5, pady=5, sticky=(gui.W, gui.E))

quantity_label = ttk.Label(content, text="Quantity:")
quantity_label.grid(column=0, row=1, padx=5, pady=5, sticky=gui.W)

quantity_entry = ttk.Entry(content, width=20)
quantity_entry.grid(column=1, row=1, padx=5, pady=5, sticky=(gui.W, gui.E))

category_var = gui.StringVar(value="Fruits")                                        # creates string variable "category_var" with value "Fruits"

category_label = ttk.Label(content, text="Category:")
category_label.grid(column=0, row=2, padx=5, pady=5, sticky=gui.W)

fruits_radio = ttk.Radiobutton(content, text="Fruits", variable=category_var, value="Fruits")   # creates the radio button "Fruits" that change the value of "category_var" to "Fruits"
fruits_radio.grid(column=1, row=2, padx=5, pady=5, sticky=gui.W)                                # places it to the right of "Category" label

vegetables_radio = ttk.Radiobutton(content, text="Vegetables", variable=category_var, value="Vegetables")    # radio button "Vegetables" that sets "category_var" to "Vegetables"
vegetables_radio.grid(column=1, row=3, padx=5, pady=5, sticky=gui.W)

dairy_radio = ttk.Radiobutton(content, text="Dairy", variable=category_var, value="Dairy")
dairy_radio.grid(column=1, row=4, padx=5, pady=5, sticky=gui.W)

add_button = ttk.Button(content, text="Add to Cart", command=add_to_cart)                                   # creates the button "Add to Cart" linked to the function "add_to_cart"
add_button.grid(column=2, row=0, rowspan=2, padx=5, pady=5, sticky=(gui.N, gui.S, gui.E, gui.W))

clear_button = ttk.Button(content, text="Clear Cart", command=clear_cart)
clear_button.grid(column=2, row=5, padx=5, pady=5, sticky=(gui.N, gui.S, gui.E, gui.W))

cart_label = ttk.Label(content, text="Cart:")
cart_label.grid(column=0, row=5, padx=5, pady=5, sticky=gui.W)

cart_listbox = gui.Listbox(content, height=10)                                                                   # creates Listbox widget cart_listbox to display content of the shoping cart
cart_listbox.grid(column=0, row=6, columnspan=3, padx=5, pady=5, sticky=(gui.W, gui.E))

total_label = ttk.Label(content, text="Total Items: 0")                                                         # creates the Label widget displaying total items in the cart_list
total_label.grid(column=0, row=7, columnspan=2, padx=5, pady=5, sticky=gui.W)

progress = ttk.Progressbar(content, orient="horizontal", length=200, mode="determinate", maximum=100)           # creates Progressbar widget progress 0-100
progress.grid(column=2, row=7, padx=5, pady=5, sticky=(gui.W, gui.E))

item_entry.focus()                                                                                              # puts the cursor in "item_entry" entry box

root.mainloop()                                                                                                 # program keep runing and waiting for user input until the "quit" command