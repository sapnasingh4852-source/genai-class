# import pypdf
# import pytesseract
# import PIL


# print("pypdf version:", pypdf.__version__)
# print("pytesseract version:", pytesseract.__version__)
# print("PIL version:", PIL.__version__)

# print(dir(pypdf))
# print(dir(pytesseract))
# print(dir(PIL))


from pypdf import PdfReader
from PIL import Image

reader = PdfReader("/Users/samarkumar/Desktop/gen_ai/Sample.pdf/Academic_Guild_SRS_v2_Revised.pdf")

print(len(reader.pages))

for page in reader.pages:
    text = page.extract_text()
    print(text)