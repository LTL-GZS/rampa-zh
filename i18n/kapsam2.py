import io, re
zh = io.open('src/zh.rs', encoding='utf-8', newline='').read()
mt = set(re.findall(r'\(\s*"((?:[^"\\]|\\.)*)"\s*,\s*"', zh))
mt = {m.encode().decode('unicode_escape').encode('latin1').decode('utf-8') if False else m for m in mt}

def chk(label, arr):
    miss = []
    for s in arr:
        if s not in mt:
            miss.append(s)
    print(f'{label}: {len(arr)} 条, 缺 {len(miss)}')
    for m in miss[:40]:
        print('   ', m)

# truekeys BAGLAR
t = io.open('src/truekeys.rs', encoding='utf-8', newline='').read()
chk('truekeys.en', re.findall(r'Bag \{[^\n]*?en: "([^"]*)"', t))
chk('truekeys.key', re.findall(r's\("[^"]*", "([^"]*)"\)', t))

# secenek EKLER
s = io.open('src/secenek.rs', encoding='utf-8', newline='').read()
chk('secenek.ad', re.findall(r'ad: \("[^"]*", "([^"]*)"\)', s))
chk('secenek.ac', re.findall(r'ac: \("[^"]*", "((?:[^"\\]|\\.)*)"\)', s))
chk('secenek.val', re.findall(r'\("[^"]*", "[^"]*", "([^"]*)"\)', s))

# tablo GRUPLAR
tb = io.open('src/tablo.rs', encoding='utf-8', newline='').read()
chk('GRUPLAR.en', re.findall(r'\("([^"]+)", "([^"]+)"\),', tb.split('pub const TUM')[0]) and [b for a,b in re.findall(r'\("([^"]+)", "([^"]+)"\),', tb.split('pub const TUM')[0])])

# grafik deger_adi 标签 + onayar
g = io.open('src/grafik.rs', encoding='utf-8', newline='').read()
chk('grafik.val', re.findall(r'if en \{ "([^"]*)" \}', g))
chk('onayar.en', re.findall(r'ad_en: "([^"]*)"', g) + re.findall(r'ozet_en: "([^"]*)"', g))

# modlar
m = io.open('src/modlar.rs', encoding='utf-8', newline='').read()
chk('modlar.aciklama_en', re.findall(r'aciklama_en: "((?:[^"\\]|\\.)*)"', m))
chk('modlar.uyari_en', re.findall(r'uyari_en: "((?:[^"\\]|\\.)*)"', m))