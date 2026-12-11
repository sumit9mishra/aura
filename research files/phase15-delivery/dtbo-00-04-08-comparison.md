# DTBO entries 00 / 04 / 08 comparison

Source: exact `.640` DTBO (SHA-256 `8c5a49b407b3ebf7e341ccca22a2fc44cc6a7b8a4444607472476391f6e06f22`), 19-entry AOSP table; exact vendor_boot base DTB. `dtc -@` compile and `fdtoverlay` apply passed for all three extracted entries. These results are offline compositions, not LK selection evidence.

| Entry | id | rev | custom[0..3] | dtsino | FDT SHA-256 | Composition result |
|---:|---|---|---|---|---|---|
| 00 | `0x00000000` | `0x00000000` | `[0x5565,0xffff,0,0]` | `21861` | `4df2616a7024d2928edfd31515c2a0df59f8977138c3d34f92cc877654beafb3` | PASS; 461,952-byte merged DTB |
| 04 | `0x00000004` | `0x00000000` | `[0,0,0,0]` | absent | `bba62cbaf5717d3f0fce1d50de5fb979866411886afd507a31f382f7bd763f4e` | PASS; 460,950-byte merged DTB |
| 08 | `0x00000008` | `0x00000000` | `[0x5567,0xffff,0,0]` | `21863` | `5d16b21ca78d2056fe66dc18afb39dd0a23ccfd8c9bedbd54a49f41f3f29418a` | PASS; 454,542-byte merged DTB |

All three FDTs list project support `21861/21862/21863`, map those IDs through directory `21861`, and include Synaptics S3910 plus BOE/Tianma alternatives. Their table markers differ. The active project-21862 overlay, fixups and physical panel are UNKNOWN. Retain the original DTBO/LK handoff; do not select a candidate manually. Full assessment: [AURA_PHASE15_DTBO_SELECTION.md](../AURA_PHASE15_DTBO_SELECTION.md).
