from pathlib import Path
import pandas as pd

source = Path("pilot_dataset/source")

objects = pd.read_csv(source / "metadata_objects.csv")
backgrounds = pd.read_csv(source / "metadata_backgrounds.csv")
manifest = pd.read_csv(source / "manifest.csv")

# Select five objects and five backgrounds
objects = objects.sample(n=5, random_state=42)
backgrounds = backgrounds.sample(n=5, random_state=42)

# Identify required image IDs
image_ids = {
    Path(name).stem for name in objects["image_name"]
} | set(backgrounds["image_id"])

# Keep only the corresponding manifest entries
manifest = manifest[
    manifest["source_name"].map(
        lambda name: Path(name).stem in image_ids
    )
]

# Save filtered metadata and manifest
objects.to_csv(source / "metadata_objects.csv", index=False)
backgrounds.to_csv(source / "metadata_backgrounds.csv", index=False)
manifest.to_csv(source / "manifest.csv", index=False)

print("Selected objects:")
print(objects["class_label"])

print("\nSelected backgrounds:")
print(backgrounds["class_label"])

print("\nRequired files:", len(manifest))