from groupdocs.comparison import Comparer
from groupdocs.comparison.options import ApplyChangeOptions, CompareOptions
from groupdocs.comparison.result import ComparisonAction

def accept_or_reject_changes():
    with Comparer("./source.docx") as comparer:
        comparer.add("./target.docx")
        options = CompareOptions()
        options.generate_summary_page = False
        comparer.compare(compare_options=options)
        changes = comparer.get_changes()

        # Keep payment within 30 days: reject that change, accept the rest
        for change in changes:
            reject = change.text in ("30", "45")
            change.comparison_action = ComparisonAction.REJECT if reject else ComparisonAction.ACCEPT

        comparer.apply_changes("./result.docx", ApplyChangeOptions(changes=changes))

if __name__ == "__main__":
    accept_or_reject_changes()