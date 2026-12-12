from collections import Counter
from groupdocs.comparison import Comparer
from groupdocs.comparison.options import WordCompareOptions

def compare_with_highlight():
    with Comparer("./source.docx") as comparer:
        comparer.add("./target.docx")
        options = WordCompareOptions()
        options.display_mode = WordCompareOptions.ComparisonDisplayMode.HIGHLIGHT
        comparer.compare("./result.docx", options)
        counts = Counter(change.type.name for change in comparer.get_changes())
        print(", ".join(f"{count} {kind}" for kind, count in sorted(counts.items())))

if __name__ == "__main__":
    compare_with_highlight()