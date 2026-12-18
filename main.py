import os

LINE = "Day seven without water: I've started photosynthesizing out of spite and telling the cactus your secrets."

print(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE)
