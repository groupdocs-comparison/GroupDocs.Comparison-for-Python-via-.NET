from groupdocs.comparison import Comparer
from groupdocs.comparison.options import CompareOptions

def adjust_comparison_sensitivity_tables():
    with Comparer("./source.docx") as comparer:
        comparer.add("./target.docx")
        options = CompareOptions()
        options.sensitivity_of_comparison_for_tables = 0
        comparer.compare("./result.docx", options)
        for change in comparer.get_changes():
            print(f"{change.type.name:<8} {change.component_type:<12} {change.text[:50]!r}")

if __name__ == "__main__":
    adjust_comparison_sensitivity_tables()