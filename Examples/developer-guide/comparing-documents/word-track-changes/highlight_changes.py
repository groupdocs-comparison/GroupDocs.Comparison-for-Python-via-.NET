from groupdocs.comparison import Comparer
from groupdocs.comparison.options import WordCompareOptions

def highlight_changes():
    with Comparer("./source-with-revisions.docx") as comparer:
        comparer.add("./target.docx")
        options = WordCompareOptions()
        options.display_mode = WordCompareOptions.ComparisonDisplayMode.HIGHLIGHT
        comparer.compare("./result.docx", options)

if __name__ == "__main__":
    highlight_changes()