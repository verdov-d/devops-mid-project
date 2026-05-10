import os

def GetSumSize(file_list):
    try:
        total_size = 0

        for file_name in file_list:
            if os.path.exists(file_name):
                total_size += os.path.getsize(file_name)
            else:
                print("File not found")

        return total_size

    except:
        print("Error calculating total size")
        return 0