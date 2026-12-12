from groupdocs.comparison import Comparer
from groupdocs.comparison.options import ApplyChangeOptions, ChangeType, CompareOptions
from groupdocs.comparison.result import ComparisonAction

def merge_source_code_files():
    with Comparer("./source.cs") as comparer:
        comparer.add("./target.cs")
        options = CompareOptions()
        options.generate_summary_page = False
        comparer.compare(compare_options=options)
        changes = comparer.get_changes()

        # Take what the target adds, keep what it deletes
        for change in changes:
            keep = change.type == ChangeType.DELETED
            change.comparison_action = ComparisonAction.REJECT if keep else ComparisonAction.ACCEPT
            print(f"{change.comparison_action.name:<6} {change.type.name:<8} {change.text.strip()!r}")

        with open("./result.cs", "wb") as result_file:
            comparer.apply_changes(result_file, ApplyChangeOptions(changes=changes))

if __name__ == "__main__":
    merge_source_code_files()