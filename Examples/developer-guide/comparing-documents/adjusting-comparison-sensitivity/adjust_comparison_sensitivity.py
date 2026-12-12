from groupdocs.comparison import Comparer
from groupdocs.comparison.options import CompareOptions

def adjust_comparison_sensitivity():
    for sensitivity in (0, 75, 100):
        with Comparer("./source.docx") as comparer:
            comparer.add("./target.docx")
            options = CompareOptions()
            options.sensitivity_of_comparison = sensitivity
            comparer.compare(f"./result-{sensitivity}.docx", options)
            changes = comparer.get_changes()
            print(f"Sensitivity {sensitivity}: {len(changes)} changes")
            for change in changes[:4]:
                print(f"  {change.type.name:<8} {change.text[:50]!r}")

if __name__ == "__main__":
    adjust_comparison_sensitivity()