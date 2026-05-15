from analytics.data_analyser import DataAnalyser


class SimpleCountAnalyser(DataAnalyser):

    def analyse(self):
        self.result = {
            "analysis": "Simple Count",
            "total_students": len(self.students)
        }

        return self.result

    def print_results(self):
        print("=" * 40)
        print("SIMPLE COUNT REPORT")
        print("=" * 40)

        super().print_results()

        print("=" * 40)

    def __str__(self):
        return f"SimpleCountAnalyser: {len(self.students)} students"