from groupdocs.comparison import Comparer
from groupdocs.comparison.options import WordCompareOptions

def set_author_of_changes():
    with Comparer("./source.docx") as comparer:
        comparer.add("./target.docx")
        options = WordCompareOptions()
        options.display_mode = WordCompareOptions.ComparisonDisplayMode.REVISIONS
        options.revision_author_name = "Lena Park"
        comparer.compare("./result.docx", options)

if __name__ == "__main__":
    set_author_of_changes()