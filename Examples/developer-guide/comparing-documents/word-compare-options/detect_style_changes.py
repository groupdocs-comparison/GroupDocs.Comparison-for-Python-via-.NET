from groupdocs.comparison import Comparer
from groupdocs.comparison.options import ChangeType, WordCompareOptions

def detect_style_changes():
    with Comparer("./source.docx") as comparer:
        comparer.add("./target.docx")
        options = WordCompareOptions()
        options.detect_style_changes = True
        comparer.compare("./result.docx", options)
        for change in comparer.get_changes():
            if change.type == ChangeType.STYLE_CHANGED:
                print(f"{change.type.name}: {change.text}")

if __name__ == "__main__":
    detect_style_changes()