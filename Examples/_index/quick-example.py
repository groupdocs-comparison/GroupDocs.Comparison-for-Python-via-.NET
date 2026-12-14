from groupdocs.comparison import Comparer

# Compare two versions of a DOCX and write the result with the changes marked
with Comparer("source.docx") as comparer:
    comparer.add("target.docx")
    comparer.compare("result.docx")