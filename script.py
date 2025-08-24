try:
    # Step 1: Read the contents of poem.txt
    with open("poem.txt", "r") as file:
        content = file.read()

    # Step 2: Count the number of words
    word_count = len(content.split())
    print(f"The file has {word_count} words")

    # Step 3: Convert all text to uppercase
    processed_text = content.upper()

    # Step 4: Write the processed text and word count to output.txt
    with open("output.txt", "w") as file:
        file.write("PROCESSED TEXT:\n")
        file.write(processed_text + "\n")
        file.write("\n")
        file.write(f"WORD COUNT: {word_count}\n")

    # Step 5: Print success message
    print("Success! The file 'output.txt' has been created with the processed text and word count.")

except FileNotFoundError:
    print("Error: 'poem.txt' not found. Please check the filename and try again.")
