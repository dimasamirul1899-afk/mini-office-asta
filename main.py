from pathlib import Path

ENTRY = 'I wrote "too much work" in our anonymous staff survey. My boss said she could act on that if I put together a ten-slide proposal by Friday.'

output = Path('/output/entry.txt')
output.parent.mkdir(parents=True, exist_ok=True)
output.write_bytes(ENTRY.encode('utf-8'))
