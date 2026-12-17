import sys

if len(sys.argv) < 3:
  print("Usage: python hex2bin.py <input.hex> <output.bin>")
  sys.exit(1)

try:
  with open(sys.argv[1]. "r") as f:
      hex_text = f.read()
  data = bytes.fromhex(hex_text)
except FileNotFoundError:
  print(f"Error: FIle '{sys.argv[1]}' not found.")
  sys.exit(1)
except ValueError:
  print("Error: Invalid hex characters in input file.")
  sys.exit(1)

with open(sys.argv[2], "wb") as f:
  f.write(data)

print(f"Wrote {len(data)} bytes to {sys.argv[2]}")
