"""Tell a one-line joke about Mum's vanishing typing dots and Sunday lunch."""

from pathlib import Path

entry = "Mum typed for six minutes, then sent 'ok.' The cat heard my defence, sided with her, and Sunday lunch is now my sentencing."
print(entry)

try:
    Path("/output/entry.txt").write_text(entry, encoding="utf-8")
except OSError:
    pass
