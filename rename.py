import os

filepath = input("Enter the path of file to be renamed: ").strip()
filename = input("Enter the file name: ").strip()
newfilename = input("Enter the new file name: ").strip()

oldpath = os.path.join(filepath, filename)
newpath = os.path.join(filepath, newfilename)


try:
    os.rename(oldpath, newpath)
    print("Renamed successfully")
except Exception as e:
    print(f"Error occured: {e}")