from email.policy import default
import tkinter as tk
from tkinter.filedialog import askopenfilename, asksaveasfilename


def saving_file():
    file_location = asksaveasfilename(
        defaultextension="txt",
        filetypes=[("Text Files", "*.txt"), ("All files", "*.*")])
    if not file_location:
        return
    with open(file_location, "w") as file_output:
        text = text_edit.get(1.0, tk.END)
        file_output.write(text)
    root.title(f"My Own Notepad - {file_location}")


def opening_file():
    file_location = askopenfilename(
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
    if not file_location:
        return
    text_edit.delete(1.0, tk.END)
    with open(file_location, "r") as file_input:
        text = file_input.read()
        text_edit.insert(tk.END, text)
    root.title(f"My Own Notepad - {file_location}")


root = tk.Tk()  # variable representing app
root.title("My Own Notepad")  # title of the app
root.rowconfigure(0, minsize=800)  # row size of app(height)
root.columnconfigure(1, minsize=800)  # coloumn size of the app(width)

text_edit = tk.Text(root)
text_edit.grid(row=0, column=1, sticky='nsew')

frame_button = tk.Frame(root, relief=tk.RAISED, bd=3)  # for buttons
frame_button.grid(row=0, column=0, sticky='ns')

# button for opening file
button_open = tk.Button(frame_button, text="Open File", command=opening_file)
button_open.grid(row=0, column=0, padx=5, pady=5)

# button for saving file
button_save = tk.Button(frame_button, text="Save File", command=saving_file)
button_save.grid(row=3, column=0, padx=5)


root.mainloop()  # written last in the program
