import unittest

from shot_planner import plan_shots


class ShotPlannerTests(unittest.TestCase):
    def test_plan_is_repeatable_and_spans_source(self):
        narration = " ".join("ਸ਼ਬਦ" + str(i) for i in range(600))
        first = plan_shots(narration)
        self.assertEqual(first, plan_shots(narration))
        self.assertEqual("".join(s["narration_span"]["text"].replace(" ", "") for s in first),
                         narration.replace(" ", ""))
        self.assertTrue(all(s["keyframe_prompt"].strip() for s in first))
        self.assertTrue(all(2 <= s["duration_s"] <= 12 for s in first))
        self.assertAlmostEqual(sum(s["duration_s"] for s in first), 600 / 2.5, delta=4.8)

    def test_empty_and_short_inputs(self):
        self.assertEqual([], plan_shots("  "))
        shot = plan_shots("ਸਤਿ ਸ੍ਰੀ ਅਕਾਲ")[0]
        self.assertEqual(1, shot["index"])
        self.assertTrue(shot["keyframe_prompt"])


if __name__ == "__main__":
    unittest.main()
