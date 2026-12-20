import json
import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NOTEBOOK = ROOT / "energy_navigation.ipynb"
ASSETS = ROOT / "assets"

IMAGE_NAMES = {
    8: "minimum_energy_path",
    11: "path_comparison",
    13: "energy_comparison",
    17: "terrain_replanning",
    22: "terrain_sensitivity",
}

def main():
    notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    ASSETS.mkdir(exist_ok=True)

    for index, name in IMAGE_NAMES.items():
        cell = notebook["cells"][index]
        images = [
            output["data"]["image/png"]
            for output in cell.get("outputs", [])
            if "image/png" in output.get("data", {})
        ]

        if len(images) != 1:
            raise ValueError(
                f"Expected one image in cell {index}, found {len(images)}"
            )

        destination = ASSETS / f"{name}.png"
        destination.write_bytes(
            base64.b64decode("".join(images[0]))
        )

        print(f"Extracted: {destination.name}")

if __name__ == "__main__":
    main()
