// Compute ModelTunnel Seedance token-billed cost from usage.completion_tokens.
// USD per 1M output tokens, Seedance 2.0 Fast, December 2026.
const DEFAULT_PRICE_PER_MILLION = 3.080001;

const tokens = Number(process.argv[2] ?? 108900);
const price = Number(process.argv[3] ?? DEFAULT_PRICE_PER_MILLION);
const cost = (tokens / 1_000_000) * price;

console.log(`tokens=${tokens.toLocaleString("en-US")} price_per_1m=$${price.toFixed(6)} cost=$${cost.toFixed(6)}`);
if (process.argv[4]) {
  console.log(`per_second=$${(cost / Number(process.argv[4])).toFixed(6)}`);
}
