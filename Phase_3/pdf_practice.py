from pypdf import PdfReader

reader = PdfReader("sample.pdf")

print("Total Pages:", len(reader.pages))

# first_page = reader.pages[0]

# text = first_page.extract_text()

# print(text or "No extractable text found.")

all_text = []

#TODO 1: Loop through all PDF pages
for page_number,page in enumerate(reader.pages, start=1):

    #TODO 2: Extract text from each page
    text = page.extract_text() or ""

    #TODO 3: Print the page number and text
    print(f"\n---Page {page_number}---")
    print(text if text else "No extracted text found.")

    #TODO 4: Append extracted text to all_text
    all_text.append(text)

#TODO 5: Combine all page texts into one string
combined_text = "\n".join(all_text)

#TODO 6: Print total characters extracted
total_characters = sum(len(text) for text in all_text)
print("Total Characters Extracted:", total_characters)
print("Combined Text Characters:", len(combined_text))


# TODO 1: Create extracted_text.txt using write mode
with open("extracted_text.txt", "w", encoding="utf-8") as file:

    # TODO 2: Write combined_text into the file
    file.write(combined_text)

# TODO 3: Print a success message
print("Text extraction and saving completed successfully!")

# TODO 4: Open extracted_text.txt in read mode
with open("extracted_text.txt", "r", encoding="utf-8") as file:

    # TODO 5: Read the contents into saved_text
    saved_text = file.read()

# TODO 6: Print the number of characters in saved_text
print("Total number of characters in saved_text:", len(saved_text))

# Text integrity verification
assert saved_text == combined_text, "Saved text does not match!"

print("Text integrity verified successfully!")