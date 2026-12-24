from __future__ import annotations

import math
def solve(logits):
    if not logits or any(not math.isfinite(x) for x in logits): raise ValueError("finite nonempty logits required")
    m=max(logits); ex=[math.exp(x-m) for x in logits]; z=sum(ex)
    return [x/z for x in ex]
