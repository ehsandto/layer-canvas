# LayerCanvas — Consensus-Rendered Prose Painting Briefs

**Contribution type**

Builder → Intelligent Contracts

LayerCanvas composes paint and erase layers from a published prose brief. The leader and validators independently fetch the complete commit-pinned file, check its SHA-256, and use an LLM to extract exact rectangle coordinates, colors, and operation order. Validators compare the full evidence and the ordered operations.

The accepted operations determine one packed raster that records the most recent layer at each cell. The contract answers pixel provenance and visible-area queries. Erased and untouched cells can look the same while retaining different provenance.

The fictional demonstration paints a blue rectangle, overlaps it with a red rectangle, and erases one cell. The final canvas exposes five blue, five red, and two empty cells.

StudioNet finalized deployment and rendering with validator majority agreement. Live checks reproduced the complete pinned brief, all three layers, four pixel readings, and the exposure totals. GenVM lint and all five direct tests passed, including comparison with an independent method for 729 small layouts.

- [Repository](https://github.com/ehsandto/layer-canvas)
- [StudioNet contract](https://explorer-studio.genlayer.com/address/0x9732A016BB8C47f7e1f923C35b80C94C35A91518)
- [Live proof and receipts](LIVE_PROOFS.md)
