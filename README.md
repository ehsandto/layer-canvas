# LayerCanvas

LayerCanvas renders a rectangular painting brief into a queryable onchain raster. Deploy with a commit-pinned GitHub JSON path and its SHA-256. The brief states canvas dimensions, palette codes, and prose instructions.

Anyone can call `render()`. The leader and validators independently fetch the full brief, verify the pinned bytes, and extract the exact operations in execution order. Validators compare the complete source, dimensions, and ordered list of paint or erase rectangles. An unresolved brief stays pending.

The contract supports up to 8 by 8 cells and 15 operations. It stores the last operation at each cell in one packed 256-bit raster. `pixel(x, y)` returns the visible color and the responsible operation. A clear operation can produce the same visible color as a never-painted cell while preserving a different layer index. `exposure()` returns visible-cell counts by operation and by color. `get_brief()` exposes the pinned source and normalized layers.

```sh
pip install -r requirements-dev.txt
genvm-lint check contracts/LayerCanvas.py
python -m pytest tests -q
```

[StudioNet verification](LIVE_PROOFS.md) · [Submission text](SUBMISSION.md)
