from PIL import Image, ImageDraw, ImageFont

def create_meme(image_path, top_text, bottom_text, output_path):
    # Load image
    img = Image.open(image_path)
    draw = ImageDraw.Draw(img)
    width, height = img.size

    # Load font (use impact or fallback to default)
    font_size = int(height / 10)
    try:
        font = ImageFont.truetype("impact.ttf", font_size)
    except:
        font = ImageFont.load_default()

    # Helper function to draw centered text with outline
    def draw_centered_text(text, y):
        text = text.upper()
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (width - text_width) / 2
        draw.text((x, y), text, font=font, fill="white", stroke_width=2, stroke_fill="black")


    # Draw top and bottom text
    draw_centered_text(top_text, 10)
    draw_centered_text(bottom_text, height - font_size - 10)

    # Save the meme
    img.save(output_path)
    print(f"Meme saved to {output_path}")

# Example use
if __name__ == "__main__":
    create_meme("fun_cat.jpg", "When You Code", "And It Works", "output_meme.jpg")
