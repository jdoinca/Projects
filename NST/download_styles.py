"""Download a starter set of public-domain artworks into images/style/."""

import os
import urllib.request
import urllib.error

STYLE_DIR = os.path.join(os.path.dirname(__file__), "images", "style")

# Public-domain artworks from Wikimedia Commons
ARTWORKS = [
    (
        "starry_night.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/thumb/e/ea/Van_Gogh_-_Starry_Night_-_Google_Art_Project.jpg/1280px-Van_Gogh_-_Starry_Night_-_Google_Art_Project.jpg",
        "Van Gogh — The Starry Night (1889)",
    ),
    (
        "great_wave.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a5/Tsunami_by_hokusai_19th_century.jpg/1280px-Tsunami_by_hokusai_19th_century.jpg",
        "Hokusai — The Great Wave off Kanagawa (c. 1831)",
    ),
    (
        "water_lilies.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/thumb/a/aa/Claude_Monet_-_Water_Lilies_-_1906%2C_Ryerson.jpg/1280px-Claude_Monet_-_Water_Lilies_-_1906%2C_Ryerson.jpg",
        "Monet — Water Lilies (1906)",
    ),
    (
        "the_scream.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c5/Edvard_Munch%2C_1893%2C_The_Scream%2C_oil%2C_tempera_and_pastel_on_cardboard%2C_91_x_73_cm%2C_National_Gallery_of_Norway.jpg/800px-Edvard_Munch%2C_1893%2C_The_Scream%2C_oil%2C_tempera_and_pastel_on_cardboard%2C_91_x_73_cm%2C_National_Gallery_of_Norway.jpg",
        "Munch — The Scream (1893)",
    ),
    (
        "the_kiss.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/thumb/4/40/The_Kiss_-_Gustav_Klimt_-_Google_Cultural_Institute.jpg/1280px-The_Kiss_-_Gustav_Klimt_-_Google_Cultural_Institute.jpg",
        "Klimt — The Kiss (1907–08)",
    ),
    (
        "composition_viii.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/4/47/Vassily_Kandinsky%2C_1923_-_Composition_8%2C_huile_sur_toile%2C_140_cm_x_201_cm%2C_Mus%C3%A9e_Guggenheim%2C_New_York.jpg",
        "Kandinsky — Composition VIII (1923)",
    ),
]


def download(filename: str, url: str, label: str) -> bool:
    dest = os.path.join(STYLE_DIR, filename)
    if os.path.exists(dest):
        print(f"  [skip]  {label}  (already downloaded)")
        return True
    print(f"  [fetch] {label} ...", end=" ", flush=True)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as resp, open(dest, "wb") as f:
            f.write(resp.read())
        print("done")
        return True
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code}")
        return False
    except Exception as e:
        print(f"failed ({e})")
        return False


if __name__ == "__main__":
    os.makedirs(STYLE_DIR, exist_ok=True)
    print(f"Downloading style images to: {STYLE_DIR}\n")
    ok = sum(download(fn, url, label) for fn, url, label in ARTWORKS)
    print(f"\n{ok}/{len(ARTWORKS)} images ready.")
