# -*- coding: utf-8 -*-
import MeCab
# windowsの場合
mecab = MeCab.Tagger ("-ochasen")

# macの場合
# mecab = MeCab.Tagger ('-d /usr/local/lib/mecab/dic/mecab-ipadic-neologd') #従来のインストール先
# mecab = MeCab.Tagger ('-d /opt/homebrew/lib/mecab/dic/mecab-ipadic-neologd') #最新のインストール先

with open("rs2021.txt", "r", encoding="utf-8") as file:
    text = file.read()
    mecab.parse('')
    wakati = mecab.parse(text)

    file_w = 'rs2021_wakati.txt'
with open(file_w,'w', encoding="utf-8") as f:
    f.write(wakati)