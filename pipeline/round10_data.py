#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第10回（Chapter 7, part 3 / 本文 p.76〜79 l.10）の課題データを各JSONに追記する。

Chapter 7 の対訳（ナルニア国物語_対訳_Chapter7.docx）の p.76 から、ユーザーが「11/30はここまで」と
印をつけた p.79 の "… hungrier than you were before." まで。ページをまたぐ文はつないだ。
下線部訳は第10回の課題のうち、この範囲の12問（解答は tools/docx/examples/kadai_round10.json と同じ）。
対訳プリントで赤太字になっている語句（授業で重要とされたもの）は必ず単語に含める。
一度きりのマージ用。同じ回の二重追加は拒否する。
"""
import json
import re

CH = 7
ROUND = '第10回'
KADAI = '../tools/docx/examples/kadai_round10.json'
N_UNDERLINE = 12   # p.79 l.6 の問題まで（p.79 l.12 以降は次回の範囲）

S = {
    'RUDE': ('"Not meaning to be rude, Mr Beaver," added Peter, "but you see, we\'re strangers."',
        '「失礼なことを言うつもりはないんですが、ビーバーさん」とピーターが言い足した。「でも、ほら、僕たちはあなたのことを知らないので」'),
    'QUITE': ('"Quite right, quite right," said the Beaver.',
        '「ごもっとも、ごもっとも」とビーバーは言った。'),
    'TOKEN': ('"Here is my token."',
        '「これが私の証拠の品です」'),
    'HELD': ('With these words it held up to them a little white object.',
        'そう言って、ビーバーは小さな白いものを子どもたちに差し上げて見せた。'),
    'LOOKED': ('They all looked at it in surprise, till suddenly Lucy said, "Oh, of course.',
        'みんなは驚いてそれを見つめていたが、やがてルーシーが急に言った。「あっ、そうだわ。'),
    'HANKY': ('It\'s my handkerchief - the one I gave to poor Mr Tumnus."',
        '私のハンカチよ――かわいそうなタムナスさんにあげたハンカチだわ」'),
    'POOR': ('"Poor fellow, he got wind of the arrest before it actually happened and handed this over to me.',
        '「気の毒に、あの人は実際に逮捕される前にそのことをかぎつけて、これを私に預けたんです。'),
    'SAID': ('He said that if anything happened to him I must meet you here and take you on to-"',
        'もし自分の身に何かあったら、ここであなたがたに会って、……まで連れて行ってくれ、と言っていました――」'),
    'SANK': ("Here the Beaver's voice sank into silence and it gave one or two very mysterious nods.",
        'ここでビーバーの声は小さくなって途切れ、とても意味ありげに一、二度うなずいた。'),
    'SIGNAL': ('Then, signalling to the children to stand as close around it as they possibly could, so that their faces were actually tickled by its whiskers, it added in a low whisper -',
        'それから、子どもたちにできるだけ自分のまわりに寄って立つよう合図して、子どもたちの顔が本当にビーバーのひげでくすぐられるほどになると、低いささやき声で付け加えた――'),
    'ASLAN': ('"They say Aslan is on the move - perhaps has already landed."',
        '「アスランが動き出したといううわさです――もう上陸しているかもしれません」'),
    'CURIOUS': ('And now a very curious thing happened.',
        'そして今度は、とても不思議なことが起こった。'),
    'NONE': ('None of the children knew who Aslan was any more than you do; but the moment the Beaver had spoken these words everyone felt quite different.',
        '子どもたちは誰も、皆さんと同じで、アスランが誰なのか知らなかった。ところが、ビーバーがその言葉を口にしたとたん、みんなはがらりと違う気持ちになったのだ。'),
    'DREAM': ("Perhaps it has sometimes happened to you in a dream that someone says something which you don't understand but in the dream it feels as if it has some enormous meaning - either a terrifying one which turns the whole dream into a nightmare or else a lovely meaning too lovely to put into words, which makes the dream so beautiful that you remember it all your life and are always wishing you could get into that dream again.",
        'もしかすると皆さんも、夢の中でこんな経験をしたことがあるかもしれない。誰かが、自分には分からないことを言うのだけれど、夢の中ではそれがとてつもなく大きな意味を持っているように感じられる――その意味は、夢全体を悪夢に変えてしまうような恐ろしいものか、そうでなければ、言葉にできないほどすてきな意味で、そのおかげで夢がとても美しくなり、一生その夢を覚えていて、もう一度あの夢の中に入れたらといつも願うようになる、というものだ。'),
    'LIKE': ('It was like that now.',
        'このときも、ちょうどそんなふうだった。'),
    'JUMP': ('At the name of Aslan each one of the children felt something jump in its inside.',
        'アスランという名前を聞いて、子どもたちは一人一人、体の中で何かがぴょんと跳ねるのを感じた。'),
    'EDMUND': ('Edmund felt a sensation of mysterious horror.',
        'エドマンドは、得体の知れない恐ろしさを感じた。'),
    'PETER': ('Peter felt suddenly brave and adventurous.',
        'ピーターは急に勇気がわいてきて、冒険がしたくなった。'),
    'SUSAN': ('Susan felt as if some delicious smell or some delightful strain of music had just floated by her.',
        'スーザンは、何かおいしそうなにおいか、うっとりするような音楽の調べが、すぐそばをふわりと漂っていったような気がした。'),
    'LUCY': ('And Lucy got the feeling you have when you wake up in the morning and realize that it is the beginning of the holidays or the beginning of summer.',
        'そしてルーシーは、朝目が覚めて、今日からお休みだ、今日から夏だと気づいたときのような気持ちになった。'),
    'TUMNUS': ('"And what about Mr Tumnus," said Lucy; "where is he?"',
        '「それで、タムナスさんは？」とルーシーは言った。「どこにいるの？」'),
    'TALK': ('I must bring you where we can have a real talk and also dinner."',
        'ちゃんとお話ができて、夕食も食べられる所へお連れしなくては」'),
    'NOONE': ('No one except Edmund felt any difficulty about trusting the Beaver now, and everyone, including Edmund, was very glad to hear the word "dinner".',
        'もうエドマンド以外は誰も、ビーバーを信用することに何のためらいも感じていなかった。そして、エドマンドも含めてみんな、「夕食」という言葉を聞いてとてもうれしくなった。'),
    'HURRIED': ('They therefore all hurried along behind their new friend who led them at a surprisingly quick pace, and always in the thickest parts of the forest, for over an hour.',
        'そこでみんなは、新しい友だちの後ろについて急いで進んだ。ビーバーは驚くほど速い足どりで、しかもいつも森のいちばん茂った所を通って、一時間以上も子どもたちを案内した。'),
    'TIRED': ('Everyone was feeling very tired and very hungry when suddenly the trees began to get thinner in front of them and the ground to fall steeply downhill.',
        'みんながすっかり疲れて、おなかもぺこぺこになったころ、急に前方の木がまばらになり始め、地面が急な下り坂になった。'),
    'CAME': ('A minute later they came out under the open sky (the sun was still shining) and found themselves looking down on a fine sight.',
        '一分後、子どもたちは開けた空の下に出て（太陽はまだ照っていた）、気がつくとすばらしい景色を見下ろしていた。'),
    'STANDING': ("They were standing on the edge of a steep, narrow valley at the bottom of which ran - at least it would have been running if it hadn't been frozen - a fairly large river.",
        '子どもたちが立っていたのは険しく狭い谷のふちで、その谷底には、かなり大きな川が流れていた――少なくとも、凍っていなければ流れていたはずだった。'),
    'DAM': ('Just below them a dam had been built across this river, and when they saw it everyone suddenly remembered that of course beavers are always making dams and felt quite sure that Mr Beaver had made this one.',
        'ちょうど真下には、この川をせき止めるダムが造られていた。それを見たとたん、みんなは、そういえばビーバーはいつもダムを造っているものだと思い出し、このダムはビーバーさんが造ったにちがいないと確信した。'),
    'NOTICED': ("They also noticed that he now had a sort of modest expression on his face - the sort of look people have when you are visiting a garden they've made or reading a story they've written.",
        'みんなはまた、ビーバーさんがいま何だか謙遜したような顔つきをしていることにも気づいた――自分で造った庭を見に来てもらったときや、自分で書いた物語を読んでもらっているときに、人が見せるような顔つきだ。'),
    'POLITE': ('So it was only common politeness when Susan said, "What a lovely dam!"',
        'だから、スーザンが「なんてすてきなダムでしょう！」と言ったのは、ごく当たり前の礼儀だった。'),
    'TRIFLE': ('And Mr Beaver didn\'t say, "Hush" this time but, "Merely a trifle!',
        'するとビーバーさんは、今度は「しっ」とは言わずに、こう言った。「ほんのつまらないものです！'),
    'FINISHED': ('And it isn\'t really finished!"',
        'それに、まだちゃんとできあがってもいないんです！」'),
    'ABOVE': ('Above the dam there was what ought to have been a deep pool but was now, of course, a level floor of dark green ice.',
        'ダムの上流には、本来なら深い淵になっているはずの所があったが、今はもちろん、濃い緑色の氷の平らな床になっていた。'),
    'BELOW': ('And below the dam, much lower down, was more ice, but instead of being smooth this was all frozen into the foamy and wavy shapes in which the water had been rushing along at the very moment when the frost came.',
        'そしてダムの下流の、ずっと低い所にも氷があったが、こちらはなめらかではなく、寒さがやってきたちょうどその瞬間に水が勢いよく流れていた、その泡立ち波打つ形のまま、全部凍りついていた。'),
    'TRICKLE': ('And where the water had been trickling over and spurting through the dam there was now a glittering wall of icicles, as if the side of the dam had been covered all over with flowers and wreaths and festoons of the purest sugar.',
        'そして、水がダムを越えてちょろちょろと流れ落ち、すき間から噴き出していた所には、今はきらきら光るつららの壁ができていた。まるでダムの側面一面が、真っ白な砂糖でできた花や花輪や花飾りで覆われているかのようだった。'),
    'HOUSE': ('And out in the middle, and partly on top of the dam was a funny little house shaped rather like an enormous beehive, and from a hole in the roof smoke was going up, so that when you saw it (especially if you were hungry) you at once thought of cooking and became hungrier than you were before.',
        'そして真ん中あたりに、一部はダムの上に乗るようにして、巨大なミツバチの巣箱のような形をした、おかしな小さい家が建っていた。屋根の穴からは煙が立ちのぼっていて、それを見ると（特におなかがすいていると）すぐに料理のことが頭に浮かび、前よりもっとおなかがすいてしまうのだった。'),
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
    # --- 対訳プリントで赤太字（授業で重要）の語句：必ず含める ---
    v("get wind of 〜", "〜をかぎつける、（うわさなどで）〜に気づく", 'POOR', ["got wind of"]),
    v("whisker", "（動物の）ひげ", 'SIGNAL', ["whiskers"]),
    v("common politeness", "ごく普通の礼儀（it was only common politeness when 〜＝〜したのは当たり前の礼儀だった）", 'POLITE', ["only common politeness"]),
    v("level（形容詞）", "平らな、水平な（a level floor of ice＝平らな氷の床）", 'ABOVE', ["level"]),
    v("trickle", "（水が）ちょろちょろ流れる、したたる", 'TRICKLE', ["trickling"]),
    v("spurt", "（水などが）噴き出す", 'TRICKLE', ["spurting"]),
    v("out in the middle", "（岸から離れた）真ん中あたりに", 'HOUSE'),
    # --- そのほか p.76〜79 の重要表現 ---
    v("Not meaning to be rude, …", "失礼なことを言うつもりはないが、…（相手を疑う前の前置き）", 'RUDE', ["Not meaning to be rude"]),
    v("stranger", "見知らぬ人（we're strangers＝お互いに知らない者どうしだ）", 'RUDE', ["strangers"]),
    v("token", "しるし、証拠の品", 'TOKEN'),
    v("hold up", "（見えるように）差し上げる、持ち上げる", 'HELD', ["held up"]),
    v("in surprise", "驚いて", 'LOOKED'),
    v("hand A over to B", "AをBに手渡す、預ける", 'POOR', ["handed this over to me"]),
    v("take 人 on to 〜", "人を（さらに先の）〜まで連れて行く", 'SAID', ["take you on to"]),
    v("sink into silence", "（声が）小さくなって途切れる、黙り込む", 'SANK', ["sank into silence"]),
    v("give a nod", "うなずく（gave one or two very mysterious nods＝意味ありげに一、二度うなずいた）", 'SANK', ["gave one or two very mysterious nods"]),
    v("tickle", "くすぐる", 'SIGNAL', ["tickled"]),
    v("on the move", "動き出して、活動して", 'ASLAN'),
    v("not … any more than 〜", "〜と同じく…ない（None … knew any more than you do＝皆さんと同じで誰も知らなかった）", 'NONE', ["any more than you do"]),
    v("the moment 〜", "〜したとたんに（接続詞のように使う）", 'NONE', ["the moment"]),
    v("curious", "（ここでは）不思議な、奇妙な", 'CURIOUS'),
    v("too 〜 to put into words", "言葉にできないほど〜", 'DREAM', ["too lovely to put into words"]),
    v("sensation", "感覚、（〜という）感じ", 'EDMUND'),
    v("adventurous", "冒険好きな、冒険心のある", 'PETER'),
    v("strain (of music)", "（音楽の）調べ、一節", 'SUSAN', ["strain of music"]),
    v("including 〜", "〜を含めて", 'NOONE', ["including Edmund"]),
    v("at a … pace", "…な速さで（at a surprisingly quick pace＝驚くほど速い足どりで）", 'HURRIED', ["at a surprisingly quick pace"]),
    v("find oneself -ing", "気がつくと〜している", 'CAME', ["found themselves looking"]),
    v("at least", "少なくとも", 'STANDING'),
    v("modest", "謙虚な、控えめな", 'NOTICED'),
    v("merely a trifle", "ほんのつまらないもの（merely＝ほんの、trifle＝ささいなもの）", 'TRIFLE', ["Merely a trifle"]),
    v("what ought to have been 〜", "本来なら〜であるはずのもの", 'ABOVE', ["what ought to have been"]),
    v("icicle", "つらら", 'TRICKLE', ["icicles"]),
    v("beehive", "ミツバチの巣箱", 'HOUSE'),
]


def underline_items():
    """第10回課題の解答（kadai_round10.json）から、この範囲の問題を下線部訳の形にする。"""
    spec = json.load(open(KADAI, encoding='utf-8'))
    out = []
    for it in spec['items'][:N_UNDERLINE]:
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
    assert out[-1]['enHtml'].startswith('And <u>out</u> in the middle'), out[-1]['enHtml']
    return out


UNDERLINE = underline_items()

# 読解クイズ（日本語訳を選ぶ）
QUIZ = [{"en": S[k][0], "jp": S[k][1], "chapter": CH, "round": ROUND} for k in [
    'QUITE', 'HELD', 'LOOKED', 'HANKY', 'ASLAN', 'NONE', 'JUMP', 'EDMUND', 'PETER', 'SUSAN', 'LUCY', 'TALK', 'HURRIED', 'CAME', 'DAM', 'BELOW',
]]

COMPREHENSION = [
    {"q": "ビーバーが「証拠の品（token）」として見せたものは？",
     "choices": ["ルーシーがタムナスさんにあげたハンカチ", "タムナスさんの笛", "白い魔女の手紙", "コマドリの羽"],
     "answer": "ルーシーがタムナスさんにあげたハンカチ",
     "explain": "\"It's my handkerchief - the one I gave to poor Mr Tumnus.\""},
    {"q": "タムナスさんがハンカチをビーバーに預けたのはいつ？",
     "choices": ["逮捕される前に、そのことをかぎつけたとき", "逮捕されたあと、牢屋から", "ルーシーが帰った直後", "魔女に会う前の日"],
     "answer": "逮捕される前に、そのことをかぎつけたとき",
     "explain": "\"he got wind of the arrest before it actually happened and handed this over to me.\""},
    {"q": "ビーバーが子どもたちを近くに寄せて、低い声でささやいたことは？",
     "choices": ["アスランが動き出した、もう上陸しているかもしれない", "タムナスさんはもう助からない", "魔女がすぐ近くにいる", "家までの帰り道"],
     "answer": "アスランが動き出した、もう上陸しているかもしれない",
     "explain": "\"They say Aslan is on the move - perhaps has already landed.\""},
    {"q": "アスランという名前を聞いて、エドマンドが感じたものは？",
     "choices": ["得体の知れない恐ろしさ", "急にわいてきた勇気", "休みが始まる朝のようなうれしさ", "おいしそうなにおい"],
     "answer": "得体の知れない恐ろしさ",
     "explain": "Edmund felt a sensation of mysterious horror. 勇気はピーター、休みの朝はルーシー、においや音楽はスーザン。"},
    {"q": "「夕食」という言葉を聞いて喜んだのは誰？",
     "choices": ["エドマンドも含めてみんな", "エドマンド以外のみんな", "ルーシーだけ", "ピーターとスーザンだけ"],
     "answer": "エドマンドも含めてみんな",
     "explain": "everyone, including Edmund, was very glad to hear the word \"dinner\". ただしビーバーを信用していないのはエドマンドだけ。"},
    {"q": "ビーバーは子どもたちをどのように案内したか？",
     "choices": ["驚くほど速い足どりで、いつも森のいちばん茂った所を通って一時間以上", "ゆっくりと、開けた道を通って", "空を飛ぶコマドリの後について", "凍った川の上をすべって"],
     "answer": "驚くほど速い足どりで、いつも森のいちばん茂った所を通って一時間以上",
     "explain": "who led them at a surprisingly quick pace, and always in the thickest parts of the forest, for over an hour."},
    {"q": "スーザンが「なんてすてきなダムでしょう！」と言ったのはなぜ？",
     "choices": ["ビーバーさんが自分で造ったダムなので、ほめるのが当たり前の礼儀だったから", "本当に世界一大きなダムだったから", "ビーバーさんに頼まれたから", "早く夕食を食べたかったから"],
     "answer": "ビーバーさんが自分で造ったダムなので、ほめるのが当たり前の礼儀だったから",
     "explain": "So it was only common politeness when Susan said, \"What a lovely dam!\" ビーバーさんは謙遜したような顔つきをしていた。"},
    {"q": "ビーバーの家はどんな形で、どこにあったか？",
     "choices": ["大きなミツバチの巣箱のような形で、川の真ん中あたり、一部がダムの上", "四角い小屋の形で、谷のふちの上", "ほら穴の中で、二つの丘の間", "木の上で、森のいちばん茂った所"],
     "answer": "大きなミツバチの巣箱のような形で、川の真ん中あたり、一部がダムの上",
     "explain": "out in the middle, and partly on top of the dam was a funny little house shaped rather like an enormous beehive."},
]
for c in COMPREHENSION:
    c["chapter"] = CH
    c["round"] = ROUND

GRAMMAR = [
    {"point": "if＋過去形 ＋ must（もし〜したら）", "en": "He said that if anything ___ to him I must meet you here.",
     "choices": ["happened", "happens", "will happen", "happening"], "answer": "happened",
     "explain": "He said that 〜 の中なので時制の一致で過去形。「もし自分の身に何かあったら」。"},
    {"point": "as … as S possibly can（できるかぎり…）", "en": "Signalling to the children to stand as close around it as they possibly ___, …",
     "choices": ["could", "can", "did", "were"], "answer": "could",
     "explain": "as … as S can「できるだけ…」。過去の話なので could。possibly が意味を強めている。"},
    {"point": "not … any more than 〜", "en": "None of the children knew who Aslan was any more than you ___.",
     "choices": ["do", "did", "are", "know it"], "answer": "do",
     "explain": "not … any more than 〜「〜と同じく…ない」。you do＝you know（読者は今も知らないので現在形）。"},
    {"point": "too 〜 to do", "en": "… or else a lovely meaning too lovely ___ put into words.",
     "choices": ["to", "for", "that", "so"], "answer": "to",
     "explain": "too 〜 to do「…するには〜すぎる」→「言葉にできないほどすてきな」。"},
    {"point": "知覚動詞 feel＋O＋原形", "en": "Each one of the children felt something ___ in its inside.",
     "choices": ["jump", "to jump", "jumped", "jumps"], "answer": "jump",
     "explain": "feel＋O＋動詞の原形「Oが〜するのを感じる」。"},
    {"point": "as if＋過去完了", "en": "Susan felt as if some delicious smell had just ___ by her.",
     "choices": ["floated", "float", "floating", "to float"], "answer": "floated",
     "explain": "as if＋had＋過去分詞「（すでに）〜したかのように」。"},
    {"point": "共通する動詞の省略", "en": "The trees began to get thinner in front of them and the ground ___ to fall steeply downhill.",
     "choices": ["(began)", "(was)", "(had)", "(did)"], "answer": "(began)",
     "explain": "the ground (began) to fall …。前と同じ動詞 began が省略されている（第10回課題）。"},
    {"point": "find oneself -ing（気がつくと〜している）", "en": "They came out under the open sky and found themselves ___ down on a fine sight.",
     "choices": ["looking", "look", "to look", "looked"], "answer": "looking",
     "explain": "find oneself -ing「気がつくと〜している」。"},
    {"point": "仮定法過去完了", "en": "At least it would have been running if it ___ been frozen.",
     "choices": ["hadn't", "wasn't", "didn't", "hasn't"], "answer": "hadn't",
     "explain": "if S had not＋過去分詞, S would have＋過去分詞「〜でなかったら…だっただろう」（実際は凍っていた）。"},
    {"point": "ought to have＋過去分詞", "en": "Above the dam there was what ought to have ___ a deep pool.",
     "choices": ["been", "be", "being", "was"], "answer": "been",
     "explain": "ought to have been 〜「本来なら〜であるはずだった（のに実際は違う）」。"},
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
