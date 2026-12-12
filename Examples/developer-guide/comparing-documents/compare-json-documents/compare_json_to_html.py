from groupdocs.comparison import Comparer

def compare_json_to_html():
    with Comparer("./source.json") as comparer:
        comparer.add("./target.json")
        comparer.compare("./result.html")

if __name__ == "__main__":
    compare_json_to_html()