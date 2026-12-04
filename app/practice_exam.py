"""Timed Academic practice assembled from the same material as the exercise bank."""
from copy import deepcopy
from collections import Counter

from .seed_bank import SEED_ITEMS
from .gemini_ielts import matches_answer

BANK = {item["seed_key"]: item["payload"] for item in SEED_ITEMS}
SPEAKING_PAIRS = [(1, 1), (2, 3), (5, 6), (6, 2), (8, 4)]
TASK_ONE = ["skills-town", "skills-paper", "skills-travel", "w1a-01", "w1a-04"]
SECTIONS = ("listening", "reading", "writing", "speaking")


def exam_listening_keys(number: int) -> list[str]:
    if not 1 <= number <= len(TASK_ONE):
        raise ValueError("Unknown practice set")
    if number == 1:
        return [f"l-l3-{i:02}" for i in range(1, 5)]
    pairs = [(1, 2), (3, 4), (1, 3), (2, 4)]
    return [f"l-{offset + i:02}" for offset in (0, 4, 8, 12) for i in pairs[number - 2]]


def exam_sections(number):
    if not 1 <= number <= len(TASK_ONE):
        raise ValueError("Unknown practice set")
    index = number - 1
    if number == 1:
        listening = [BANK[f"l-l3-{i:02}"] for i in range(1, 5)]
        reading = deepcopy([BANK[f"r-l3-{i:02}"] for i in range(1, 4)])
        reading[-1]["questions"].append(dict(
            id="14", qtype="Sentence Completion", options=[],
            question="With joint procurement, smaller operators could ____ modern sleeping carriages. ONE WORD.",
            correct_answer="lease", evidence_quote="smaller operators can lease modern sleeping carriages",
            explanation_vi="Lease là thuê. Sau could dùng động từ nguyên mẫu."))
    else:
        # Two shorter recordings per part. Some sources recur across different sets.
        pairs = [(1, 2), (3, 4), (1, 3), (2, 4)]
        listening = [BANK[f"l-{offset + i:02}"] for offset in (0, 4, 8, 12)
                     for i in pairs[index - 1]]
        reading_keys = [
            ["skills-library", "skills-water", "r-01", "r-02", "r-03"],
            ["r-l2-01", "r-l2-02", "r-04", "r-05", "r-06", "r-07"],
            ["r-l2-02", "r-l2-03", "r-08", "r-09", "r-10", "r-11"],
            ["r-l2-03", "r-l2-01", "r-12", "r-13", "r-14", "r-15"],
        ]
        reading = [BANK[key] for key in reading_keys[index - 1]]
    cue, discussion = SPEAKING_PAIRS[index]
    return dict(listening=listening, reading=reading,
                writing=[BANK[TASK_ONE[index]], BANK[f"w2-{number:02}"]],
                speaking=[BANK[f"s1-{number:02}"], BANK[f"s2-{cue:02}"], BANK[f"s3-{discussion:02}"]])


def exam_paper(number):
    paper = deepcopy(exam_sections(number))
    for skill in ("listening", "reading"):
        for item in paper[skill]:
            item["questions"] = [
                {key: q.get(key) for key in ("question", "options", "qtype")}
                for q in item["questions"]
            ]
    return paper


def mark_exam(number, answers):
    scores = {}
    for skill, items in exam_sections(number).items():
        if skill not in ("reading", "listening"):
            continue
        details = []
        errors = Counter()
        for section, item in enumerate(items):
            for index, q in enumerate(item["questions"]):
                key = f"{skill}-{section}-{index}"
                kind = q.get("qtype", "Completion")
                expected = q["correct_answer"]
                ok = matches_answer(answers.get(key, ""), expected, kind == "Multiple Answer")
                if not ok:
                    errors[kind] += 1
                details.append(dict(key=key, ok=ok, expected=expected, kind=kind,
                                    evidence=q.get("evidence_quote", ""),
                                    note=q.get("explanation_vi") or q.get("paraphrase_note_vi", "")))
        scores[skill] = dict(correct=sum(d["ok"] for d in details), details=details,
                             errors=errors.most_common())
    return scores
