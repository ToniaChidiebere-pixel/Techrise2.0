import os   # Import the 'os' module, which allows us to work with files and folders

# Ask the user to enter the full path of the folder that contains the images
folder = input("Enter folder path: ")

# Loop through the files in the folder one by one
# 'os.listdir(folder)' lists all files and subfolders inside the folder
# 'sorted(...)' arranges them alphabetically
# 'enumerate(..., start=1)' gives each file a number starting from 1
for i, file in enumerate(sorted(os.listdir(folder)), start=1):

    # Convert the filename to lowercase using .lower()
    # Then check if it ends with '.jpg' (so only JPG images are renamed)
    if file.lower().endswith(".jpg"):

        # Create a new name for the image, such as IMG01.jpg, IMG02.jpg, etc.
        # f-string lets us insert 'i' inside the string
        # ':02' means always show at least 2 digits (01, 02, 03, ...)
        new_name = f"IMG{i:02}.jpg"

        # Use os.path.join() to safely build the full path of the old and new file names
        old_path = os.path.join(folder, file)       # The current full path of the image
        new_path = os.path.join(folder, new_name)   # The new full path (renamed image)

        # Rename the file from its old name to the new name
        os.rename(old_path, new_path)

# After the loop finishes, print this message to tell the user the task is done
print("Done renaming all images!")
