from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.units import cm
from pypinyin import pinyin, Style
import shutil

def create_pinyin_pdf(output_filename="pinyin.pdf"):
    c = canvas.Canvas(output_filename, pagesize=A4)
    width, height = A4

    # Fetching Chinese text
    with open("text.txt") as f:
        text = f.read()
    
    # Register fonts
    try:
        pdfmetrics.registerFont(TTFont('NotoSans', '../font/NotoSansSC-Regular.ttf'))
        chinese_font = 'NotoSans'
    except:
        print("There is no font available")
        return
    
    # Starting position
    margin = 1.5
    x, y = margin*cm, height - margin*cm
    cell_width = 1.2*cm
    cell_height = 1.2*cm
    
    for char in text:
        if char == '\n':
            continue
        char = char.strip()

        if char.isspace():
            x += cell_width
            continue
            
        # Check if we need new line or new page
        if x + cell_width > width - margin*cm:
            x = margin*cm
            y -= margin*cm
            if y < margin*cm:
                c.showPage()
                y = height - margin*cm
        
        
        # Get Pinyin
        pinyin_result = pinyin(char, style=Style.TONE)
        char_pinyin = pinyin_result[0][0] if pinyin_result else ''
        
        # Draw light border around cell
        c.setStrokeColorRGB(0.9, 0.9, 0.9)
        c.rect(x, y, cell_width, cell_height, stroke=1, fill=0)

        # Draw Pinyin (top part of cell)
        c.setFont(chinese_font, 9)
        c.setFillColorRGB(0.1, 0.1, 0.8)  # Dark blue for pinyin
        pinyin_width = c.stringWidth(char_pinyin)
        c.drawString(x + (cell_width - pinyin_width)/2, y + cell_height - 0.4*cm, char_pinyin)

        # Draw Chinese character (bottom part of cell)
        c.setFont(chinese_font, 14)
        c.setFillColorRGB(0, 0, 0)  # Black for characters
        char_width = c.stringWidth(char)
        c.drawString(x + (cell_width - char_width)/2, y + 0.2*cm, char)
    
        
        x += cell_width
    
    c.save()
    print(f"PDF created.")
    shutil.move(output_filename, "../output/")
    

# Example usage
filename = input('Output filename: ')
create_pinyin_pdf(f'{filename}.pdf')