"""Make the claude.ai-publishable copies of index.html.

dist/index.html is your own page; dist-starter/index.html is the same page,
published as a separate artifact to share with other people (each person's
notes stay private to them).

claude.ai wraps a published page in its own <html>/<head>/<body> skeleton,
so this strips ours. nn.js and parse.js are published beside it.
"""
import re, pathlib
src = pathlib.Path(__file__).with_name('index.html').read_text()
out = src
for pat in [r'<!doctype html>\s*', r'<html[^>]*>\s*', r'<head>\s*', r'</head>\s*', r'<body>\s*', r'</body>\s*', r'</html>\s*',
            r'<meta charset="utf-8">\s*', r'<meta name="viewport"[^>]*>\s*']:
    out = re.sub(pat, '', out, flags=re.I)
dist = pathlib.Path(__file__).with_name('dist'); dist.mkdir(exist_ok=True)
(dist / 'index.html').write_text(out)
starter = pathlib.Path(__file__).with_name('dist-starter'); starter.mkdir(exist_ok=True)
(starter / 'index.html').write_text(out)
print('wrote', dist / 'index.html', 'and', starter / 'index.html')
