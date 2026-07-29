# Trusted review policy

- Cache connectivity must use the `CACHE_HOST` environment variable.
- The Redis service listens on port 6379.
- Generated files under `public/build/` do not belong in model context.
- Copied dependencies under `vendor - copia/` are excluded from review.
- A failed cache test must be compared with the base branch before calling it a regression.
