import sys
from pdf2image import convert_from_path

def conversion(image_path):
    images = convert_from_path(image_path)
    for i in range(len(images)):
        images[i].save('page'+ str(i) +'.jpg', 'JPEG')

if __name__ == "__main__":
    image_path = sys.argv[1]
    conversion(image_path)