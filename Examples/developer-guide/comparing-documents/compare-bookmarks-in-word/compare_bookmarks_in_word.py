from groupdocs.comparison import Comparer
from groupdocs.comparison.options import WordCompareOptions

def compare_bookmarks_in_word():
    with Comparer("./source.docx") as comparer:
        comparer.add("./target.docx")
        options = WordCompareOptions()
        options.display_mode = WordCompareOptions.ComparisonDisplayMode.HIGHLIGHT
        options.compare_bookmarks = True
        comparer.compare("./result.docx", options)
        for change in comparer.get_changes():
            if change.component_type.startswith("Bookmark"):
                print(f"{change.type.name} {change.component_type}")

if __name__ == "__main__":
    compare_bookmarks_in_word()