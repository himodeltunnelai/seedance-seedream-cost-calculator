# Seedance & Seedream cost calculator examples

Small, dependency-free scripts that turn ModelTunnel API responses into a dollar
cost you can reconcile against your invoice. Pricing below is the ModelTunnel
effective rate as of December 2026; check https://modeltunnel.ai/pricing for the
current rate.

## Seedance 2.0 Fast (token billing)

Five measured 5-second 720p 16:9 clips each returned `{"usage":{"completion_tokens":108900}}`.
At $3.080001 per 1M output tokens that is **$0.3354 per clip** (about $0.067 per second):

```text
108,900 / 1,000,000 x $3.080001 = $0.335412
```

```bash
python3 seedance_cost.py 108900
node seedance_cost.mjs 108900
```

For a different model or token count, pass the price per 1M tokens as the second
argument. Always read `usage.completion_tokens` from the actual response instead
of assuming tokens scale linearly with duration.

## Seedream (per image)

```bash
python3 seedream_cost.py 12 0.026
```

That is 12 Seedream 4.5 images at $0.026 each = $0.312.

## Seedream 5.5 and Seedance 2.0 Mini examples

Prices checked 2026-12-24. The scripts in this repo take a unit price, so the same two scripts work for Seedream 5.5 and Seedance 2.0 Mini. Disclosure: I work on ModelTunnel, and the links in this section are affiliate links.

### Seedream 5.5: 100 drafts, then 5 larger redos

Seedream 5.5 output prices are tiered: up to ~1.5K is $0.015 per image on ModelTunnel ($0.020 list), the 2K tier is $0.0263 ($0.035 list), the 4K tier is $0.0593 ($0.079 list), and an input image is $0.006 ($0.008 list).

```bash
python3 seedream_cost.py 100 0.015
# images=100 price_per_image=$0.0150 total=$1.5000
python3 seedream_cost.py 5 0.0263
# images=5 price_per_image=$0.0263 total=$0.1315
```

That is $1.5000 for 100 drafts up to ~1.5K and $0.1315 for 5 redos at 2K, for a total of $1.6315 (list: $2.00 + $0.175 = $2.175). Input images are billed separately: 100 input images at $0.006 each add $0.6000. I did not test Seedream 5.5 output quality or run a billed batch at every tier here.

### Seedance 2.0 Mini: 5-second 720p clip, no video input

For a 1280 x 720, 24 fps, 5-second clip, the formula gives 1280 * 720 * 24 / 1024 * 5 = 108,000 video tokens. Seedance 2.0 Mini is $1.925 per 1M output tokens without video input on ModelTunnel ($3.50 list).

```bash
python3 seedance_cost.py 108000 1.925 5
# tokens=108,000 price_per_1m=$1.925000 cost=$0.207900
# per_second=$0.041580
```

That is $0.2079 for one 5-second clip, or $0.21 rounded ($0.38 list). Ten drafts with no retries are $2.0790, or $2.08. Seedance 2.0 is not the newest Seedance version; the 2.5 and 2.6 IDs exist with separate rates. The 108,000-token figure is formula-based for Mini; our own five runs on 2.0 Fast each reported 108,900 output tokens, so read `usage.completion_tokens` from the response.

Model guides on ModelTunnel (readable without an account):

- Seedream 5.5: https://modeltunnel.ai/blog/seedream-5-5-model-guide?ref=G2PC6AE4&ch=gh_sdrm
- Seedance 2.0 Mini: https://modeltunnel.ai/blog/seedance-2-0-mini-model-guide?ref=G2PC6AE4&ch=gh_sdance

## Measured guides

- [Seedance 2.0 Fast cost per second: five measured runs](https://modeltunnel.ai/r/aokqcho)
- [Seedream image cost: 100 images across resolution tiers](https://modeltunnel.ai/r/9jqr2et)
- [Faceless YouTube workflow: one 8-minute video per week](https://modeltunnel.ai/r/r1jquwt)
- [Restaurant 5-second video ads: 16 clips and 12 stills](https://modeltunnel.ai/r/133qyq7)

## API shape

Seedance video generation is asynchronous: create a task, poll it until it
succeeds, then download the signed video URL before it expires.

```text
POST https://modeltunnel.ai/v1/contents/generations/tasks
GET  https://modeltunnel.ai/v1/contents/generations/tasks/{id}
```

All generated media should be reviewed for accuracy and disclosed as AI
generated where required by the platform you publish on.
