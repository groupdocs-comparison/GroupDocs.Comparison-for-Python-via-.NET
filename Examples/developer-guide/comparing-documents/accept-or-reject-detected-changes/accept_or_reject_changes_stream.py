from groupdocs.comparison import Comparer
from groupdocs.comparison.options import ApplyChangeOptions, CompareOptions
from groupdocs.comparison.result import ComparisonAction

def accept_or_reject_changes_stream():
    with open("./source.docx", "rb") as source_stream, \
         open("./target.docx", "rb") as target_stream:
        with Comparer(source_stream) as comparer:
            comparer.add(target_stream)
            options = CompareOptions()
            options.generate_summary_page = False
            comparer.compare(compare_options=options)
            changes = comparer.get_changes()
            for change in changes:
                reject = change.text in ("30", "45")
                change.comparison_action = ComparisonAction.REJECT if reject else ComparisonAction.ACCEPT
            with open("./result.docx", "wb") as out_stream:
                comparer.apply_changes(out_stream, ApplyChangeOptions(changes=changes))

if __name__ == "__main__":
    accept_or_reject_changes_stream()