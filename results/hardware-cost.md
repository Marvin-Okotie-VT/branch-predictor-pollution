# Hardware cost

What each design adds to the core, for the report.

| Design | Config | Added storage (bits) | How it was counted |
| --- | --- | --- | --- |
| 1. Training suppression | BPSuppressConfig | | |
| 2. History and RAS preservation | BPPreserveConfig | ~388 | Snapshot: RAS stack 6 x vaddrBits (234 if vaddrBits = 39) + pos 3 + count 3 + history 8 = 248. Checkpoint (history 8 + pos 3 + count 3 = 14) carried by each in-flight packet copy: s2, 5 fetch-queue entries, IBuf, ex, mem, plus the wb copy, 10 x 14 = 140.|
| 2 Live snapshot | BPPreserveLiveConfig | about 248 | Snapshot only, no checkpoint |
| 3. Separate handler predictor | BPSplitConfig (and smaller sizes) | | |
