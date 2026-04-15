"""Neural Style Transfer — entry point.

Usage:
    python main.py --content images/content/photo.jpg \
                   --style   images/style/artwork.jpg \
                   --output  output/result.jpg
"""

import argparse
import os
import sys
import torch

from nst.transfer import run


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Make your photos look like art using Neural Style Transfer."
    )
    parser.add_argument("--content", required=True,  help="Path to your content photo.")
    parser.add_argument("--style",   required=True,  help="Path to the style artwork.")
    parser.add_argument("--output",  default="output/result.jpg", help="Where to save the result.")
    parser.add_argument(
        "--size", type=int, default=512,
        help="Max dimension of the working image (larger = better quality but slower). Default: 512."
    )
    parser.add_argument(
        "--steps", type=int, default=300,
        help="Optimisation steps. More steps = stronger style. Default: 300."
    )
    parser.add_argument(
        "--content-weight", type=float, default=1.0,
        help="How strongly to preserve photo content. Default: 1.0."
    )
    parser.add_argument(
        "--style-weight", type=float, default=1e6,
        help="How strongly to apply the art style. Default: 1000000."
    )
    parser.add_argument(
        "--device", default=None,
        help="Force a device: 'cpu' or 'cuda'. Auto-detected if omitted."
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    # Validate inputs
    for flag, path in [("--content", args.content), ("--style", args.style)]:
        if not os.path.isfile(path):
            print(f"Error: {flag} file not found: {path}", file=sys.stderr)
            sys.exit(1)

    # Ensure output directory exists
    out_dir = os.path.dirname(args.output)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    device = torch.device(args.device) if args.device else None

    run(
        content_path=args.content,
        style_path=args.style,
        output_path=args.output,
        max_size=args.size,
        steps=args.steps,
        content_weight=args.content_weight,
        style_weight=args.style_weight,
        device=device,
    )


if __name__ == "__main__":
    main()
