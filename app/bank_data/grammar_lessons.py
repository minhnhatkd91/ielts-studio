"""16 applied Grammar & Sentence Structure lessons across 3 Stages (144 tiered quizzes + 64 active writing drills)."""

from __future__ import annotations

from typing import Any

from app.bank_data.grammar_lessons_part1 import GRAMMAR_PART_1
from app.bank_data.grammar_lessons_part2 import GRAMMAR_PART_2

GRAMMAR_LESSONS: list[dict[str, Any]] = [*GRAMMAR_PART_1, *GRAMMAR_PART_2]
