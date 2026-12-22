# Problems found in the claims sample

Source: Liberty Mutual Gulf Coast Hurricane Claims Sample, 181 claims, 15 columns. No cell is blank, so these problems only show when the form and the photo notes are read together.

| # | Problem | Claims | What the record does |
|---|---|---|---|
| 1 | The form says "Minor Damage" but the photo notes show a home that isn't safe to live in | 0004, 0013, 0026, 0032, 0037, 0061, 0082, 0102, 0132, 0148, 0168 | Keep the form and photo notes side by side, both unchanged |
| 2 | The form describes major damage but the photo notes show only a fence, gutter or siding | 0015, 0025, 0035, 0051, 0075, 0088, 0123, 0150, 0170 | Same as 1 |
| 3 | The photo notes say the home is unsafe, but the handler queue is Major Structural | 0011, 0017, 0019, 0034, 0060, 0065, 0076, 0080, 0087, 0089, 0113, 0125, 0130, 0135, 0142, 0158 | Keep the handler queue for reference only, not as the truth |
| 4 | One photo reference is used by several different homes | 44 references, 115 claims | Match on `claim_id` only |
| 5 | One policy number is on two different addresses | 20 numbers, 40 claims | Keep every claim and flag the number |
| 6 | The same address is on two claims | 0031 and 0056 (likely duplicate), 0082 and 0167 (separate losses) | Flag for a person, never merge or delete |
| 7 | Occupancy is "Unknown" | 0011, 0022, 0030, 0036, 0047, 0158, 0174 | Keep "Unknown" and flag it, don't guess |
| 8 | The occupancy field doesn't match the description | 0009, 0051, 0107 | Keep both and flag it |
| 9 | Lake Charles is also written "Lk Charles" | 0014, 0051, 0092, 0129, 0151 | Change it to "Lake Charles" and keep the original address |
| 10 | Estimated loss doesn't show urgency | 0168 is unlivable at $3,100; 0140 is routine at $168,000 | Keep the number, don't use it to sort |

## Open questions

- **For Hannah Okafor:** the brief says 200 claims and the file has 181. Where are the other 19?
- **For the walkthrough:** should the 16 claims in row 3 be Urgent Unlivable?
