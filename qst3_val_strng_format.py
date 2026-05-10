def ValidateStringFormat(input_string):
    # max 9 digits
    try:
        if len(input_string) != 9:
            return False

        # 3 uppercase
        for i in range(3):
            if not ('A' <= input_string[i] <= 'Z'):
                return False

        # 4 digits
        for i in range(3, 7):
            if not ('0' <= input_string[i] <= '9'):
                return False

        # 2 lowercase
        for i in range(7, 9):
            if not ('a' <= input_string[i] <= 'z'):
                return False

        return True

    except:
        print("Error")
        return False