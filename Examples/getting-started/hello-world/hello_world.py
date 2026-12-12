from groupdocs.comparison import Comparer


def hello_world():
    # Open the document as it was sent, and add the copy that came back
    with Comparer("./source.docx") as comparer:
        comparer.add("./target.docx")
        # Write the result: the target with the changes marked
        comparer.compare("./result.docx")
        changes = comparer.get_changes()
        print(f"{len(changes)} changes")
        for change in changes:
            print(f"{change.type.name:<9} {change.text.strip()}")


if __name__ == "__main__":
    hello_world()