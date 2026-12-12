import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((root/'tree.json').read_text())
tpl = (root/'build'/'tree_template.html').read_text()
blob = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
(root/'outputs'/'family_tree.html').write_text(tpl.replace('__DATA__', blob))
print('built', len(data['people']), 'people')
