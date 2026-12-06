# StudioNet verification

- [Deployed contract](https://explorer-studio.genlayer.com/address/0x9732A016BB8C47f7e1f923C35b80C94C35A91518)
- [Exact deployed source](https://github.com/ehsandto/layer-canvas/blob/7e505c5a56690e268a13b88a51af920f708187f6/contracts/LayerCanvas.py)
- [Complete evidence, layer operations, and receipts](PROOFS.json)

The deployment and render finalized with validator majority agreement. The deployed source matched GitHub. The stored brief and all three normalized operations matched the pinned fixture.

| Operation | Receipt | Agree votes |
| --- | --- | ---: |
| Deployment | [StudioNet transaction](https://explorer-studio.genlayer.com/transactions/0x317efeb36ec4338f91453fbdbbbcd6459afb9bf3f6a5b736c37ca3666eae1975) | 3 |
| Render brief | [StudioNet transaction](https://explorer-studio.genlayer.com/transactions/0x8aab654a251c97c498a2385b8ee9a66dbdc91ffa6bb12fbc8b12c58ce43ce0bc) | 3 |

| Pixel | Visible color | Most recent operation |
| --- | --- | ---: |
| (0, 0) | BLUE | 1 |
| (1, 1) | RED | 2 |
| (2, 1) | EMPTY | 3 |
| (3, 0) | EMPTY | 0 |

The visible counts were five blue, five red, and two empty cells. Operation zero denotes an untouched cell. The clear at operation three leaves the same visible color and a different source layer.

Run `npm ci` and `node scripts/live.mjs --verify-only` to recheck the receipts and public queries.
