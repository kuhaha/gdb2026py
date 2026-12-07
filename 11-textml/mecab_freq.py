# -*- coding: utf-8 -*-
import MeCab
mecab = MeCab.Tagger ("-ochasen")
# mecab = MeCab.Tagger ('-d /usr/local/lib/mecab/dic/mecab-ipadic-neologd') #従来のインストール先
# mecab = MeCab.Tagger ('-d /opt/homebrew/lib/mecab/dic/mecab-ipadic-neologd') #最新のインストール先

with open("rs2021.txt", "r", encoding="utf-8") as file:
    text = file.read()
    freq = dict()
    node = mecab.parseToNode(text)
    while node:
      # print ("%s: %s" % (node.surface, node.feature))

      word = node.surface  #単語を取得
      pos, pos1  = node.feature.split(",")[:2] #品詞を取得
      if pos == '名詞' and pos1 in ['一般','固有名詞','サ変接続']:
        freq[word] = freq.get(word,0) + 1 
      node = node.next #次の単語に進める

# 出現頻度の高い順でソート
freq_sorted = sorted(freq.items(), key=lambda x:x[1], reverse=True)
# print(freq_sorted)
# 出現頻度の高いTOP-Kを出力
k = 10
for i, w in enumerate(freq_sorted):
    print ("{0}: {1}".format(w[0], w[1]))
    if i+1 >= k:
        break