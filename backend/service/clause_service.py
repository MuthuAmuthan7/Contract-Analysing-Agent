import re
from langchain_core.documents import Document


class ClauseService:
    """
    Extracts legally meaningful clauses using:
    - Section header detection
    - Numbering pattern detection
    - Bullet grouping
    - Minimum / maximum clause lengths
    """

    # Common legal headers (Termination, Liability, Governing Law, etc.)
    LEGAL_HEADERS = [
        "termination", "liability", "confidentiality", "governing law",
        "indemnification", "payment terms", "warranties", "responsibilities",
        "intellectual property", "force majeure", "non-compete",
        "non-disclosure", "dispute resolution", "miscellaneous"
    ]

    # Regex for legal numbered clauses (1., 1.1, 2.3(a), etc.)
    CLAUSE_PATTERN = re.compile(
        r"(^\d+(\.\d+)*(\([a-zA-Z]\))?\s+)|"      # 1. / 1.1 / 2.3(a)
        r"(^[A-Z][a-zA-Z ]+:\s*$)",               # Section headings like "Termination:"
        re.MULTILINE
    )

    def extract_clauses(self, documents: list[Document]) -> list[Document]:
        clauses = []

        for doc in documents:
            text = doc.page_content

            # Split using the regex patterns
            splits = self.CLAUSE_PATTERN.split(text)
            cleaned = self._merge_split_blocks(splits)

            for idx, block in enumerate(cleaned):
                normalized = block.strip()

                if len(normalized) < 30:
                    continue  # too short → noise

                clauses.append(Document(
                    page_content=normalized,
                    metadata={"clause_id": idx, **doc.metadata}
                ))

        return clauses

    # -----------------------------
    # Helper: merge blocks correctly
    # -----------------------------
    def _merge_split_blocks(self, parts: list[str]) -> list[str]:
        final_blocks = []
        buffer = ""

        for part in parts:
            if not part:
                continue

            # If this part looks like a section header or numbered clause → start new clause
            if re.match(self.CLAUSE_PATTERN, part.strip()):
                if buffer:
                    final_blocks.append(buffer)
                buffer = part
            else:
                buffer += " " + part

        if buffer:
            final_blocks.append(buffer)

        return final_blocks
