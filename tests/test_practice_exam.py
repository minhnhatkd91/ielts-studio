import unittest

from app.bank_data.extended_practice import EXTRA_ITEMS
from app.bank_data.microskills_bank import MICROSKILLS_LESSONS
from app.bank_data.vocab_topics_bank import VOCAB_TOPICS
from app.gemini_ielts import matches_answer
from app.practice_exam import exam_listening_keys, exam_paper, exam_sections, mark_exam
from app.seed_bank import SEED_ITEMS


class PracticeTests(unittest.TestCase):
    def test_papers_and_marking(self):
        for number in range(1, 6):
            with self.subTest(number=number):
                sections = exam_sections(number)
                paper = exam_paper(number)
                self.assertEqual(len(paper["writing"]), 2)
                self.assertEqual(len(paper["speaking"]), 3)
                answers = {}
                for skill in ("listening", "reading"):
                    for part, item in enumerate(sections[skill]):
                        for i, q in enumerate(item["questions"]):
                            self.assertNotIn("correct_answer", paper[skill][part]["questions"][i])
                            answers[f"{skill}-{part}-{i}"] = q["correct_answer"]
                for result in mark_exam(number, answers).values():
                    self.assertEqual(len(result["details"]), 40)
                    self.assertEqual(result["correct"], 40)
                for result in mark_exam(number, {}).values():
                    self.assertEqual(result["correct"], 0)

    def test_alternatives_and_multiple(self):
        self.assertTrue(matches_answer("Kerosene", "aviation kerosene / kerosene"))
        self.assertTrue(matches_answer("abstract | map", "map | abstract", True))
        self.assertFalse(matches_answer("map", "map | abstract", True))
        self.assertFalse(matches_answer("map | map", "map | abstract", True))
        self.assertFalse(matches_answer("map | abstract | video", "map | abstract", True))

    def test_material(self):
        keys = [item["seed_key"] for item in SEED_ITEMS]
        self.assertEqual(len(keys), len(set(keys)))
        cards = [card for topic in VOCAB_TOPICS for card in topic["cards"]]
        for rows in (cards, MICROSKILLS_LESSONS):
            self.assertEqual(len(rows), len({row["id"] for row in rows}))
        for card in cards:
            self.assertTrue((card.get("usage_vi") or "").strip())
            for ex in card.get("examples", []):
                self.assertNotIn("(•••)", ex.get("cloze", ""))
                self.assertNotEqual(card.get("usage_vi", "").strip(), ex.get("en", "").strip())
                self.assertNotEqual(card.get("usage_vi", "").strip(), ex.get("vi", "").strip())
        for n in range(1, 6):
            self.assertEqual(len(exam_listening_keys(n)), len(exam_sections(n)["listening"]))
        for lesson in MICROSKILLS_LESSONS:
            for q in lesson["quiz"]:
                self.assertIn(q["answer"], q["options"])
        for item in EXTRA_ITEMS:
            data = item["payload"]
            for q in data.get("questions", []):
                if q["options"]:
                    for answer in q["correct_answer"].split(" | "):
                        self.assertIn(answer, q["options"])
                if item["skill"] == "reading":
                    self.assertIn(q["evidence_quote"], data["passage"])
                else:
                    self.assertTrue(data["dialogue"][q["replay_turn"]]["text"])


if __name__ == "__main__":
    unittest.main()
