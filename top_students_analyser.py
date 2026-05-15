from .data_analyser import DataAnalyser


class TopStudentsAnalyser(DataAnalyser):

    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        valid_students = list(filter(
            lambda x: x["final_exam_score"] != "",
            self.students
        ))

        sorted_students = sorted(
            valid_students,
            key=lambda x: float(x["final_exam_score"]),
            reverse=True
        )

        top10 = sorted_students[:10]

        top_10_list = []
        for i, student in enumerate(top10, 1):
            top_10_list.append({
                "rank": i,
                "student_id": student["student_id"],
                "country": student["country"],
                "major": student["major"],
                "final_exam_score": float(student["final_exam_score"]),
                "GPA": float(student["GPA"])
            })

        self.result = {
            "analysis": "Top 10 Students by Exam Score",
            "total_students": len(self.students),
            "top_10": top_10_list
        }

        return self.result

    def print_results(self):
        print("=" * 40)
        print("TOP STUDENTS ANALYSIS REPORT")
        print("=" * 40)
        super().print_results()
        print("=" * 40)

    def __str__(self):
        return f"TopStudentsAnalyser: Top 10 Students, {len(self.students)} students"