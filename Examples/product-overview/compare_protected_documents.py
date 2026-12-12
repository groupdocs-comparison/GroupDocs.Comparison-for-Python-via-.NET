from groupdocs.comparison import Comparer
from groupdocs.comparison.options import CompareOptions, LoadOptions


def compare_protected_documents():
    # Each document has its own password
    source_load = LoadOptions()
    source_load.password = "1234"
    target_load = LoadOptions()
    target_load.password = "5678"

    with Comparer("./protected_source.docx", load_options=source_load) as comparer:
        comparer.add("./protected_target.docx", load_options=target_load)
        options = CompareOptions()
        options.detect_style_changes = True
        comparer.compare("./result.docx", options)
        for change in comparer.get_changes():
            print(f"{change.type.name:<13} {change.text.strip()}")


if __name__ == "__main__":
    compare_protected_documents()