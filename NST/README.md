# Neural Style Transfer

Make your photos look like famous artwork using deep learning.

Built with PyTorch and a pretrained VGG19 network, following the method from
[Gatys et al. (2016) — *A Neural Algorithm of Artistic Style*](https://arxiv.org/abs/1508.06576).

---

## How it works

The algorithm uses a frozen VGG19 network to separately capture:

- **Content** — the structure and objects in your photo (extracted from `conv4_2`)
- **Style** — the textures, colours, and brushstrokes of the artwork (extracted from `conv1_1` through `conv5_1` via Gram matrices)

It then optimises a generated image to match both simultaneously using the LBFGS optimiser.

---

## Setup

```bash
pip install -r requirements.txt
```

The first run downloads the pretrained VGG19 weights (~550 MB) automatically.

---

## Usage

```bash
python main.py --content images/content/photo.jpg \
               --style   images/style/starry_night.jpg \
               --output  output/result.jpg
```

### Options

| Flag | Default | Description |
|------|---------|-------------|
| `--content` | required | Path to your photo |
| `--style` | required | Path to the style artwork |
| `--output` | `output/result.jpg` | Where to save the result |
| `--size` | `512` | Max image dimension (larger = sharper, slower) |
| `--steps` | `300` | Optimisation steps (more = stronger style effect) |
| `--style-weight` | `1e6` | How strongly to apply the art style |
| `--content-weight` | `1.0` | How strongly to preserve your photo's content |
| `--device` | auto | Force `cuda` or `cpu` |

### Tips

- **Quick preview:** use `--steps 100 --size 256`
- **High quality:** use `--steps 500 --size 768` (GPU recommended)
- **More painterly:** increase `--style-weight` (e.g. `1e7`)
- **Keep more of your photo:** increase `--content-weight` (e.g. `10.0`)
- A GPU (CUDA) will be used automatically if available — strongly recommended for images larger than 512px

---

## Sample outputs

Each row shows: **content photo → style artwork → result**.

> Run the project and replace these placeholders with your own results!

| Content | Style | Output |
|---------|-------|--------|
| `images/content/photo.jpg` | Starry Night | `output/starry_night_result.jpg` |
| `images/content/photo.jpg` | The Scream | `output/scream_result.jpg` |
| `images/content/photo.jpg` | The Great Wave | `output/great_wave_result.jpg` |

Once you have outputs, add them to the table like this:

```markdown
| ![My photo](images/content/photo.jpg) | ![Starry Night](images/style/starry_night.jpg) | ![Result](output/starry_night_result.jpg) |
```

### Generating the examples above

```bash
# Starry Night
python main.py --content images/content/photo.jpg \
               --style   images/style/starry_night.jpg \
               --output  output/starry_night_result.jpg

# The Scream
python main.py --content images/content/photo.jpg \
               --style   images/style/the_scream.jpg \
               --output  output/scream_result.jpg \
               --style-weight 5e5

# The Great Wave
python main.py --content images/content/photo.jpg \
               --style   images/style/great_wave.jpg \
               --output  output/great_wave_result.jpg
```

---

## Included style images

Downloaded from [Wikimedia Commons](https://commons.wikimedia.org) (public domain):

| File | Artwork |
|------|---------|
| `starry_night.jpg` | Van Gogh — *The Starry Night* (1889) |
| `great_wave.jpg` | Hokusai — *The Great Wave off Kanagawa* (c. 1831) |
| `water_lilies.jpg` | Monet — *Water Lilies* (1906) |
| `the_scream.jpg` | Munch — *The Scream* (1893) |
| `the_kiss.jpg` | Klimt — *The Kiss* (1907–08) |
| `composition_viii.jpg` | Kandinsky — *Composition VIII* (1923) |

To re-download or add more styles, run:

```bash
python download_styles.py
```

---

## Project structure

```
NST/
├── main.py                  # CLI entry point
├── download_styles.py       # Downloads public-domain style images
├── requirements.txt
├── nst/
│   ├── model.py             # VGG19 feature extractor + losses
│   ├── transfer.py          # LBFGS optimisation loop
│   └── utils.py             # Image loading / saving
├── images/
│   ├── content/             # Put your photos here
│   └── style/               # Style artworks
└── output/                  # Results are saved here
```
