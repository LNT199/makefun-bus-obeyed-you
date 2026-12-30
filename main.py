from pathlib import Path

excuse = "Priya, I saw you waving in my wing mirror, but your sister had just read your text aloud to all forty-three passengers — 'running late, don't wait for me' — so for once, I obeyed you."
print(excuse)

try:
    Path("/output/entry.txt").write_text(excuse, encoding="utf-8")
except OSError:
    pass
