
import os                     # Used for file and folder operations (like renaming)
import tkinter as tk           # Main library for building GUIs (Graphical User Interfaces)
from tkinter import filedialog, messagebox  # Tools from tkinter: for folder selection and popup messages

# Create the main tkinter window
root = tk.Tk()                 # Initializes the GUI system (every tkinter app needs this)
root.withdraw()                # Hides the main window, since we only want dialogs — not a blank GUI window

# Ask the user to select a folder
folder = filedialog.askdirectory(title="Select a folder with images")  
# This opens a file explorer window for the user to pick a folder
# The chosen folder path is stored in the variable folder

# Check if the user selected a folder
if folder:  
    # Loop through all files in the folder, numbering them starting from 1
    for i, file in enumerate(sorted(os.listdir(folder)), start=1):
        # Check if the file name ends with ".jpg" (case-insensitive)
        if file.lower().endswith(".jpg"):
            # Create the new file name using the pattern IMG01, IMG02, etc.
            new_name = f"IMG{i:02}.jpg"  # :02 ensures two digits (e.g., 01, 02, 03)
            
            # Get the full paths (old and new) for renaming
            old_path = os.path.join(folder, file)     # Combines folder path with current file name
            new_path = os.path.join(folder, new_name) # Combines folder path with new file name

            # Rename the file
            os.rename(old_path, new_path)

    # Show a success message when done
    messagebox.showinfo("Success", "✅ All images renamed successfully!")

else:
    # If no folder was selected (user cancelled), show a warning message
    messagebox.showwarning("Cancelled", "⚠ No folder selected.")

