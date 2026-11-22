from PIL import Image

README_PATH = "README.md"
IMAGE_PATH = "CAT_font.png"
GLYPH_WIDTH = 4
GLYPH_HEIGHT = 8
GRID_COLS = 16
GRID_ROWS = 8

def read_grid(path):
 in_block = False
 grid = []
 with open(path, encoding="utf-8") as file:
  for line in file.read().splitlines():
   if line.startswith("```"):
    in_block = not in_block
    continue
   if in_block:
    grid.append(line)
 return grid

def pixel_is_black_opaque(pixel):
 r, g, b, a = pixel
 return a > 128 and r < 128 and g < 128 and b < 128

def extract_glyph(image, col, row):
 x0 = col * GLYPH_WIDTH
 y0 = row * GLYPH_HEIGHT
 out = []
 for y in range(GLYPH_HEIGHT):
  bits = 0
  for x in range(GLYPH_WIDTH):
   if pixel_is_black_opaque(image.getpixel((x0 + x, y0 + y))):
    bits |= 1 << (GLYPH_WIDTH - 1 - x)
  out.append(bits << (8 - GLYPH_WIDTH))
 return out

def main():
 grid = read_grid(README_PATH)
 image = Image.open(IMAGE_PATH).convert("RGBA")
 for row in range(GRID_ROWS):
  for col in range(GRID_COLS):
   char = grid[row][col]
   glyph = extract_glyph(image, col, row)
   hex_text = " ".join(f"0x{b:02X}" for b in glyph)
   print(f"{hex_text} # U+{ord(char):04X} {char}")
 mapping = []
 for row in grid:
  for char in row:
   mapping.append(0xFE)
   mapping.extend(char.encode("utf-8"))
   mapping.append(0xFF)
 print(" ".join(f"0x{b:02X}" for b in mapping))

if __name__ == "__main__":
 main()
