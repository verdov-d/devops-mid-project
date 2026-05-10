import os

def GetFileSize(file_name):
    try:
        size = os.path.getsize(file_name)
        return size
    except:
        print("Error: Could not get file size")

file_size = GetFileSize("treasure_game.txt")

print("The size of the file is:", file_size, "bytes")