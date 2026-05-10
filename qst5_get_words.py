def GetWordsFromFile(file_name):
    try:
        unique_words = set()

        with open(file_name, "r") as file:
            content = file.read()

            cleaned_text = ""
            for char in content:
                if char.isalnum() or char.isspace():
                    cleaned_text += char
                else:
                    cleaned_text += " "

            words = cleaned_text.split()

            for word in words:
                unique_words.add(word.lower())

        return list(unique_words)

    except:
        print("Error reading file")
        return []