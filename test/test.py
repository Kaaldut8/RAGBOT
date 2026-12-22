"""Run with python test/test.py from the project root."""
import sys
from pathlib import Path

if __name__ == "__main__" and not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.config import settings
from app.gemini import answer, embed


if __name__ == "__main__":
    vector = embed("Hello Google Gemini")
    if len(vector) != settings().embed_dim:
        raise RuntimeError("Unexpected embedding dimension.")
    print("Embedding dimension:", len(vector))

    response = answer(
        "How many days of annual leave are allowed? Cite the passage.",
        "[1] The annual leave allowance is 15 days.",
    )
    if "15" not in response or "[1]" not in response:
        raise RuntimeError(f"Expected a grounded answer with a citation, got {response!r}")
    print("Gemini response:", response)
