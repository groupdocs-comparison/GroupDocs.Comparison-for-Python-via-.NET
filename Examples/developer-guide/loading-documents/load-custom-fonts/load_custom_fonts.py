from groupdocs.comparison import Comparer
from groupdocs.comparison.options import LoadOptions, PreviewFormats, PreviewOptions

def load_custom_fonts():
    load_options = LoadOptions()
    load_options.font_directories.append("./fonts/")

    with Comparer("./source.docx", load_options) as comparer:
        comparer.add("./target.docx", load_options)
        result = comparer.compare("./result.docx")

        # Render the result's page with the fonts from ./fonts/
        options = PreviewOptions(lambda page_number: open(f"./result-page-{page_number}.png", "wb"))
        options.preview_format = PreviewFormats.PNG
        result.generate_preview(options)

if __name__ == "__main__":
    load_custom_fonts()