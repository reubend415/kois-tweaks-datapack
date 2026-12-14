import json
from pathlib import Path

# Define colors
colors = [
    "red",
    "orange",
    "yellow",
    "lime",
    "green",
    "cyan",
    "light_blue",
    "blue",
    "magenta",
    "purple",
    "pink",
    "white",
    "light_gray",
    "gray",
    "black",
    "brown"
]

items_and_counts = {
    "cushion": 2,
    "carpet": 2
}

output_dir = Path("src/data/maple/recipe/stonecutting")
output_dir.mkdir(parents=True, exist_ok=True)

# Create recipes

for color in colors:
    for item, count in items_and_counts.items():
        recipe = {
            "type": "minecraft:stonecutting",
            "ingredient": f"minecraft:{color}_wool",
            "result": {
                "count": count,
                "id": f"minecraft:{color}_{item}",
            },
        }
        
        path = output_dir / f"{color}_{item}.json"
        path.write_text(json.dumps(recipe, indent=2) + "\n")

            