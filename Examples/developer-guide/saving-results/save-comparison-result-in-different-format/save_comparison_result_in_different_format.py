from groupdocs.comparison import Comparer

def save_comparison_result_in_different_format():
    with Comparer("./source.txt") as comparer:
        comparer.add("./target.txt")
        # The .pdf extension makes the result a PDF
        comparer.compare("./result.pdf")

if __name__ == "__main__":
    save_comparison_result_in_different_format()