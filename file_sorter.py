import os ,shutil 

path = r"C:/Users/lenovo/Downloads/New folder/" 

# Get all files in the directory
file_names = os.listdir(path)


# Create folders if they don't already exist
folder_names = ['word files','image files','csv files']
for folder in range(0,3):
    if not os.path.exists(path + folder_names[folder]):
        print(path + folder_names[folder])
        os.makedirs(path + folder_names[folder])


# Move files into their respective folders
for file in file_names:
    if file.endswith(".csv") and not os.path.exists(path + "csv files/" + file):
        shutil.move(path + file, path + "csv files/" + file)
    elif file.endswith((".png", ".jpg", ".jpeg")) and not os.path.exists(path + "image files/" + file):
        shutil.move(path + file, path + "image files/" + file)
    elif file.endswith(".docx") and not os.path.exists(path + "word files/" + file):
        shutil.move(path + file, path + "word files/" + file)