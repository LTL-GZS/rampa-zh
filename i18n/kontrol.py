import re
p = open('dil/zh_CN/LC_MESSAGES/rampa.po', encoding='utf-8').read()
bloklar = [b for b in p.split('\n\n') if 'msgid ' in b]
ayni = []
for b in bloklar:
    mi = re.search(r'^msgid (.+)$', b, re.M)
    ms = re.search(r'^msgstr (.+)$', b, re.M)
    if mi and ms and mi.group(1) == ms.group(1):
        ayni.append(mi.group(1))
print(len(bloklar), len(ayni))
print('\n'.join(ayni))