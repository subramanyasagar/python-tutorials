import json, os.path
import sys


def write_diary_entry(file_name:str) -> str:
    try:
        value = input("Write the content to append: ")
        data = read_diary_entry(file_name)
        data["entries"].append(value)
        print(data)
        file = open(file_name, 'w')
        json.dump(data,file)
    except FileNotFoundError:
        print("The File doesn't exists")        

def read_diary_entry(file_name:str) -> str:
    try:
        if os.path.isfile(file_name):
            file = open(file_name)
            x = json.load(file)
            return x    
        else:
            raise FileNotFoundError('Not Found')
    except FileNotFoundError:
        return "There is no file with such name"
    finally:
        if not file.closed:
            file.close()
            print("File is closed manually")

while True:
    choice = input('''Choose your options:
            1. Read File
            2. Write to File
            3. Exit: ''')
    if choice == '1':
        print(read_diary_entry(input("Enter the FileName: ")))
    if choice == '2':
        write_diary_entry(input("Enter the FileName: "))    
    if choice == '3':
        sys.exit(0)