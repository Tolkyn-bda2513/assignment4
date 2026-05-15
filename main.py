from analytics.file_manager import FileManager
from analytics.data_loader import DataLoader
from analytics.result_saver import ResultSaver
from analytics.report import Report
from analytics.top_students_analyser import TopStudentsAnalyser
from analytics.data_analyser import DataAnalyser


#(полиморфизм) 
class SimpleCountAnalyser(DataAnalyser):
    def analyse(self):
        self.result = {
            "analysis": "Simple Count",
            "total_students": len(self.students)
        }

    def print_results(self):
        print("=" * 40)
        print("SIMPLE COUNT REPORT")
        print("=" * 40)
        super().print_results()
        print("=" * 40)

    def __str__(self):
        return f"SimpleCountAnalyser: {len(self.students)} students"


# --- main ---
fm = FileManager("students.csv")

if not fm.check_file():
    print("Stopping program.")
    exit()

fm.create_output_folder()

dl = DataLoader("students.csv")
dl.load()
dl.preview()

# Task 5 — Polymorphism
analysers = [
    TopStudentsAnalyser(dl.students),
    SimpleCountAnalyser(dl.students[:10])
]

print("\nRunning all analysers:")
print("-" * 30)

for analyser in analysers:
    print(analyser)
    analyser.analyse()
    analyser.print_results()

# Task 4 — Report (Association)
main_analyser = TopStudentsAnalyser(dl.students)
main_analyser.analyse()

saver = ResultSaver(main_analyser.result, "output/result.json")
report = Report(main_analyser, saver)
report.generate()