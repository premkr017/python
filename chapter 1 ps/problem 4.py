import os

# Specify the directory path
directory_path = '/iti mark sheet'

# Get the list of all files and directories in the specified directory
contents = os.listdir(directory_path)

# Print the contents
print(f"Contents of '{directory_path}':")
for item in contents:
    print(item)
