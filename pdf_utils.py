import fitz  # PyMuPDF
from PIL import Image


def pdf_to_images(uploaded_pdf):
    """
    Convert uploaded PDF into a list of PIL Images.
    """

    images = []

    # Read PDF bytes
    pdf_bytes = uploaded_pdf.read()

    # Open PDF
    pdf_document = fitz.open(stream=pdf_bytes, filetype="pdf")

    # Convert each page to image
    for page_num in range(len(pdf_document)):

        page = pdf_document.load_page(page_num)

        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))

        img = Image.frombytes(
            "RGB",
            [pix.width, pix.height],
            pix.samples
        )

        images.append(img)

    pdf_document.close()

    return images