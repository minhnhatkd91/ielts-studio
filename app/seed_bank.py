"""Unified 183-item built-in IELTS practice bank (Writing 64 + Speaking 84 + Reading 16 + Listening 16 + Placement 3)."""

from __future__ import annotations

from typing import Any

from app.bank_data.listening_bank import build_listening_items
from app.bank_data.placement_bank import build_placement_items
from app.bank_data.reading_bank import build_reading_items
from app.bank_data.speaking_bank import build_speaking_items
from app.bank_data.writing_bank import build_writing_items

SEED_ITEMS: list[dict[str, Any]] = (
    build_writing_items()
    + build_speaking_items()
    + build_reading_items()
    + build_listening_items()
    + build_placement_items()
)
