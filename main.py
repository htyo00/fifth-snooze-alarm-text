# Fifth-snooze alarm text entry, QC rechecked.
from pathlib import Path

ENTRY = "Fifth snooze: I've downgraded 'shower, eggs, leave early' to deodorant, a banana over the sink, and a sprint for the bus."

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY, encoding="utf-8")
