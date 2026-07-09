import easyocr

# -------------------------------
# Load EasyOCR Model (Only Once)
# -------------------------------
reader = easyocr.Reader(['en'], gpu=False)


def extract_text(image):
    """
    Extract text from an image using EasyOCR.

    Parameters:
        image (numpy.ndarray): Image converted to NumPy array.

    Returns:
        str: Extracted text.
    """

    try:
        # Read text from image
        results = reader.readtext(image)

        extracted_text = ""

        # Combine detected text
        for result in results:
            extracted_text += result[1] + "\n"

        return extracted_text.strip()

    except Exception as e:
        return f"OCR Error: {str(e)}"