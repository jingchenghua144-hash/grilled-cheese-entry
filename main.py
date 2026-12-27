import os

# One-line entry: the perfect grilled cheese sandwich.
LINE = "Butter two sourdough slices outside, layer 60g sharp cheddar and 30g mozzarella inside, cook on medium-low 3 min per side pressing gently until deep golden and fully melted."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
