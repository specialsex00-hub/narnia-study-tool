#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第8回（Chapter 6, part 3 / 本文 p.68〜71）の課題データを各JSONに追記する。

Chapter 6 の対訳（ナルニア国物語_対訳_Chapter6.docx）の p.68〜71。p.67〜68 にまたがる
"And it's getting colder every minute, and we've brought nothing to eat." はつないだ。
下線部訳は第8回の課題（12問）。
対訳プリントで赤太字になっている語句（授業で重要とされたもの）は必ず単語に含める。
一度きりのマージ用。同じ回の二重追加は拒否する。
"""
import json

CH = 6
ROUND = '第8回'

S = {
    'ACCOUNT': ('It is all on my account that the poor Faun has got into this trouble.',
        'かわいそうなフォーンがこんな目にあったのは、全部私のせいなの。'),
    'MEANS': ("That's what it means by comforting the Queen's enemies and fraternizing with Humans.",
        '「女王の敵に力を貸し」とか「人間と親しく交わった」とか書いてあるのは、そういう意味なのよ。'),
    'RESCUE': ('We simply must try to rescue him."',
        '何としても、タムナスさんを助け出さなくちゃ」'),
    'ALOT': ('"A lot we could do!" said Edmund, "when we haven\'t even got anything to eat!"',
        '「僕たちに何ができるっていうんだよ！」とエドマンドは言った。「食べるものさえ持ってないのに！」'),
    'SHUTUP': ('"Shut up - you!" said Peter, who was still very angry with Edmund.',
        '「黙れ――お前は！」とピーターは言った。まだエドマンドにひどく腹を立てていたのだ。'),
    'HORRID': ('"I\'ve a horrid feeling that Lu is right," said Susan.',
        '「いやな予感がするけど、ルーの言うとおりだと思うわ」とスーザンは言った。'),
    'STEP': ('"I don\'t want to go a step further and I wish we\'d never come.',
        '「これ以上一歩も進みたくないし、来なければよかったと思ってる。'),
    'WHATEVER': ('But I think we must try to do something for Mr Whatever-his-name-is - I mean the Faun."',
        'でも、なんとかさん――ええと、そのフォーンのために、何かしてあげなくちゃいけないと思うの」'),
    'WORRIED': ('"I\'m worried about having no food with us.',
        '「食べ物を持っていないのは心配だ。'),
    'VOTE': ("I'd vote for going back and getting something from the larder, only there doesn't seem to be any certainty of getting into this country again when once you've got out of it.",
        '戻って食料庫から何か取ってくるほうに賛成したいところだけど、ただ、一度この国から出てしまったら、また入ってこられるという保証はなさそうだからね。'),
    'IFONLY': ('"If only we knew where the poor chap was imprisoned!" said Peter.',
        '「かわいそうなあいつがどこに閉じ込められているのか、分かりさえすればなあ！」とピーターは言った。'),
    'TAKEN': ('Then she turned to the Robin and said, "Please, can you tell us where Tumnus the Faun has been taken to?"',
        'それからルーシーはコマドリのほうを向いて言った。「お願い、フォーンのタムナスさんがどこへ連れて行かれたか教えてくれない？」'),
    'FLEW': ('It at once flew away but only as far as to the next tree.',
        '鳥はすぐに飛び立ったが、隣の木までしか行かなかった。'),
    'PERCHED': ('There it perched and looked at them very hard as if it understood all they had been saying.',
        'そしてそこにとまると、みんなが話していたことを全部分かっているかのように、じっと四人を見つめた。'),
    'ALMOST': ('Almost without noticing that they had done so, the four children went a step or two nearer to it.',
        '四人の子どもたちは、自分たちでもほとんど気づかないうちに、鳥のほうへ一、二歩近づいていた。'),
    'REDDER': ("(You couldn't have found a robin with a redder chest or a brighter eye.)",
        '（これほど胸が赤く、目の輝いたコマドリは、どこを探しても見つからなかったでしょう。）'),
    'MEANS_US': ('"Do you know," said Lucy, "I really believe he means us to follow him."',
        '「ねえ」とルーシーは言った。「あの鳥、本当に私たちについて来てほしいんだと思うわ」'),
    'IDEA': ('"I\'ve an idea he does," said Susan.',
        '「私もそんな気がするわ」とスーザンは言った。'),
    'MIGHT': ('"Well, we might as well try it," answered Peter.',
        '「そうだね、試してみてもいいんじゃないかな」とピーターは答えた。'),
    'APPEARED': ('The Robin appeared to understand the matter thoroughly.',
        'コマドリは事情をすっかり分かっているようだった。'),
    'KEPT': ('It kept going from tree to tree, always a few yards ahead of them, but always so near that they could easily follow it.',
        'コマドリは木から木へと移っていき、いつも四人の数ヤード先にいたが、いつも簡単について行けるくらい近くにいた。'),
    'ALIGHTED': ('Wherever the Robin alighted a little shower of snow would fall off the branch.',
        'コマドリがとまるたびに、枝から雪がぱらぱらと少し落ちた。'),
    'CLOUDS': ('Presently the clouds parted overhead and the winter sun came out and the snow all around them grew dazzlingly bright.',
        'やがて頭上の雲が切れて冬の太陽が顔を出し、あたり一面の雪がまぶしいほどに輝いた。'),
    'HIGH': ('They had been travelling in this way for about half an hour, with the two girls in front, when Edmund said to Peter, "If you\'re not still too high and mighty to talk to me, I\'ve something to say which you\'d better listen to."',
        '女の子二人を先にして、こうして三十分ほど進んだころ、エドマンドがピーターに言った。「まだお高くとまって僕と口もきけないっていうんじゃなければ、聞いておいたほうがいい話があるんだけど」'),
    'HUSH': ('"Hush! Not so loud," said Edmund; "there\'s no good frightening the girls.',
        '「しっ！ そんなに大きな声を出さないで」とエドマンドは言った。「女の子たちを怖がらせてもしかたないからね。'),
    'LOWER': ('"What?" said Peter, lowering his voice to a whisper.',
        '「何のことだ？」とピーターは声をひそめてささやいた。'),
    'SIDE': ('How do we know which side that bird is on?',
        'あの鳥がどっちの味方かなんて、どうして分かる？'),
    'TRAP': ('Why shouldn\'t it be leading us into a trap?"',
        '僕たちをわなに誘い込んでいないとは言い切れないだろう？」'),
    'WRONG': ('I\'m sure a robin wouldn\'t be on the wrong side."',
        'コマドリが悪い側につくはずがないよ」'),
    'COMES': ('"If it comes to that, which is the right side?',
        '「それを言うなら、どっちが正しい側なのさ？'),
    'RIGHT': ("How do we know that the fauns are in the right and the Queen (yes, I know we've been told she's a witch) is in the wrong?",
        'フォーンたちが正しくて、女王が（うん、魔女だって聞かされてるのは知ってるよ）間違ってるなんて、どうして分かる？'),
    'SAID': ('"He said he did.',
        '「本人がそう言っただけさ。'),
    'LEAST': ('Has anyone the least idea of the way home from here?"',
        'ここから家に帰る道を、誰か少しでも分かってるの？」'),
    'SCOTT': ('"Great Scott!" said Peter.',
        '「しまった！」とピーターは言った。'),
    'DINNER': ('"And no chance of dinner either," said Edmund.',
        '「それに、夕食にありつけるあてもないしね」とエドマンドが言った。'),
    'COLDER': ("And it's getting colder every minute, and we've brought nothing to eat.",
        'それに、どんどん寒くなってくるし、食べるものも何も持ってきていないし。'),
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
    v("comfort", "（ここでは）援助する、力を貸す（ふつうは「慰める」）", 'MEANS', ["comforting"]),
    v("have a 〜 feeling that …", "…という〜な予感がする（I've a horrid feeling that 〜＝いやな予感がするけど〜）", 'HORRID', ["I've a horrid feeling that"]),
    v("Mr Whatever-his-name-is", "なんとかさん（名前を思い出せないときの言い方）", 'WHATEVER'),
    v("only（接続詞）", "ただし〜なのだが（前の内容に条件を付ける）", 'VOTE', ["only"]),
    v("certainty", "確実さ、確かな見込み（any certainty of -ing＝〜できるという保証）", 'VOTE'),
    v("chap", "（口語）やつ、男（the poor chap＝かわいそうなあいつ）", 'IFONLY'),
    v("only as far as 〜", "〜までしか（行かない）", 'FLEW', ["only as far as"]),
    v("have an idea (that) 〜", "〜という気がする（I've an idea he does＝そんな気がする）", 'IDEA', ["I've an idea"]),
    v("might as well do", "〜してもいいだろう、〜したほうがましだ", 'MIGHT', ["might as well"]),
    v("high and mighty", "偉そうな、お高くとまった", 'HIGH'),
    # --- そのほか p.68〜71 の重要表現 ---
    v("on one's account", "〜のために、〜のせいで（It is all on my account that 〜＝〜なのは全部私のせい）", 'ACCOUNT', ["on my account"]),
    v("get into trouble", "困ったことになる、面倒に巻き込まれる", 'ACCOUNT', ["got into this trouble"]),
    v("rescue", "救い出す、助け出す", 'RESCUE'),
    v("shut up", "黙る（Shut up!＝黙れ）", 'SHUTUP', ["Shut up"]),
    v("vote for -ing", "〜することに賛成する", 'VOTE', ["vote for going"]),
    v("larder", "食料庫", 'VOTE'),
    v("If only 〜!", "〜でありさえすればなあ（仮定法過去で願望）", 'IFONLY', ["If only"]),
    v("imprison", "閉じ込める、投獄する", 'IFONLY', ["imprisoned"]),
    v("perch", "（鳥が）とまる", 'PERCHED', ["perched"]),
    v("mean 人 to do", "人に〜させるつもりだ", 'MEANS_US', ["means us to follow"]),
    v("thoroughly", "すっかり、完全に", 'APPEARED'),
    v("alight", "（鳥が）舞い降りる、とまる", 'ALIGHTED', ["alighted"]),
    v("dazzlingly", "まぶしいほどに", 'CLOUDS'),
    v("had better do", "〜したほうがいい（強い忠告）", 'HIGH', ["you'd better"]),
    v("lower one's voice", "声を低くする（to a whisper＝ささやき声に）", 'LOWER', ["lowering his voice to a whisper"]),
    v("be on 〜's side", "〜の味方だ（which side that bird is on＝あの鳥がどっちの味方か）", 'SIDE', ["which side that bird is on"]),
    v("if it comes to that", "それを言うなら、そういう話なら", 'COMES', ["If it comes to that"]),
    v("be in the right / wrong", "正しい / 間違っている", 'RIGHT', ["in the right", "in the wrong"]),
    v("not have the least idea of 〜", "〜がまったく分からない（the least＝少しも）", 'LEAST', ["the least idea of"]),
    v("Great Scott!", "しまった！、なんてこった！（驚き）", 'SCOTT'),
]

# 下線部訳：第8回の課題（p.68〜71）。答えは課題の解答と同じ内容
UNDERLINE = [
    {"underline": "this", "task": None, "enHtml": "'Oh, but we can't, we can't,' said Lucy suddenly; 'Don't you see? We can't just go home, not after <u>this</u>. It is all on my account that the poor Faun has got into this trouble.'", "jp": "「ああ、でもだめよ、だめなの」とルーシーが急に言った。「分からない？ このまま家に帰るなんてできないわ。こんなことがあったあとで。かわいそうなフォーンがこんな目にあったのは、全部私のせいなの」", "note": "下線部の内容：this＝タムナスさんのほら穴が荒らされていて、タムナスさんが逮捕されたと分かったこと（告示を読んだこと）。 not after this：We can't just go home after this. を短く言い足したもの。「こんなことがあったあとでは（帰れない）」。 It is … that 〜 の強調構文：It is all on my account that 〜「〜なのは全部私のせいだ」。 on one's account：「〜のために、〜のせいで」。get into trouble：「困ったことになる」。"},
    {"underline": "That / it", "task": "下線部の内容を明らかにして訳しましょう", "enHtml": "<u>That</u>'s what <u>it</u> means by comforting the Queen's enemies and fraternizing with Humans.", "jp": "タムナスさんが私を魔女からかくまって帰り道を教えてくれたこと、それこそが、あの告示が「女王の敵に力を貸し、人間と親しく交わった」と言っている意味なのよ。", "note": "下線部の内容：That＝直前の「タムナスさんが私（ルーシー）を魔女からかくまい、帰り道を教えてくれた」ということ（He hid me from the Witch and showed me the way back.）。 it＝ほら穴に打ちつけてあった告示（the notice）。 mean A by B：「BでAを意味する、BはAのことを言っている」。what it means by 〜 で「告示が〜で意味していること」。what は関係代名詞「〜こと」。 女王の敵＝ルーシー（人間）。タムナスさんはルーシーを助けたせいで逮捕された、とルーシーは理解している。"},
    {"underline": "（全文）", "task": "この言葉を発した時のエドマンドの様子はどんな感じ？また、なぜweが斜体になっているのか？", "enHtml": "'A lot we could do!' said Edmund, 'when we haven't even got anything to eat!'", "jp": "「僕たちなんかに何ができるっていうんだよ！」とエドマンドは言った。「食べるものさえ持ってないのに！」", "note": "エドマンドの様子：ふてくされて、皮肉っぽく反対している。嘘がばれてみんなに責められた直後で不機嫌で、ルーシーの「タムナスさんを助けなくちゃ」という言葉をばかにしている。 we が斜体の理由：we を強く読ませるため。「（魔女や秘密警察が相手なのに）子どもの僕たちなんかに」と、自分たちの無力さを強調して、助けに行くのは無理だと言っている。 A lot we could do! は We could do a lot. の a lot を前に出した皮肉の言い方で、「大したことができるもんか（何もできない）」という意味。 when 〜：ここでは「〜なのに」（不満を表す）。not even 〜：「〜さえない」。"},
    {"underline": "（全文）", "task": None, "enHtml": "But I think we must try to do something for Mr. Whatever-his-name-is—I mean the Faun.", "jp": "でも、なんとかさん――ええと、そのフォーンのために、何かしてあげなくちゃいけないと思うの。", "note": "Mr Whatever-his-name-is：名前を思い出せないときの言い方で「名前は何だったかしら、の何とかさん」。ハイフンでつないで1語の名前のように使っている（what's-his-name も同じ）。 I mean：「つまり、いや」と言い直すときのことば。 スーザンはタムナスさんの名前も覚えていない（会ったこともない）が、それでも助けなければならないと考えている。"},
    {"underline": "（全文）", "task": None, "enHtml": "I'd vote for going back and getting something from the larder, only there doesn't seem to be any certainty of getting into this country again when once you've got out of it.", "jp": "戻って食料庫から何か取ってくるほうに賛成したいところだけど、ただ、一度この国から出てしまったら、また入ってこられるという保証はなさそうだからね。", "note": "I'd vote for -ing：「（できれば）〜するほうに賛成したい」。would で控えめな言い方になっている。 larder：「食料庫」。 only：接続詞で「ただし〜なのだが」（前の内容に条件を付ける）。 there doesn't seem to be any certainty of -ing：「〜できるという確かな見込みはなさそうだ」。 when once 〜：「いったん〜すると」。you は「人は誰でも」。前に洋服だんすに入っても何もなかったことがあるので、出たらもう戻れないかもしれない、ということ。"},
    {"underline": "（全文）", "task": None, "enHtml": "It at once flew away but only as far as to the next tree.", "jp": "コマドリはすぐに飛び立ったが、隣の木までしか行かなかった。", "note": "It＝コマドリ（the Robin）。at once：「すぐに」。 only as far as (to) 〜：「〜までしか（行かない）」。 近づくと飛び立つが遠くへは行かない → 子どもたちについて来させようとしている、という伏線。"},
    {"underline": "so", "task": None, "enHtml": "Almost without noticing that they had done <u>so</u>, the four children went a step or two nearer to it.", "jp": "四人の子どもたちは、自分たちでもほとんど気づかないうちに、コマドリのほうへ一、二歩近づいていた。", "note": "下線部の内容：so＝had done so で、went a step or two nearer to it（コマドリのほうへ一、二歩近づいた）ことを指す。do so は前に出た動詞句の代わり。 without -ing：「〜せずに」。almost without noticing＝ほとんど気づかずに。 had done は過去完了で、「気づく」より前に近づいていたことを表す。"},
    {"underline": "（全文）", "task": "1. 訳しましょう　2. これに対する兄姉の反応はどういうもの？", "enHtml": "'Do you know,' said Lucy, 'I really believe he means us to follow him.'", "jp": "「ねえ」とルーシーは言った。「あの鳥、本当に私たちについて来てほしいんだと思うわ」", "note": "2. 兄姉の反応：スーザン：\"I've an idea he does\"（私もそんな気がするわ）と賛成した。 ピーター：\"Well, we might as well try it\"（試してみてもいいんじゃないかな）と答え、ついて行くことにした。 mean 人 to do：「人に〜させるつもりだ」。he＝コマドリ。ルーシーは鳥を人のように he と呼んでいる。 Do you know：「ねえ、あのね」と話を切り出すことば。 might as well do：「〜してもいいだろう、〜したほうがましだ」。"},
    {"underline": "（全文）", "task": None, "enHtml": "'If you're not still too high and mighty to talk to me, I've something to say which you'd better listen to.'", "jp": "「まだお高くとまって僕と口もきけないっていうんじゃなければ、聞いておいたほうがいい話があるんだけど」", "note": "high and mighty：「偉そうな、お高くとまった」。too 〜 to do：「〜すぎて…できない」。 still：ピーターが \"Shut up - you!\" と言ってまだ怒っていることへの皮肉。 I've something＝I have something（イギリス英語では have を短縮することがある）。which の先行詞は something で、listen to which の to が後ろに残っている。 you'd better＝you had better：「〜したほうがいい」（強い忠告で、やや上から目線）。"},
    {"underline": "（全文）", "task": "1. 訳しましょう　2. これに対するピーターの答えは？", "enHtml": "How do we know which side the bird is on? Why shouldn't it be leading us into a trap?", "jp": "あの鳥がどっちの味方かなんて、どうして分かる？ 僕たちをわなに誘い込んでいないとは言い切れないだろう？（＝わなに誘い込んでいるかもしれないじゃないか）", "note": "2. ピーターの答え：\"That's a nasty idea. Still - a robin, you know. They're good birds in all the stories I've ever read. I'm sure a robin wouldn't be on the wrong side.\"（いやなことを考えるなあ。でも、コマドリだよ。今まで読んだどの物語でもコマドリはいい鳥だ。コマドリが悪い側につくはずがない） which side 〜 is on：be on 〜's side（〜の味方だ）の on が文末に残った形。 Why shouldn't it be 〜?：「なぜ〜でないはずがあるのか」→「〜していてもおかしくない」という修辞疑問。 ※課題プリントでは the bird になっているが、本文は that bird。"},
    {"underline": "that", "task": None, "enHtml": "If it comes to <u>that</u>, which is the right side?", "jp": "それを言うなら、どっちが正しい側なのさ？", "note": "下線部の内容：that＝直前のピーターの「コマドリが悪い側（the wrong side）につくはずがない」という言い分。正しい側・悪い側があるという前提の話。 if it comes to that：「それを言うなら、そういう話なら」。 エドマンドは続けて、フォーンが正しくて女王が悪いとどうして分かるのか、と言う。エドマンド自身はすでに魔女に会ってお菓子をもらっているので、魔女の側に心が傾いている。"},
    {"underline": "said", "task": "エドマンドがsaidを強調した理由は？", "enHtml": "He <u>said</u> he did.", "jp": "「本人がそう言っただけさ」（直訳：フォーンは自分がルーシーを助けたと言った）", "note": "said を強調した理由：フォーンがルーシーを助けたというのは、フォーン本人がそう言っただけで、本当かどうかは分からない、と疑いを示すため。直後に \"But how do we know?\"（でも、どうして分かる？）と続けている。 did は代動詞で saved Lucy の代わり。直前のピーターの \"The Faun saved Lucy.\" を受けている。"},
]
for u in UNDERLINE:
    u["chapter"] = CH
    u["round"] = ROUND
    if u["task"] is None:
        del u["task"]

# 読解クイズ（日本語訳を選ぶ）
QUIZ = [{"en": S[k][0], "jp": S[k][1], "chapter": CH, "round": ROUND} for k in [
    'COLDER', 'ACCOUNT', 'SHUTUP', 'STEP', 'WORRIED', 'IFONLY', 'TAKEN', 'PERCHED', 'REDDER', 'KEPT', 'ALIGHTED', 'CLOUDS', 'TRAP', 'RIGHT',
]]

COMPREHENSION = [
    {"q": "スーザンが「家に帰ったら？」と言ったときの理由に入っていないものは？",
     "choices": ["タムナスさんのことが嫌いだから", "あまり安全そうではない", "どんどん寒くなってくる", "食べるものを持ってきていない"],
     "answer": "タムナスさんのことが嫌いだから",
     "explain": "スーザンの理由は、安全そうでない・楽しくなさそう・寒くなる・食べ物がない（\"we've brought nothing to eat\"）。"},
    {"q": "ルーシーが「このまま帰れない」と言った理由は？",
     "choices": ["タムナスさんが困ったことになったのは自分のせいだから", "帰り道が分からないから", "魔女に会ってみたいから", "コマドリについて行きたいから"],
     "answer": "タムナスさんが困ったことになったのは自分のせいだから",
     "explain": "\"It is all on my account that the poor Faun has got into this trouble. He hid me from the Witch and showed me the way back.\""},
    {"q": "ルーシーの「助けなくちゃ」に対して、エドマンドはどう言ったか？",
     "choices": ["食べるものもないのに、僕たちに何ができるのかと皮肉を言った", "すぐに賛成した", "自分が先頭に立つと言った", "魔女に頼もうと言った"],
     "answer": "食べるものもないのに、僕たちに何ができるのかと皮肉を言った",
     "explain": "\"A lot we could do! … when we haven't even got anything to eat!\" ピーターに \"Shut up - you!\" と言われる。"},
    {"q": "ピーターが食料を取りに戻るのをためらった理由は？",
     "choices": ["一度出たら、またこの国に入れる保証がないから", "マクレディ夫人に見つかるから", "食料庫に鍵がかかっているから", "時間がかかりすぎるから"],
     "answer": "一度出たら、またこの国に入れる保証がないから",
     "explain": "\"only there doesn't seem to be any certainty of getting into this country again when once you've got out of it.\""},
    {"q": "ルーシーがコマドリに頼んだことは？",
     "choices": ["タムナスさんがどこへ連れて行かれたか教えてほしい", "家への帰り道を教えてほしい", "食べ物を持ってきてほしい", "魔女のところへ案内してほしい"],
     "answer": "タムナスさんがどこへ連れて行かれたか教えてほしい",
     "explain": "\"Please, can you tell us where Tumnus the Faun has been taken to?\""},
    {"q": "コマドリはどのように子どもたちを導いたか？",
     "choices": ["いつも数ヤード先の木にとまり、簡単について行ける近さを保った", "空高く飛んで、遠くから合図をした", "地面を歩いて道を示した", "歌を歌って方向を教えた"],
     "answer": "いつも数ヤード先の木にとまり、簡単について行ける近さを保った",
     "explain": "\"always a few yards ahead of them, but always so near that they could easily follow it.\""},
    {"q": "エドマンドがピーターに小声で話した心配は？",
     "choices": ["何も知らない鳥について行くのは、わなかもしれない", "女の子たちが疲れている", "雪がまた降りそうだ", "コマドリが速すぎる"],
     "answer": "何も知らない鳥について行くのは、わなかもしれない",
     "explain": "\"We're following a guide we know nothing about. How do we know which side that bird is on? Why shouldn't it be leading us into a trap?\""},
    {"q": "エドマンドが最後に持ち出した「もう一つのこと」は？",
     "choices": ["ここから家に帰る道を誰も知らないこと", "フォーンが嘘つきであること", "魔女が近くにいること", "コマドリが話せないこと"],
     "answer": "ここから家に帰る道を誰も知らないこと",
     "explain": "\"Has anyone the least idea of the way home from here?\" ピーターは \"Great Scott! … I hadn't thought of that.\""},
]
for c in COMPREHENSION:
    c["chapter"] = CH
    c["round"] = ROUND

GRAMMAR = [
    {"point": "It is … that 〜（強調構文）", "en": "It is all on my account ___ the poor Faun has got into this trouble.",
     "choices": ["that", "which", "what", "why"], "answer": "that",
     "explain": "It is A that 〜「〜なのはAだ」。A＝all on my account（全部私のせい）を強調している。"},
    {"point": "mean A by B（BでAを意味する）", "en": "That's what it means ___ comforting the Queen's enemies and fraternizing with Humans.",
     "choices": ["by", "for", "with", "to"], "answer": "by",
     "explain": "mean A by B「BでAを意味する」。what it means by 〜＝告示が〜で言っていること。"},
    {"point": "I wish＋仮定法過去完了", "en": "\"I don't want to go a step further and I wish we'd never ___.\"",
     "choices": ["come", "came", "coming", "to come"], "answer": "come",
     "explain": "I wish S had＋過去分詞「〜しなければよかった（過去への後悔）」。we'd＝we had、come の過去分詞は come。"},
    {"point": "vote for -ing（〜に賛成する）", "en": "I'd vote for ___ back and getting something from the larder.",
     "choices": ["going", "go", "to go", "gone"], "answer": "going",
     "explain": "前置詞 for の後なので動名詞。going back and getting と2つの動名詞が and で並ぶ。"},
    {"point": "If only＋仮定法過去（〜ならなあ）", "en": "\"If only we ___ where the poor chap was imprisoned!\" said Peter.",
     "choices": ["knew", "know", "will know", "known"], "answer": "knew",
     "explain": "If only S＋過去形「〜でありさえすればなあ」（現在の事実と反対の願望）。"},
    {"point": "as if＋仮定法（まるで〜のように）", "en": "There it perched and looked at them very hard as if it ___ all they had been saying.",
     "choices": ["understood", "understands", "will understand", "understanding"], "answer": "understood",
     "explain": "as if の後は仮定法過去（過去形）。「まるで全部分かっているかのように」。"},
    {"point": "mean 人 to do（人に〜させるつもりだ）", "en": "\"I really believe he means us ___ follow him.\"",
     "choices": ["to", "for", "that", "of"], "answer": "to",
     "explain": "mean 人 to do「人に〜させるつもりだ」。he＝コマドリ。"},
    {"point": "might as well do", "en": "\"Well, we might as well ___ it,\" answered Peter.",
     "choices": ["try", "to try", "trying", "tried"], "answer": "try",
     "explain": "might as well＋動詞の原形「〜してもいいだろう」。助動詞の後なので原形。"},
    {"point": "so … that 〜（とても…なので〜）", "en": "It kept going from tree to tree, always a few yards ahead of them, but always ___ near that they could easily follow it.",
     "choices": ["so", "such", "too", "very"], "answer": "so",
     "explain": "so＋形容詞＋that 〜「とても…なので〜」。such は名詞を伴う（such a 〜 that）。"},
    {"point": "had better do", "en": "I've something to say which you'd better ___ to.",
     "choices": ["listen", "to listen", "listening", "listened"], "answer": "listen",
     "explain": "had better＋動詞の原形「〜したほうがいい」。you'd better＝you had better。"},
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
