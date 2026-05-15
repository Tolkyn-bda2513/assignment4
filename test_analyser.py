# Test results:
# test_analyse_twice (tests.test_analyser.TestAnalyser.test_analyse_twice) ... ok
# test_result_has_required_keys (tests.test_analyser.TestAnalyser.test_result_has_required_keys) ... ok
# test_result_is_not_empty (tests.test_analyser.TestAnalyser.test_result_is_not_empty) ... ok
# test_total_students (tests.test_analyser.TestAnalyser.test_total_students) ... ok
#
# Ran 4 tests in 0.001s
#
# OK

import unittest
from analytics.top_students_analyser import TopStudentsAnalyser


class TestAnalyser(unittest.TestCase):

    def setUp(self):
        self.sample = [
            {"student_id": "S001", "GPA": "3.8", "sleep_hours": "7", "country": "USA",
             "final_exam_score": "95", "study_hours_per_day": "4", "age": "20",
             "gender": "M", "major": "CS"},
            {"student_id": "S002", "GPA": "2.5", "sleep_hours": "5", "country": "India",
             "final_exam_score": "72", "study_hours_per_day": "2", "age": "21",
             "gender": "F", "major": "Math"},
            {"student_id": "S003", "GPA": "3.9", "sleep_hours": "8", "country": "USA",
             "final_exam_score": "98", "study_hours_per_day": "5", "age": "22",
             "gender": "M", "major": "Physics"},
            {"student_id": "S004", "GPA": "1.8", "sleep_hours": "4", "country": "Canada",
             "final_exam_score": "55", "study_hours_per_day": "1", "age": "19",
             "gender": "F", "major": "Biology"},
            {"student_id": "S005", "GPA": "3.5", "sleep_hours": "6", "country": "India",
             "final_exam_score": "88", "study_hours_per_day": "3", "age": "23",
             "gender": "M", "major": "CS"},
        ]

    def test_result_is_not_empty(self):
        analyser = TopStudentsAnalyser(self.sample)
        analyser.analyse()
        self.assertNotEqual(analyser.result, {})

    def test_total_students(self):
        analyser = TopStudentsAnalyser(self.sample)
        analyser.analyse()
        self.assertEqual(analyser.result["total_students"], 5)

    def test_result_has_required_keys(self):
        analyser = TopStudentsAnalyser(self.sample)
        analyser.analyse()
        self.assertIn("top_10", analyser.result)

    def test_analyse_twice(self):
        analyser = TopStudentsAnalyser(self.sample)
        analyser.analyse()
        result1 = analyser.result.copy()
        analyser.analyse()
        self.assertEqual(analyser.result, result1)


if __name__ == '__main__':
    unittest.main()