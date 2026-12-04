"""Vocabulary topics with bilingual examples and paraphrases."""

from __future__ import annotations

from typing import Any

from .everyday import everyday_topics
from .collocations import collocation_topic
from app.bank_data.vocab_topics_part1 import VOCAB_PART_1
from app.bank_data.vocab_topics_part2 import VOCAB_PART_2

VOCAB_TOPICS: list[dict[str, Any]] = [*VOCAB_PART_1, *VOCAB_PART_2, collocation_topic(), *everyday_topics()]
