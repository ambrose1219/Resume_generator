import os

# read the full content of a file
def read_file(folder_path: str, file_name: str) -> str:
    full_path = os.path.join(folder_path, file_name)
    with open(full_path, "r") as f:
        content = f.read()
    return content

# read all .txt files in a folder and return a dictionary with filename as key and content as value
def read_data(folder_path: str) -> dict:
    data = {}
    file_list = os.listdir(folder_path)
    for file in file_list:
        if file.endswith(".txt"):
            data[file] = read_file(folder_path, file)
    return data