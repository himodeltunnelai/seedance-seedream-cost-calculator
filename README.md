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

## Measured guides

- [Cost per usable second: 30-second budget on Seedance 2.0 Fast vs 2.5 Flash](https://modeltunnel.ai/r/35aw6hw)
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
