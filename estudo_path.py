from pathlib import Path
print(Path.cwd())
p = Path('.')
print([x for x in p.iterdir() if x.is_dir()])
p = Path('/etc')
q = p / 'init.d' / 'reboot'
print(q)

print(q.resolve())