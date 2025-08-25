import pytesseract
from PIL import Image
import spacy
import re
import argparse

def extract_text_from_image(image_path):
    """
    Extracts text from an image using pytesseract.
    """
    try:
        custom_config = r'--oem 3 --psm 6'
        text = pytesseract.image_to_string(Image.open(image_path), config=custom_config)
        return text
    except Exception as e:
        return f"Error extracting text from image: {e}"

def extract_name_and_age(text):
    """
    Extracts name and age from the given text using spaCy and regex.
    """
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(text)

    name = None
    age = None

    # Extract name using NER
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            name = ent.text
            break

    # Extract age using regex
    age_pattern = re.compile(r'\b(age|aged)\s*:?\s*(is)?\s*(\d{1,3})\b', re.IGNORECASE)
    age_match = age_pattern.search(text)
    if age_match:
        age = int(age_match.group(3))
    else:
        # A more general regex to find a 2-digit number that could be an age
        age_pattern = re.compile(r'\b(\d{1,2})\b')
        age_match = age_pattern.search(text)
        if age_match:
            age = int(age_match.group(1))

    return name, age

def main():
    """
    Main function to extract name and age from an image.
    """
    parser = argparse.ArgumentParser(description="Extract name and age from an image.")
    parser.add_argument("image_path", help="Path to the image file.")
    args = parser.parse_args()

    extracted_text = extract_text_from_image(args.image_path)
    if "Error" in extracted_text:
        print(extracted_text)
        return

    print("Extracted Text:")
    print("----------------")
    print(extracted_text)
    print("----------------\n")

    name, age = extract_name_and_age(extracted_text)

    print("Extracted Information:")
    if name:
        print(f"Name: {name}")
    else:
        print("Name not found.")

    if age:
        print(f"Age: {age}")
    else:
        print("Age not found.")

if __name__ == "__main__":
    main()
