from collections import defaultdict


class Report:

    def __init__(self):
        self.total_files = 0
        self.categories = defaultdict(int)

    def update(self, parent_folder):
        self.total_files += 1
        self.categories[parent_folder] += 1

    def generate_report(self):
        """
        Returns the report as a string.
        """

        report = []
        report.append("=" * 40)
        report.append("SMART FILE ORGANIZER REPORT")
        report.append("=" * 40)
        report.append("")
        report.append(f"Files Processed : {self.total_files}")
        report.append("")

        for category, count in sorted(self.categories.items()):
            report.append(f"{category:<15} : {count}")

        report.append("")
        report.append("=" * 40)

        return "\n".join(report)

    def print_report(self):
        print(self.generate_report())