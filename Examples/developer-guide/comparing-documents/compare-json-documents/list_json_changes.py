from groupdocs.comparison import Comparer
from groupdocs.comparison.options import CompareOptions

def list_json_changes():
    options = CompareOptions()
    options.generate_summary_page = False

    with Comparer("./source.json") as comparer:
        comparer.add("./target.json")
        comparer.compare("./result.json", options)
        for change in comparer.get_changes():
            print(f"{change.type.name:<8} {change.text.strip()}")

if __name__ == "__main__":
    list_json_changes()