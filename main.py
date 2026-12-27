from pathlib import Path

ceiling_review = "One star: the salmon arrived cremated, the toast was basically arson, and I had to scream this review from the ceiling while everyone blamed my batteries."
ceiling_path = Path("/output/entry.txt")
ceiling_path.parent.mkdir(parents=True, exist_ok=True)
ceiling_path.write_text(ceiling_review.strip())
