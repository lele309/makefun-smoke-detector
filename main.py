from pathlib import Path

arson_toast_line = "One star: dinner set off my alarm before the plates hit the table, the toast filed for arson, and somehow I'm the one who needs new batteries."
arson_toast_path = Path("/output/entry.txt")
arson_toast_path.parent.mkdir(parents=True, exist_ok=True)
arson_toast_path.write_text(arson_toast_line.strip())
