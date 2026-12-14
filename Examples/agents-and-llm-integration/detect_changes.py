from groupdocs.comparison import Comparer
from groupdocs.comparison.options import CompareOptions, ChangeType


def detect_changes():
    # Step 1: detect changes without writing an output document
    with Comparer("revision_a.docx") as comparer:
        comparer.add("revision_b.docx")
        options = CompareOptions()
        options.detect_style_changes = True
        options.calculate_coordinates = True
        comparer.compare(compare_options=options)

        changes = comparer.get_changes()
        for c in changes:
            print(f"[{c.type.name}] {c.text!r}  at ({c.box.x:.0f}, {c.box.y:.0f})")

        # Step 2: filter — only feed inserts/deletes to the LLM
        return [c for c in changes
                if c.type in (ChangeType.INSERTED, ChangeType.DELETED)]


if __name__ == "__main__":
    material = detect_changes()
    print(f"{len(material)} inserts and deletes for the LLM")