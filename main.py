import pathlib

line = "Four billion years of pulling your tides, and all you do is stare back through telescopes and call it romance."
pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(line, encoding="utf-8")
