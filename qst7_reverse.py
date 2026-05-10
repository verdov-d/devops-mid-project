def WriteReverse(input_file, output_file):
    try:
        with open(input_file, "r") as infile:
            content = infile.read()

        reversed_content = content[::-1]

        with open(output_file, "w") as outfile:
            outfile.write(reversed_content)

    except:
        print("Error reversing file")