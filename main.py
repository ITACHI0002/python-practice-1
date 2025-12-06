import os

filepath = input("Enter the path where the file is to be created: ").strip()
filename = input("Enter the file name: ").strip()

storefilepath = os.path.join(filepath, filename)

c1 = int(input("1) Read File \n 2) Write on New File \n 3) Write on existing file \n"))



def write():
    data = input()
    try:
        with open(storefilepath, 'w') as f1: 
            f1.write(data)
            print("File written successfully")
    except Exception as e:
        print(f"Error writing {e}")


def append():
    data = input()
    try:
        with open(storefilepath, 'a') as f1: 
            f1.write("\n"+ data)
            print("File appended successfully")
    except FileNotFoundError:
        print("File doesn't exist")
    except Exception as e:
        print(f"Error appending {e}")


def read():
    try:
        with open(storefilepath, 'r') as f1:
            data = f1.read()
            print(data)
    except FileNotFoundError:
        print("Error: File doesn't exist")
    except Exception as e:
        print(f"Error reading file {e}")





if(c1 == 1):
    read()
elif(c1==2):
    write()
elif(c1==3):
    append()
else:
    print("Invalid choice")


