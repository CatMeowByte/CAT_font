source_path = "CAT.psfu.txt"
target_path = "CAT.psfu"

data = bytearray()
with open(source_path, encoding="utf-8") as file:
 for line in file:
  tokens = line.split("#", 1)[0].split()
  data.extend(int(token, 16) for token in tokens)

with open(target_path, "wb") as file:
 file.write(data)
