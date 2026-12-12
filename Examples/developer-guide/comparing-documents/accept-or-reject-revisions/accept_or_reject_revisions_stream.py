from groupdocs.comparison.words.revision import RevisionHandler, RevisionAction, RevisionType, ApplyRevisionOptions

def accept_or_reject_revisions_stream():
    with open("./Document_with_revision.docx", "rb") as source_stream:
        with RevisionHandler(source_stream) as revision_handler:
            revisions = revision_handler.get_revisions()
            for revision in revisions:
                if revision.type == RevisionType.INSERTION:
                    revision.action = RevisionAction.ACCEPT

            options = ApplyRevisionOptions()
            options.changes = revisions
            revision_handler.apply_revision_changes("./result.docx", options)

if __name__ == "__main__":
    accept_or_reject_revisions_stream()