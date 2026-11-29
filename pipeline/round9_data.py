#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第9回（Chapter 7, part 1 / 本文 p.72〜75）の課題データを各JSONに追記する。

Chapter 7 の対訳（ナルニア国物語_対訳_Chapter7.docx）の p.72〜75。p.74〜75 にまたがる
"All keep close together." はつないだ。
下線部訳は第9回の課題（13問）。
対訳プリントで赤太字になっている語句（授業で重要とされたもの）は必ず単語に含める。
一度きりのマージ用。同じ回の二重追加は拒否する。
"""
import json

CH = 7
ROUND = '第9回'

S = {
    'HAD': ('And so it had - right out of sight.',
        '確かにそのとおりで――すっかり見えなくなっていた。'),
    'WHAT': ('"And now what are we to do?" said Edmund, giving Peter a look which was as much as to say, "What did I tell you?"',
        '「さあ、これからどうするんだい？」とエドマンドは言って、「だから言っただろう？」と言わんばかりの目つきでピーターを見た。'),
    'MOVING': ('"There\'s something moving among the trees over there to the left."',
        '「あそこの左のほうの木の間で、何かが動いてるの」'),
    'STARED': ('They all stared as hard as they could, and no one felt very comfortable.',
        'みんなは精いっぱい目をこらして見つめたが、誰もあまりいい気持ちはしなかった。'),
    'NERVOUS': ('"What is it?" asked Lucy, trying very hard not to sound nervous.',
        '「何なの？」と、ルーシーはびくびくした声にならないよう一生懸命こらえながら尋ねた。'),
    'DODGING': ('"Whatever it is," said Peter, "it\'s dodging us.',
        '「何にしても」とピーターは言った。「僕たちを避けているんだ。'),
    'SEEN': ('It\'s something that doesn\'t want to be seen."',
        '見られたくない何かなんだよ」'),
    'REALIZED': ('And then, though nobody said it out loud, everyone suddenly realized the same fact that Edmund had whispered to Peter at the end of the last chapter.',
        'そしてそのとき、誰も口には出さなかったが、みんなが急に、前の章の終わりでエドマンドがピーターにささやいたのと同じことに気づいた。'),
    'LOST': ('They were lost.',
        '自分たちは道に迷っていたのだ。'),
    'FACE': ('They all saw it this time, a whiskered furry face which had looked out at them from behind a tree.',
        '今度はみんなにも見えた。ひげの生えた毛むくじゃらの顔が、木の後ろから子どもたちをのぞいていたのだ。'),
    'DRAW': ("But this time it didn't immediately draw back.",
        'でも今度は、すぐには引っ込まなかった。'),
    'PAW': ('Instead, the animal put its paw against its mouth just as humans put their finger on their lips when they are signalling to you to be quiet.',
        'その代わりに、その動物は、人間が静かにしてと合図するときに唇に指を当てるのとちょうど同じように、前足を口に当てた。'),
    'DISAPPEARED': ('Then it disappeared again.',
        'それから、また姿を消した。'),
    'BREATH': ('The children all stood holding their breath.',
        '子どもたちはみな、息をひそめて立っていた。'),
    'STRANGER': ('A moment later the stranger came out from behind the tree, glanced all round as if it were afraid someone was watching, said, "Hush", made signs to them to join it in the thicker bit of wood where it was standing, and then once more disappeared.',
        '少しすると、その見知らぬ動物は木の後ろから出てきて、誰かに見られていないか心配しているかのようにあたりをさっと見回し、「しっ」と言って、自分が立っている木の茂った所まで来るよう身ぶりで合図し、それからまた姿を消した。'),
    'WARN': ('"It wants us to go to it," said Susan, "and it is warning us not to make a noise."',
        '「こっちに来てほしいのね」とスーザンは言った。「それに、音を立てないようにって注意してるわ」'),
    'QUESTION': ('"The question is, are we to go to it or not?',
        '「問題は、行くべきかどうかだ。'),
    'KNOW': ('"Yes, but how do we know?" said Edmund.',
        '「そうかもしれないけど、どうして分かるのさ？」とエドマンドは言った。'),
    'RISK': ('"Shan\'t we have to risk it?" said Susan.',
        '「思い切ってやってみるしかないんじゃない？」とスーザンは言った。'),
    'NOGOOD': ('"I mean, it\'s no good just standing here and I feel I want some dinner."',
        '「つまり、ここにただ突っ立っていてもしかたないし、私、夕食が食べたくなってきたもの」'),
    'BECKONED': ('At this moment the Beaver again popped its head out from behind the tree and beckoned earnestly to them.',
        'ちょうどそのとき、ビーバーがまた木の後ろからひょいと頭を出し、子どもたちに熱心に手招きした。'),
    'TRY': ('"Come on," said Peter, "let\'s give it a try.',
        '「よし」とピーターは言った。「行ってみよう。'),
    'KEEP': ('All keep close together.',
        'みんな、くっついて離れないように。'),
    'MATCH': ('We ought to be a match for one beaver if it turns out to be an enemy."',
        'もし敵だと分かっても、ビーバー一匹くらいなら僕たちでかなうはずだ」'),
    'WALKED': ('So the children all got close together and walked up to the tree and in behind it, and there, sure enough, they found the Beaver; but it still drew back, saying to them in a hoarse throaty whisper, "Further in, come further in.',
        'そこで子どもたちはみな身を寄せ合って木のところまで歩いて行き、その後ろに回り込んだ。すると思ったとおり、そこにビーバーがいた。でもビーバーはまだ後ずさりしながら、のどの奥からしわがれたささやき声で言った。「もっと奥へ、もっと奥へ来てください。'),
    'OPEN': ('We\'re not safe in the open!"',
        '開けた所では安全じゃないんです！」'),
    'ONLY': ('Only when it had led them into a dark spot where four trees grew so close together that their boughs met and the brown earth and pine needles could be seen underfoot because no snow had been able to fall there, did it begin to talk to them.',
        '四本の木がとても近くに生えていて枝が重なり合い、雪が降り込めなかったので足もとに茶色の土と松葉が見えている暗い場所まで子どもたちを連れて来て、ようやくビーバーは話し始めた。'),
    'ADAM': ('"Are you the Sons of Adam and the Daughters of Eve?" it said.',
        '「あなたがたは、アダムの息子たちとイブの娘たちですか？」とビーバーは言った。'),
    'AFRAID': ('"Why, who are you afraid of?" said Peter.',
        '「えっ、誰をこわがっているんですか？」とピーターは言った。'),
    'BUT': ('"There\'s no one here but ourselves."',
        '「ここには僕たちしかいませんよ」'),
    'LISTENING': ('"They\'re always listening.',
        '「木はいつも聞き耳を立てているんです。'),
    'BETRAY': ('Most of them are on our side, but there are trees that would betray us to her; you know who I mean," and it nodded its head several times.',
        'ほとんどは私たちの味方ですが、私たちをあの女に売り渡しかねない木もあるんです。誰のことかお分かりでしょう」そう言って、ビーバーは何度かうなずいた。'),
    'SIDES': ('"If it comes to talking about sides," said Edmund, "how do we know you\'re a friend?"',
        '「味方がどうのという話になるなら」とエドマンドは言った。「あなたが味方だって、どうして分かるんですか？」'),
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
    v("be to do", "〜すべきだ、〜することになっている（what are we to do?＝私たちはどうすればいいのか）", 'WHAT', ["are we to do"]),
    v("dodge", "（さっと）身をかわす、避ける", 'DODGING', ["dodging"]),
    v("disappear", "姿を消す、見えなくなる", 'DISAPPEARED', ["disappeared"]),
    v("thick", "（木などが）茂った、密集した（the thicker bit of wood＝木がもっと茂った所）", 'STRANGER', ["thicker"]),
    v("risk", "思い切ってやってみる、危険を冒す（risk it＝一か八かやってみる）", 'RISK', ["risk"]),
    v("keep close together", "くっついて離れないでいる", 'KEEP', ["keep close together"]),
    v("be a match for 〜", "〜に匹敵する、〜に負けない（ought to be a match for one beaver＝ビーバー一匹くらいならかなうはずだ）", 'MATCH', ["a match for"]),
    v("walk up to 〜", "〜のところまで歩いて行く", 'WALKED', ["walked up to"]),
    v("in behind 〜", "〜の後ろの奥へ（walked … in behind it＝木の後ろに回り込んだ）", 'WALKED', ["in behind it"]),
    v("further in", "もっと奥へ", 'WALKED', ["Further in"]),
    v("meet（枝などが）", "触れ合う、重なり合う（their boughs met＝枝が重なり合っていた）", 'ONLY', ["met"]),
    v("you know who I mean", "誰のことか分かるでしょう（名前を口にせずにほのめかす言い方）", 'BETRAY'),
    v("side", "味方、（対立する）側（If it comes to talking about sides＝味方がどうのという話になるなら）", 'SIDES', ["sides"]),
    # --- そのほか p.72〜75 の重要表現 ---
    v("out of sight", "見えない所へ（right out of sight＝すっかり見えなくなって）", 'HAD'),
    v("give 人 a look", "人を（ある目つきで）見る", 'WHAT', ["giving Peter a look"]),
    v("as much as to say 〜", "まるで〜と言わんばかりに", 'WHAT', ["as much as to say"]),
    v("What did I tell you?", "だから言ったじゃないか", 'WHAT'),
    v("as hard as one can", "精いっぱい、できるだけ一生懸命", 'STARED', ["as hard as they could"]),
    v("sound nervous", "びくびくした声に聞こえる（sound＋形容詞＝〜に聞こえる）", 'NERVOUS', ["sound nervous"]),
    v("out loud", "声に出して", 'REALIZED'),
    v("be lost", "道に迷っている", 'LOST', ["were lost"]),
    v("draw back", "引っ込む、後ずさりする", 'DRAW'),
    v("signal to 人 to do", "人に〜するよう合図する", 'PAW', ["signalling to you to be quiet"]),
    v("hold one's breath", "息をひそめる、息を止める", 'BREATH', ["holding their breath"]),
    v("glance", "ちらっと見る（glanced all round＝あたりをさっと見回した）", 'STRANGER', ["glanced"]),
    v("make signs to 人 to do", "人に〜するよう身ぶりで合図する", 'STRANGER', ["made signs to them to join"]),
    v("warn 人 not to do", "人に〜しないよう注意する", 'WARN', ["warning us not to make a noise"]),
    v("it's no good -ing", "〜してもむだだ、しかたない", 'NOGOOD', ["it's no good just standing"]),
    v("beckon (to 人)", "（人に）手招きする", 'BECKONED', ["beckoned earnestly to them"]),
    v("give it a try", "試しにやってみる", 'TRY'),
    v("sure enough", "思ったとおり、案の定", 'WALKED'),
    v("in the open", "（さえぎるもののない）開けた所で、野外で", 'OPEN'),
    v("Only when 〜, did …", "〜して初めて…した（only＋副詞節が文頭に来ると倒置）", 'ONLY', ["Only when", "did it begin"]),
    v("bough", "大枝", 'ONLY', ["boughs"]),
    v("underfoot", "足もとに", 'ONLY'),
    v("betray A to B", "Aを裏切ってBに売り渡す", 'BETRAY', ["betray us to her"]),
]

# 下線部訳：第9回の課題（p.72〜75）。答えは課題の解答と同じ内容
UNDERLINE = [
    {"underline": "had", "task": None, "enHtml": "And so it <u>had</u>—right out of sight.", "jp": "確かにそのとおりで、コマドリはすっかり見えなくなっていた。", "note": "had は代動詞で had flown away の代わり。直前のルーシーの \"It's flown away.\"（飛んで行っちゃった）を受けている。 And so it had：「確かにそうだった」（so＋主語＋助動詞で、相手の言葉を認める形）。So had I（私もそうだ）は語順が違うので区別する。 right：「すっかり、まったく」と強める副詞。out of sight：「見えない所へ」。"},
    {"underline": "（全文）", "task": None, "enHtml": "'And now what are we to do?' said Edmund, giving Peter a look which was as much as to say 'What did I tell you?'", "jp": "「さあ、これからどうするんだい？」とエドマンドは言って、「だから言っただろう？」と言わんばかりの目つきでピーターを見た。", "note": "be to do：「〜すべきだ」。what are we to do?＝私たちはどうすればいいのか。 giving Peter a look は分詞構文（〜しながら）。give 人 a look：「人を（ある目つきで）見る」。 as much as to say 〜：「まるで〜と言わんばかりの」。 What did I tell you?：「だから言ったじゃないか」。前の章でエドマンドが「何も知らない鳥について行くのはわなかもしれない」と言っていたのに、そのコマドリがいなくなったから。 ※課題プリントでは giving Peter look になっているが、本文は giving Peter a look。"},
    {"underline": "Edmund had whispered to Peter at the end of the last chapter", "task": "1. 訳しましょう　2. 下線部の内容を具体的に確認しましょう", "enHtml": "And then, though nobody said it out loud, everyone suddenly realized the same fact that <u>Edmund had whispered to Peter at the end of the last chapter</u>.", "jp": "そしてそのとき、誰も口には出さなかったが、みんなが急に、前の章の終わりでエドマンドがピーターにささやいたのと同じことに気づいた。", "note": "2. 下線部の内容：前の章の終わりでエドマンドがピーターにささやいた \"Has anyone the least idea of the way home from here?\"（ここから家に帰る道を、誰か少しでも分かってるの？）。つまり「帰り道が分からない＝自分たちは道に迷っている」ということ。直後の They were lost. がそれ。 though 〜：「〜だけれども」。out loud：「声に出して」。 the same fact that 〜 の that は関係代名詞（whispered の目的語）。had whispered は過去完了で、気づいた時より前のこと。 ※課題プリントでは An then になっているが、本文は And then。"},
    {"underline": "（全文）", "task": "その陰に隠れていたものは子供達に向かって何をした？", "enHtml": "'It's—it's a kind of animal.'", "jp": "「それは――何かの動物よ」", "note": "子どもたちに向かってしたこと：①木の後ろから子どもたちのほうをのぞいた（a whiskered furry face which had looked out at them from behind a tree）。②今度はすぐには引っ込まず、人間が「静かに」と合図するときに唇に指を当てるのと同じように、前足を口に当てた（＝静かにしてという合図）。③それからまた姿を消した。 just as 〜：「ちょうど〜するように」。signal to 人 to do：「人に〜するよう合図する」。"},
    {"underline": "made signs to them to join it", "task": "下線部と同じことを意味する別の表現をこのページから抜き出しなさい", "enHtml": "[It] <u>made signs to them to join it</u> in the thicker bit of wood where it was standing, and then once more disappeared.", "jp": "（ビーバーは）自分が立っている木の茂った所へ来るよう子どもたちに身ぶりで合図し、それからまた姿を消した。", "note": "答え：beckoned (earnestly) to them（〔熱心に〕手招きした）。p.74 の At this moment the Beaver again popped its head out from behind the tree and beckoned earnestly to them. から。 make signs to 人 to do：「人に〜するよう身ぶりで合図する」。join：「〜のところへ行く、〜に加わる」。 beckon (to 人)：「（人に）手招きする」。 the thicker bit of wood：「木がもっと茂った所」。"},
    {"underline": "know", "task": "エドモンドはknowを強調してどう言うことを訴えているか？", "enHtml": "Yes, but how do we <u>know</u>?", "jp": "「そうかもしれないけど、（いいビーバーだって）どうして分かるのさ？」", "note": "know を強調した理由：直前のルーシーは \"I think it's a nice beaver\"（いいビーバーだと思う）と言った。エドマンドは、それは「思う（think）」だけで、本当にいいビーバーだと「分かる（know）」わけではない、確かめようがないだろう、と訴えている。 think と know を対比して、ビーバーを信用するのは危ないと言っている（前の章の \"How do we know which side that bird is on?\" と同じ疑い方）。"},
    {"underline": "it", "task": None, "enHtml": "'Shan't we have to risk <u>it</u>?'", "jp": "「思い切って（ビーバーのところへ）行ってみるしかないんじゃない？」", "note": "下線部の内容：it＝信用できるかどうか分からないビーバーのところへ行ってみること。 risk it：「思い切ってやってみる、一か八かやってみる」。 Shan't we have to 〜?：「〜しなければならないのではないか」と同意を求める否定疑問。shan't＝shall not（イギリス英語）。 スーザンは続けて、ここに突っ立っていてもしかたないし、夕食も食べたいと言っている。"},
    {"underline": "（全文）", "task": None, "enHtml": "'Let's give it a try. All keep close together. We ought to be a match for one beaver if it turns out to be an enemy.'", "jp": "「行ってみよう。みんな、くっついて離れないように。もし敵だと分かっても、ビーバー一匹くらいなら僕たちでかなうはずだ」", "note": "give it a try：「試しにやってみる」。keep close together：「くっついて離れないでいる」。 ought to：ここでは「〜のはずだ」（推量）。 be a match for 〜：「〜に匹敵する、〜に負けない」。turn out to be 〜：「〜だと分かる」。 ※課題プリントでは a much になっているが、本文は a match。"},
    {"underline": "in behind it", "task": None, "enHtml": "So the children all got close together and walked up to the tree and <u>in behind it</u>, and there, sure enough, they found the Beaver.", "jp": "そこで子どもたちはみな身を寄せ合って木のところまで歩いて行き、その後ろへ回り込んだ。すると思ったとおり、そこにビーバーがいた。", "note": "walked up to the tree and (walked) in behind it：walked を2つの句で共有している。 in behind it：「木の後ろの奥へ（入って）」。in（中へ）と behind it（木の後ろへ）が組み合わさっている。it＝the tree。 sure enough：「思ったとおり、案の定」。"},
    {"underline": "（全文）", "task": None, "enHtml": "We're not safe in the open!", "jp": "開けた所では安全じゃないんです！", "note": "the open：名詞で「（さえぎるもののない）開けた場所、野外」。in the open＝開けた所で。 開けた所だと魔女やその手下に見つかるおそれがある。ビーバーはこのあと、木でさえ聞き耳を立てていると言う。"},
    {"underline": "（全文）", "task": None, "enHtml": "Only when it had led them into a dark spot where four trees grew so close together that their boughs met and the brown earth and pine needles could be seen underfoot because no snow had been able to fall there, did it begin to talk to them.", "jp": "四本の木がとても近くに生えていて枝が重なり合い、雪が降り込めなかったので足もとに茶色の土と松葉が見えている暗い場所まで子どもたちを連れて来て、ようやくビーバーは話し始めた。", "note": "Only when 〜, did it begin …：only＋副詞節が文の頭に来たので、主節が疑問文の語順（did it begin）になる倒置。「〜して初めて…した」。 where 〜 は a dark spot を説明する関係副詞。so close together that 〜：「とても近いので〜」。 bough：「大枝」。pine needles：「松葉」。underfoot：「足もとに」。"},
    {"underline": "（全文）", "task": "1. herとは誰のことか？　2. それぞれ斜体になっている部分はどのようなことを強調しているのか？", "enHtml": "Most of them are on our side, but there <i>are</i> trees that would betray us to <i>her</i>.", "jp": "「ほとんどは私たちの味方ですが、私たちをあの女に売り渡しかねない木も、いるにはいるんです」", "note": "1. her：白い魔女（ナルニアの女王を名乗るジェイディス）。ビーバーは名前を口にせず、直後に \"you know who I mean\"（誰のことかお分かりでしょう）と言ってうなずいている。 2. 斜体の部分：are＝「ほとんどは味方だが、裏切る木も確かにいる」と、そういう木が実際にいることを強調している（だから用心しなければならない）。her＝名前を出さずに「あの女に」と言い、誰のことかを強くほのめかしている。名前を口にするのもはばかられるほど恐ろしい相手だということ。 be on 〜's side：「〜の味方だ」。betray A to B：「Aを裏切ってBに売り渡す（知らせる）」。would は「〜しかねない」。"},
    {"underline": "（全文）", "task": None, "enHtml": "'If it comes to talking about sides,' said Edmund, 'how do we know you're a friend?'", "jp": "「味方がどうのという話になるなら」とエドマンドは言った。「あなたが味方だって、どうして分かるんですか？」", "note": "if it comes to 〜：「〜ということになれば、〜の話なら」（第8回の If it comes to that と同じ形）。 talking about sides は、ビーバーの \"Most of them are on our side\" を受けている。エドマンドは前の章からずっと「どうして分かるのか」と疑い続けている。 ※課題プリントでは you're friend になっているが、本文は you're a friend。"},
]
for u in UNDERLINE:
    u["chapter"] = CH
    u["round"] = ROUND
    if u["task"] is None:
        del u["task"]

# 読解クイズ（日本語訳を選ぶ）
QUIZ = [{"en": S[k][0], "jp": S[k][1], "chapter": CH, "round": ROUND} for k in [
    'MOVING', 'STARED', 'NERVOUS', 'SEEN', 'FACE', 'DRAW', 'PAW', 'BREATH', 'WARN', 'QUESTION', 'NOGOOD', 'BECKONED', 'ADAM', 'BUT', 'LISTENING',
]]

COMPREHENSION = [
    {"q": "女の子たちが急に「あっ！」と叫んで立ち止まったのはなぜ？",
     "choices": ["コマドリが飛んで行って見えなくなったから", "ビーバーが目の前に現れたから", "魔女のそりの音が聞こえたから", "雪が急に降り出したから"],
     "answer": "コマドリが飛んで行って見えなくなったから",
     "explain": "\"The robin. It's flown away.\" And so it had - right out of sight."},
    {"q": "コマドリがいなくなったとき、エドマンドはピーターをどんな目つきで見たか？",
     "choices": ["「だから言っただろう？」と言わんばかりの目つき", "助けを求めるような目つき", "申し訳なさそうな目つき", "うれしそうな目つき"],
     "answer": "「だから言っただろう？」と言わんばかりの目つき",
     "explain": "giving Peter a look which was as much as to say, \"What did I tell you?\" 前の章で、知らない鳥について行くのはわなかもしれないと言っていた。"},
    {"q": "子どもたちが口には出さずに、みんな急に気づいたことは？",
     "choices": ["自分たちが道に迷っていること", "ビーバーが味方であること", "タムナスさんが近くにいること", "夕食の時間が過ぎていること"],
     "answer": "自分たちが道に迷っていること",
     "explain": "everyone suddenly realized the same fact that Edmund had whispered to Peter … They were lost."},
    {"q": "木の後ろから顔を出した動物は、まずどんな合図をしたか？",
     "choices": ["前足を口に当てて「静かに」と合図した", "しっぽを振って「ついて来い」と合図した", "大声で「逃げろ」と叫んだ", "前足で帰り道を指した"],
     "answer": "前足を口に当てて「静かに」と合図した",
     "explain": "the animal put its paw against its mouth just as humans put their finger on their lips when they are signalling to you to be quiet."},
    {"q": "ピーターがその動物をビーバーだと分かった決め手は？",
     "choices": ["しっぽが見えたこと", "鳴き声が聞こえたこと", "ルーシーが教えてくれたこと", "足あとを見つけたこと"],
     "answer": "しっぽが見えたこと",
     "explain": "\"I know what it is,\" said Peter; \"it's a beaver. I saw the tail.\""},
    {"q": "スーザンがビーバーのところへ行こうと言った理由に入っていないものは？",
     "choices": ["ビーバーが味方だと確かめられたから", "ここに突っ立っていてもしかたないから", "夕食が食べたくなってきたから", "思い切ってやってみるしかないから"],
     "answer": "ビーバーが味方だと確かめられたから",
     "explain": "\"Shan't we have to risk it? … it's no good just standing here and I feel I want some dinner.\" 味方かどうかはまだ分からない。"},
    {"q": "ビーバーが話し始めたのはどんな場所に来てから？",
     "choices": ["四本の木の枝が重なり合い、雪が積もっていない暗い場所", "開けた明るい雪原", "ビーバーのダムの上", "タムナスさんのほら穴の前"],
     "answer": "四本の木の枝が重なり合い、雪が積もっていない暗い場所",
     "explain": "Only when it had led them into a dark spot where four trees grew so close together that their boughs met … did it begin to talk to them."},
    {"q": "ビーバーが「ここでさえ安全じゃない」と言ったのはなぜ？",
     "choices": ["木がいつも聞き耳を立てていて、中には魔女に告げ口する木もいるから", "魔女がすぐ近くに隠れているから", "雪がまた降り出しそうだから", "ほかの動物たちが見張っているから"],
     "answer": "木がいつも聞き耳を立てていて、中には魔女に告げ口する木もいるから",
     "explain": "\"There are the trees … They're always listening. Most of them are on our side, but there are trees that would betray us to her.\""},
]
for c in COMPREHENSION:
    c["chapter"] = CH
    c["round"] = ROUND

GRAMMAR = [
    {"point": "be to do（〜すべきだ）", "en": "\"And now what are we ___ do?\" said Edmund.",
     "choices": ["to", "for", "going", "will"], "answer": "to",
     "explain": "be to do「〜すべきだ、〜することになっている」。what are we to do?＝私たちはどうすればいいのか。"},
    {"point": "as hard as S can（できるだけ〜）", "en": "They all stared as hard as they ___, and no one felt very comfortable.",
     "choices": ["could", "can", "were", "did"], "answer": "could",
     "explain": "as … as S can「できるだけ…」。過去の話なので can → could。"},
    {"point": "try not to do（〜しないようにする）", "en": "\"What is it?\" asked Lucy, trying very hard ___ sound nervous.",
     "choices": ["not to", "to not be", "not", "no to"], "answer": "not to",
     "explain": "不定詞の否定は not を to の前に置く：not to do「〜しないように」。"},
    {"point": "受動態の不定詞 to be＋過去分詞", "en": "It's something that doesn't want to be ___.",
     "choices": ["seen", "seeing", "see", "saw"], "answer": "seen",
     "explain": "want to be seen「見られたい」。be＋過去分詞で受け身。"},
    {"point": "as if＋仮定法（まるで〜のように）", "en": "The stranger glanced all round as if it ___ afraid someone was watching.",
     "choices": ["were", "is", "be", "has been"], "answer": "were",
     "explain": "as if の後は仮定法過去。主語が it でも be 動詞は were を使える（口語では was も）。"},
    {"point": "warn 人 not to do", "en": "\"It wants us to go to it,\" said Susan, \"and it is warning us ___ make a noise.\"",
     "choices": ["not to", "to not", "don't", "no"], "answer": "not to",
     "explain": "warn 人 not to do「人に〜しないよう注意する」。"},
    {"point": "it's no good -ing（〜してもむだだ）", "en": "\"I mean, it's no good just ___ here and I feel I want some dinner.\"",
     "choices": ["standing", "stand", "to stand", "stood"], "answer": "standing",
     "explain": "It's no good -ing「〜してもむだだ」。good の後は動名詞。"},
    {"point": "ought to（〜のはずだ）", "en": "We ought ___ be a match for one beaver if it turns out to be an enemy.",
     "choices": ["to", "for", "be", "that"], "answer": "to",
     "explain": "ought to＋動詞の原形。ここでは「〜のはずだ」（推量）。"},
    {"point": "only＋副詞節が文頭 → 倒置", "en": "Only when it had led them into a dark spot ___ it begin to talk to them.",
     "choices": ["did", "it did", "was", "had"], "answer": "did",
     "explain": "Only when 〜 が文頭に来ると、主節は疑問文の語順（did＋主語＋原形）になる。「〜して初めて…した」。"},
    {"point": "so … that 〜（とても…なので〜）", "en": "Four trees grew ___ close together that their boughs met.",
     "choices": ["so", "such", "too", "very"], "answer": "so",
     "explain": "so＋形容詞・副詞＋that 〜「とても…なので〜」。"},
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
