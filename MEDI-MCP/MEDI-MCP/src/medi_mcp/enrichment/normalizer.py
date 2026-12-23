import re
from typing import List


def extract_candidate_terms(ocr_text: str) -> List[str]:
    """Extract candidate medication tokens for optional lookup."""
    tokens = re.findall(r"[A-Za-z][A-Za-z0-9\-]{2,}", ocr_text)
    seen = []
    for tok in tokens:
        low = tok.lower()
        if low not in seen:
            seen.append(low)
    return seen[:10]
