#!/usr/bin/env python3
"""Compute ModelTunnel Seedream per-image cost."""
import sys

# USD per image, Seedream 4.5, December 2026
DEFAULT_PRICE_PER_IMAGE = 0.026

images = int(sys.argv[1]) if len(sys.argv) > 1 else 100
price = float(sys.argv[2]) if len(sys.argv) > 2 else DEFAULT_PRICE_PER_IMAGE
total = images * price
print(f"images={images} price_per_image=${price:.4f} total=${total:.4f}")
