import unittest
from fastapi import HTTPException
from app import class_course as c


class ClassroomTests(unittest.TestCase):
    def place(self, values):
        state=c.fresh()
        for k,v in zip(c.SKILLS,values):
            c.check(state,0,k,0)
            c.apply_score(state,k,{"score":v,"tip":"test"})
        return state

    def test_entry_and_floor(self):
        for points,expected in [([0]*4,1),([45]*4,2),([65]*4,3),([85]*4,4),([100,100,100,20],1)]:
            self.assertEqual(self.place(points)["level"],expected)

    def test_lock_retake_and_graduate(self):
        state=self.place([88]*4)
        with self.assertRaises(HTTPException): c.check(state,4,"writing",0)
        state["lessons"]=list(range(len(c.LEVELS[3][3])))
        for k,v in zip(c.SKILLS,[100,75,50,49]):
            c.check(state,4,k,0)
            c.apply_score(state,k,{"score":v})
        self.assertFalse(state["complete"])
        with self.assertRaises(HTTPException): c.check(state,4,"reading",1)
        with self.assertRaises(HTTPException): c.check(state,4,"speaking",0)
        c.check(state,4,"speaking",1);c.apply_score(state,"speaking",{"score":55})
        self.assertTrue(state["complete"])
        self.assertEqual(state["history"][-1]["average"],70)

    def test_average_and_best_score(self):
        state=self.place([0]*4)
        state["lessons"]=list(range(len(c.LEVELS[0][3])))
        for k in c.SKILLS: c.apply_score(state,k,{"score":60})
        c.check(state,1,"writing",1);c.apply_score(state,"writing",{"score":50})
        self.assertEqual(state["scores"]["writing"]["score"],60)
        c.apply_score(state,"writing",{"score":100})
        self.assertEqual(state["level"],2)
        with self.assertRaises(HTTPException): c.check(state,3,"writing",0)

    def test_papers(self):
        for level in range(5):
            for skill in c.SKILLS:
                ex=c.exercise(5,level,skill,0)
                if skill in ("reading","listening"):
                    self.assertEqual(len(ex["questions"]),4)
                    for q in ex["questions"]:
                        self.assertIn(q["answer"],q["options"])
                if level: self.assertNotEqual(ex,c.exercise(5,level,skill,1))

