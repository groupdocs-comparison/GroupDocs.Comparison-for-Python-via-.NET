from groupdocs.comparison import Comparer
from groupdocs.comparison.options import WordCompareOptions

def track_changes_as_revisions():
    with Comparer("./source-with-revisions.docx") as comparer:
        comparer.add("./target.docx")
        options = WordCompareOptions()
        options.display_mode = WordCompareOptions.ComparisonDisplayMode.REVISIONS
        comparer.compare("./result.docx", options)

if __name__ == "__main__":
    track_changes_as_revisions()