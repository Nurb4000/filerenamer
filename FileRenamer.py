import os
import tkinter as tk
from tkinter import filedialog

def search_replace_in_filenames(folder_path, search_string, replace_string):
    for filename in [f for f in os.listdir(folder_path) if not f.startswith('.')]:
        new_name = filename.replace(search_string, replace_string)
        if new_name != filename:
            os.rename(os.path.join(folder_path, filename), os.path.join(folder_path, new_name))

def browse_folder():
    folder_selected = filedialog.askdirectory()
    folder_path_entry.delete(0, tk.END)
    folder_path_entry.insert(0, folder_selected)

def perform_search_replace():
    folder_path = folder_path_entry.get()
    search_string = search_string_entry.get()
    replace_string = replace_string_entry.get()
    if folder_path and search_string:
        search_replace_in_filenames(folder_path, search_string, replace_string)
        result_label.config(text="Search and Replace Completed")

root = tk.Tk()
root.title("File Name Search & Replace")

tk.Label(root, text="Folder Path:").grid(row=0, column=0)
folder_path_entry = tk.Entry(root, width=50)
folder_path_entry.grid(row=0, column=1)
browse_button = tk.Button(root, text="Browse", command=browse_folder)
browse_button.grid(row=0, column=2)

tk.Label(root, text="Search String:").grid(row=1, column=0)
search_string_entry = tk.Entry(root, width=50)
search_string_entry.grid(row=1, column=1)

tk.Label(root, text="Replace String:").grid(row=2, column=0)
replace_string_entry = tk.Entry(root, width=50)
replace_string_entry.grid(row=2, column=1)

perform_button = tk.Button(root, text="Perform Search & Replace", command=perform_search_replace)
perform_button.grid(row=3, column=0, columnspan=3)

result_label = tk.Label(root, text="")
result_label.grid(row=4, column=0, columnspan=3)

root.mainloop()