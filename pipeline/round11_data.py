#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第11回（Chapter 7, part 4 / 本文 p.79 l.11〜83）の課題データを各JSONに追記する。

範囲は、第10回セット（「11/30はここまで」の p.79 l.10 まで）の続きの p.79 l.11 から p.83 まで。
文は対訳の JSON（tools/docx/examples/yaku_ch7_pages_76-79.json・80-83.json）から書き出しで引く。
p.82〜83 にまたがる文はつないだ。
下線部訳は、第10回課題の残り3問（p.79 l.12 以降）と第11回課題の12問。
赤太字はまだない（授業前）ので、重要表現はこちらで選んだ。
一度きりのマージ用。同じ回の二重追加は拒否する。
"""
import json
import re

CH = 7
ROUND = '第11回'
EX = '../tools/docx/examples/'

_pairs = []
for f in ['yaku_ch7_pages_76-79.json', 'yaku_ch7_pages_80-83.json']:
    for page in json.load(open(EX + f, encoding='utf-8'))['pages'].values():
        _pairs += page


def s(prefix):
    hits = [p for p in _pairs if p[0].startswith(prefix)]
    assert len(hits) == 1, (prefix, len(hits))
    return tuple(hits[0])


S = {
    'OTHERS': s('That was what the others'),
    'LOWER': s('A little lower down the river'),
    'LOOKING': s('And looking up that valley'),
    'BETWEEN': s('And then between them'),
    'TURKISH': s('And he thought about Turkish Delight'),
    'HEREWE': s('"Here we are," said Mr Beaver, "and it looks'),
    'LEAD': s("I'll lead the way."),
    'SLIP': s('But be careful'),
    'TOP': s('The top of the dam'),
    'ALONG': s('Along this route'),
    'DOOR': s('And when they had reached the middle'),
    'FOUND': s('"Here we are, Mrs Beaver,"'),
    'FIRST': s('The first thing Lucy noticed'),
    'STOPPED': s('She stopped her work'),
    'SOCOME': s('"So you\'ve come at last!"'),
    'TOTHINK': s('To think that ever'),
    'POTATO': s('The potatoes are boiling'),
    'THATIWILL': s('"That I will,"'),
    'SAT': s('Mr Beaver sat down quietly'),
    'CATCH': s('Then he did it all over again'),
    'MEANWHILE': s('Meanwhile the girls'),
    'SNUG': s('Lucy thought the Beavers'),
    'BUNKS': s('There were no books'),
    'HAMS': s('And there were hams'),
    'CLOTH': s('And the cloth on the table'),
    'HISSING': s('Just as the frying-pan'),
    'LONGED': (s('You can think how good')[0] + ' ' + s('Mr Beaver said, "Now we\'re nearly ready."')[0],
        'とれたての魚が焼けている間、どんなにいいにおいがしたか、おなかをすかせた子どもたちが焼き上がるのをどんなに待ちこがれたか、そして、ビーバーさんが「さあ、もうすぐできるぞ」と言う前に、もっとずっとおなかがすいてしまったか、皆さんにも想像がつくでしょう。'),
    'DRAINED': s('Susan drained the potatoes'),
    'JUG': s('There was a jug of creamy milk'),
    'MARMALADE': s('And when they had finished the fish'),
    'SHOVED': s('And when each person'),
}


def v(term, gloss, key, marks=None):
    """marks の語句を、文の前から順に探して <mark> で囲む。"""
    en, jp = S[key]
    html, pos = '', 0
    for m in (marks or [term]):
        j = en.find(m, pos)
        assert j >= 0, (m, en)
        html += en[pos:j] + f'<mark>{m}</mark>'
        pos = j + len(m)
    html += en[pos:]
    return {"term": term, "enHtml": html, "jp": jp, "chapter": CH, "gloss": gloss, "round": ROUND}


VOCAB = [
    # --- p.79 l.11〜 ---
    v("chiefly", "主に、おもに", 'OTHERS'),
    v("lower down the river", "川を下った所に、下流に", 'LOWER'),
    v("point out A to 人", "Aを指さして人に教える", 'LOOKING', ["pointed out to him"]),
    v("part from 人", "人と別れる", 'LOOKING', ["parted from her"]),
    v("〜 off（距離）", "〜離れて（only a mile off or less＝ほんの1マイルか、それより近い所に）", 'BETWEEN', ["a mile off"]),
    v("I wonder how 〜", "どう〜だろうか（I wonder how Peter will like that＝ピーターはそれをどう思うかな）", 'TURKISH', ["I wonder how"]),
    v("come into one's head", "（考えが）頭に浮かぶ", 'TURKISH', ["came into his head"]),
    v("expect 人", "人が来るのを待っている（Mrs Beaver is expecting us＝妻が私たちを待っている）", 'HEREWE', ["is expecting us"]),
    v("lead the way", "先に立って案内する", 'LEAD'),
    # --- p.80 ---
    v("wide enough to do", "〜できるほど幅が広い（wide enough to walk on＝歩けるくらいの幅がある）", 'TOP', ["wide enough to walk on"]),
    v("be level with 〜", "〜と同じ高さだ", 'TOP', ["level with"]),
    v("a nasty drop", "危ない段差、急な落ち込み（drop＝落差）", 'TOP', ["a nasty drop"]),
    v("in single file", "一列縦隊で、一人ずつ縦に並んで", 'ALONG'),
    # --- p.81 ---
    v("burring", "ブーンという（低い機械の音）", 'FIRST'),
    v("work at 〜", "〜（の仕事）に取り組む（working busily at her sewing machine＝せっせとミシンを動かして）", 'FIRST', ["working busily at"]),
    v("It was from 〜 that …", "…したのは〜からだった（強調構文）", 'FIRST', ["it was from it that"]),
    v("hold out", "（手などを）差し出す", 'SOCOME', ["holding out"]),
    v("To think that 〜!", "〜だなんて！（驚き・感激）", 'TOTHINK', ["To think that"]),
    v("live to see 〜", "生きて〜を見る、〜を見るまで長生きする", 'TOTHINK', ["live to see"]),
    v("I daresay", "たぶん〜だろう、きっと〜でしょう", 'POTATO'),
    v("hatchet", "手おの", 'THATIWILL'),
    v("mind 〜 -ing", "〜が…するのを気にする（didn't seem to mind it being so chilly＝寒いのも気にならないようだった）", 'SAT', ["mind it being so chilly"]),
    v("before you could say Jack Robinson", "あっという間に", 'SAT'),
    v("whisk out", "さっと取り出す", 'SAT', ["whisked out"]),
    v("trout", "マス（魚）", 'SAT'),
    # --- p.82 ---
    v("a fine catch of fish", "大漁（catch＝とれた量）", 'CATCH'),
    v("lay the table", "食卓の用意をする", 'MEANWHILE'),
    v("draw (beer)", "（たるから飲み物を）つぐ", 'MEANWHILE', ["draw a huge jug of beer"]),
    v("dripping", "（肉を焼いて出た）脂", 'MEANWHILE'),
    v("snug", "居心地のよい、こぢんまりした", 'SNUG'),
    v("bunk", "（壁に作りつけた）寝台、寝棚", 'BUNKS', ["bunks"]),
    v("hiss", "シューッ（ジュージュー）という音を立てる", 'HISSING', ["hissing"]),
    v("clean out", "（魚の）はらわたを取る、中をきれいにする", 'HISSING', ["cleaned out"]),
    v("long for A to do", "Aが〜するのを待ちこがれる", 'LONGED', ["longed for them to be done"]),
    # --- p.83 ---
    v("drain", "（ゆでた野菜の）湯を切る、水を切る", 'DRAINED', ["drained"]),
    v("dish up", "（料理を）皿に盛りつける", 'DRAINED'),
    v("draw up", "（いすを）引き寄せる", 'DRAINED', ["drawing up their stools"]),
    v("stick to 〜", "〜を変えずに通す（Mr Beaver stuck to beer＝あくまでビールだった）", 'JUG', ["stuck to"]),
    v("there's nothing to beat 〜", "〜にかなうものはない", 'JUG', ["there's nothing to beat"]),
    v("unexpectedly", "思いがけなく", 'MARMALADE'),
    v("shove back", "ぐいと後ろへ押しやる", 'SHOVED', ["shoved back"]),
    v("so as to do", "〜するために、〜できるように", 'SHOVED', ["so as to be able to"]),
    v("a sigh of contentment", "満足のため息", 'SHOVED', ["a long sigh of contentment"]),
]


def underline_items(path, start, end):
    """課題の解答 JSON の items[start:end] を下線部訳の形にする。"""
    spec = json.load(open(EX + path, encoding='utf-8'))
    out = []
    for it in spec['items'][start:end]:
        en = it['en'].replace('‘', "'").replace('’', "'")
        ul = re.findall(r'__(.+?)__', en)
        jp, notes = None, []
        for label, lines in it['sections']:
            if label in ('訳', '1. 訳'):
                jp = lines[0]
            elif label == '注意点':
                notes.append(' '.join(lines))
            else:
                notes.append(label + '：' + ' '.join(lines))
        assert jp, it['loc']
        u = {"underline": ' / '.join(ul) if ul else '（全文）',
             "enHtml": re.sub(r'__(.+?)__', r'<u>\1</u>', en), "jp": jp, "note": ' '.join(notes)}
        if it.get('instr'):
            u["task"] = it['instr']
        u["chapter"] = CH
        u["round"] = ROUND
        out.append(u)
    return out


# 第10回課題の残り（p.79 l.12〜）3問 ＋ 第11回課題の12問
UNDERLINE = underline_items('kadai_round10.json', 12, None) + underline_items('kadai_round11.json', 0, None)
assert UNDERLINE[0]['enHtml'].startswith('A little lower down the river'), UNDERLINE[0]['enHtml']

# 読解クイズ（日本語訳を選ぶ）
QUIZ = [{"en": S[k][0], "jp": S[k][1], "chapter": CH, "round": ROUND} for k in [
    'OTHERS', 'BETWEEN', 'HEREWE', 'ALONG', 'DOOR', 'FOUND', 'STOPPED', 'SOCOME', 'POTATO', 'CATCH', 'SNUG', 'BUNKS', 'CLOTH', 'HISSING', 'DRAINED', 'MARMALADE',
]]

COMPREHENSION = [
    {"q": "エドマンドが見つけた二つの丘について、エドマンドが考えたことは？",
     "choices": ["白い魔女が教えてくれた丘で、その間に魔女の宮殿があるはずだ", "ビーバーの家がその間にある", "タムナスさんがそこに捕まっている", "そこから家に帰る道がある"],
     "answer": "白い魔女が教えてくれた丘で、その間に魔女の宮殿があるはずだ",
     "explain": "the two hills which the White Witch had pointed out to him … between them, he thought, must be her palace, only a mile off or less."},
    {"q": "ダムのてっぺんが人間にとって歩きにくかったのはなぜ？",
     "choices": ["氷に覆われていて、片側は下の川まで急に落ち込んでいたから", "幅がとても狭くて、足が乗らなかったから", "ビーバーがいつも工事をしていたから", "水が上を流れていたから"],
     "answer": "氷に覆われていて、片側は下の川まで急に落ち込んでいたから",
     "explain": "it was covered with ice, and though the frozen pool was level with it on one side, there was a nasty drop to the lower river on the other."},
    {"q": "家に入ったルーシーが最初に聞いた音は何から出ていた？",
     "choices": ["ビーバー夫人のミシン", "やかん", "フライパン", "暖炉の火"],
     "answer": "ビーバー夫人のミシン",
     "explain": "a burring sound … working busily at her sewing machine, and it was from it that the sound came."},
    {"q": "ビーバーさんはどうやって魚をとったか？",
     "choices": ["氷の穴のふちに座り、前足をさっと突っ込んでマスをすくい上げた", "網を川に投げ入れた", "釣りざおで一匹ずつ釣った", "ピーターに全部とらせた"],
     "answer": "氷の穴のふちに座り、前足をさっと突っ込んでマスをすくい上げた",
     "explain": "sat down quietly at the edge of the hole … suddenly shot in his paw, and before you could say Jack Robinson had whisked out a beautiful trout."},
    {"q": "ビーバーの家について、本文に書かれていないものは？",
     "choices": ["たくさんの本と絵が飾ってあった", "壁に作りつけの寝棚があった", "天井からハムとタマネギがぶら下がっていた", "テーブルクロスは清潔だがごわごわしていた"],
     "answer": "たくさんの本と絵が飾ってあった",
     "explain": "There were no books or pictures, and instead of beds there were bunks … built into the wall."},
    {"q": "ルーシーはビーバーの家をどう思ったか？",
     "choices": ["タムナスさんのほら穴とは全然違うが、とても居心地のいい家", "タムナスさんのほら穴とそっくりな家", "寒くて居心地の悪い家", "魔女の宮殿のように立派な家"],
     "answer": "タムナスさんのほら穴とは全然違うが、とても居心地のいい家",
     "explain": "Lucy thought the Beavers had a very snug little home though it was not at all like Mr Tumnus's cave."},
    {"q": "夕食のとき、子どもたちとビーバーさんは何を飲んだか？",
     "choices": ["子どもたちは濃いミルク、ビーバーさんはビール", "全員がお茶だけ", "子どもたちはビール、ビーバーさんはミルク", "全員が水"],
     "answer": "子どもたちは濃いミルク、ビーバーさんはビール",
     "explain": "There was a jug of creamy milk for the children (Mr Beaver stuck to beer). 食後にはお茶も出た。"},
    {"q": "魚のあとに、ビーバー夫人が思いがけなくオーブンから出したものは？",
     "choices": ["熱々のマーマレード・ロール", "ターキッシュ・ディライト", "焼きたてのパン", "じゃがいものパイ"],
     "answer": "熱々のマーマレード・ロール",
     "explain": "Mrs Beaver brought unexpectedly out of the oven a great and gloriously sticky marmalade roll, steaming hot."},
]
for c in COMPREHENSION:
    c["chapter"] = CH
    c["round"] = ROUND

GRAMMAR = [
    {"point": "助動詞 must＋be（〜にちがいない）", "en": "And then between them, he thought, ___ be her palace, only a mile off or less.",
     "choices": ["must", "should", "would", "can"], "answer": "must",
     "explain": "must be 〜「〜にちがいない」。主語は her palace（倒置：her palace must be between them）。"},
    {"point": "形容詞＋enough to do", "en": "The top of the dam was wide ___ to walk on.",
     "choices": ["enough", "so", "too", "very"], "answer": "enough",
     "explain": "形容詞＋enough to do「〜できるほど…」。enough は形容詞の後ろに置く。"},
    {"point": "It was … that 〜（強調構文）", "en": "It was from it ___ the sound came.",
     "choices": ["that", "which", "what", "where"], "answer": "that",
     "explain": "It was A that 〜「〜したのはAだった」。A＝from it（ミシンから）を強調している。"},
    {"point": "To think that 〜 should …（感嘆）", "en": "To think that ever I ___ live to see this day!",
     "choices": ["should", "will", "must", "can"], "answer": "should",
     "explain": "驚きや感激を表す that 節の中では should を使う。「生きているうちにこんな日が来るなんて」。"},
    {"point": "mind＋（意味上の主語）＋-ing", "en": "He didn't seem to mind it ___ so chilly.",
     "choices": ["being", "be", "to be", "been"], "answer": "being",
     "explain": "mind の後は動名詞。it は being の意味上の主語「（天気が）寒いこと」。"},
    {"point": "help 人 to do", "en": "The girls were helping Mrs Beaver ___ fill the kettle and lay the table.",
     "choices": ["to", "for", "with", "in"], "answer": "to",
     "explain": "help 人 (to) do「人が〜するのを手伝う」。to は省略することもある。"},
    {"point": "倒置（場所の句＋be動詞＋主語）", "en": "Against the walls ___ gumboots and oilskins and hatchets.",
     "choices": ["were", "was", "is", "being"], "answer": "were",
     "explain": "場所の句が文頭に出て、be 動詞が主語（gumboots and …：複数）の前に来ている。複数なので were。"},
    {"point": "long for A to do", "en": "How the hungry children longed for them ___ be done!",
     "choices": ["to", "that", "for", "will"], "answer": "to",
     "explain": "long for A to do「Aが〜するのを待ちこがれる」。them（魚）が to be done の意味上の主語。"},
    {"point": "so that 〜（結果：それで〜）", "en": "Lucy was helping Mrs Beaver to dish up the trout, ___ that in a very few minutes everyone was drawing up their stools.",
     "choices": ["so", "such", "as", "in order"], "answer": "so",
     "explain": ", so that 〜「それで〜、その結果〜」（結果）。"},
    {"point": "so as to do（〜するために）", "en": "Each person shoved back his stool so as ___ be able to lean against the wall.",
     "choices": ["to", "for", "that", "of"], "answer": "to",
     "explain": "so as to do「〜するために、〜できるように」（in order to do と同じ目的の表現）。"},
]
for g in GRAMMAR:
    g["chapter"] = CH
    g["round"] = ROUND


def main():
    data = json.load(open('data.json', encoding='utf-8'))
    grammar = json.load(open('grammar.json', encoding='utf-8'))
    comp = json.load(open('comprehension.json', encoding='utf-8'))
    if any(x.get('round') == ROUND for x in data['vocab']):
        raise SystemExit(f'{ROUND} は既に追加済みです')
    data['vocab'] += VOCAB
    data['underline'] += UNDERLINE
    data['quiz'] += QUIZ
    grammar += GRAMMAR
    comp += COMPREHENSION
    json.dump(data, open('data.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    json.dump(grammar, open('grammar.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    json.dump(comp, open('comprehension.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(f'vocab+{len(VOCAB)} underline+{len(UNDERLINE)} quiz+{len(QUIZ)} grammar+{len(GRAMMAR)} comprehension+{len(COMPREHENSION)}')


if __name__ == '__main__':
    main()
