from pathlib import Path

review_line = "Five stars for the smoke, one for the salmon: it arrived cremated, and I had to scream this review from the ceiling."
out_path = Path("/output/entry.txt")
out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text(review_line.strip())
