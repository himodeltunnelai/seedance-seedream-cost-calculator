#!/usr/bin/env python3
"""Compute ModelTunnel Seedance token-billed cost from usage.completion_tokens."""
import sys

# USD per 1M output tokens, Seedance 2.0 Fast, December 2026
DEFAULT_PRICE_PER_MILLION = 3.080001


def cost_for_tokens(tokens: int, price_per_million: float = DEFAULT_PRICE_PER_MILLION) -> float:
    return tokens / 1_000_000 * price_per_million


def main() -> None:
    tokens = int(sys.argv[1]) if len(sys.argv) > 1 else 108900
    price = float(sys.argv[2]) if len(sys.argv) > 2 else DEFAULT_PRICE_PER_MILLION
    cost = cost_for_tokens(tokens, price)
    print(f"tokens={tokens:,} price_per_1m=${price:.6f} cost=${cost:.6f}")
    if len(sys.argv) > 3:
        seconds = float(sys.argv[3])
        print(f"per_second=${cost / seconds:.6f}")


if __name__ == "__main__":
    main()
