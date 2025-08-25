from PIL import Image, ImageDraw, ImageFont

def create_image_with_text(text, file_path, size=(800, 200), bg_color='white', text_color='black'):
    """
    Creates an image with the given text.
    """
    img = Image.new('RGB', size, color=bg_color)
    d = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("arial.ttf", 40)
    except IOError:
        font = ImageFont.load_default()

    d.text((10,10), text, fill=text_color, font=font)
    img.save(file_path)

if __name__ == '__main__':
    text = "Name: John Smith. Age: 35"
    file_path = "test_image.png"
    create_image_with_text(text, file_path)
    print(f"Image saved to {file_path}")
