"""Built-in 200+ original IELTS practice bank organized by skill."""

from __future__ import annotations

from typing import Any


def vocab(word: str, ipa: str, meaning_vi: str, example: str, band: str = "7.0+") -> dict[str, str]:
    return {
        "word": word,
        "ipa": ipa,
        "meaning_vi": meaning_vi,
        "example": example,
        "band_level": band,
    }
