#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""「今までの小テスト」の単語を data.json の vocab に追記する（round="小テスト"）。

ユーザーが撮った小テストの写真（2026-12-19、IMG_4274〜4281）と 第10回小テスト.docx から作った。
プリントの回の表記がずれていた（「第2回」が2枚あるなど）ので、出題範囲の本文のページ順に並べ直して
kt＝1〜9 と付け直した。printed はプリントに印刷されていた回。
  kt1 第1回 p.52〜53 / kt2 第2回 p.54〜55 / kt3 第2回(2枚目) p.56〜57 / kt4 第4回 p.57〜58
  kt5 第6回 p.62〜64 / kt6 第3回 p.65〜67 / kt7 第8回 p.68〜71 / kt8 第9回 p.72〜75 / kt9 第10回 p.76〜80
答えは先生の赤字の正解（第10回は未採点なので本文から）。enHtml は小テストの文（答えを入れた形）。
gloss の（＝…）は、選択問題の正しい選択肢。
一度きりのマージ用。二重追加は拒否する。
"""
import json

ROUND = '小テスト'
KT = {1: ('第1回', 5), 2: ('第2回', 5), 3: ('第2回', 5), 4: ('第4回', 5),
      5: ('第6回', 6), 6: ('第3回', 6), 7: ('第8回', 6), 8: ('第9回', 7), 9: ('第10回', 7)}

ITEMS = [
    # kt, term, gloss, 文（[ ] の所に印）, 文の訳
    (1, "go on to do", "続けて〜する（went on to say＝続けて言った）", "He [went on] to say 'There she goes again.'", "彼は続けて「ほら、また始まった」と言った。"),
    (1, "for fun", "冗談で、面白半分で", "He did it just [for fun].", "彼はただ面白半分でそれをやった。"),
    (1, "out of spite", "意地悪で", "You did it simply [out of spite].", "あなたはただ意地悪でそれをやったのよ。"),
    (1, "the point", "要点、肝心な点（＝the main idea）", "That is [the point].", "そこが肝心な点だ。"),
    (1, "beastly", "ひどく意地悪な（＝unkind）", "You have been perfectly [beastly] to her.", "君は彼女に本当にひどい態度をとってきた。"),
    (1, "be taken aback", "驚く、面くらう（＝was surprised）", "He [was taken aback].", "彼はぎょっとした。"),

    (2, "get beyond 人", "人の手に負えなくなる", "It is [getting beyond] us.", "私たちの手に負えなくなってきている。"),
    (2, "at 人's disposal", "人の思いどおりになる、自由に使ってよい", "He was quite [at their disposal].", "彼は、何でも子どもたちの力になるつもりだった。"),
    (2, "the last thing 〜", "思いもよらないこと（the last thing they expected＝まったく予想しなかったこと）", "He said [the last thing] they expected.", "彼は、子どもたちが思いもよらなかったことを言った。"),
    (2, "deserve consideration", "考える価値がある", "That is a point which certainly [deserves consideration].", "それは確かに考えてみる価値のある点だ。"),
    (2, "regard A as B", "AをBとみなす", "Do you [regard] him [as] reliable?", "彼を信頼できると思いますか？"),
    (2, "in general", "一般的に、基本的には", "[In general], I would trust Lucy.", "基本的には、ルーシーを信じますね。"),
    (2, "pull oneself together", "気を取り直す、落ち着きを取り戻す（＝recovered her self-control）", "Susan [pulled herself together].", "スーザンは気を取り直した。"),
    (2, "charge", "非難、告発（＝accusation）", "A [charge] of lying against someone whom you always trust is a very serious thing.", "いつも信頼している人を嘘つきだと責めるのは、とても重大なことだ。"),
    (2, "good（名詞）", "役に立つこと、利益（＝benefit）", "What [good] do you think you will do by jeering her?", "彼女をからかって、何の役に立つと思っているんだ？"),
    (2, "interrupt", "（話を）さえぎる、じゃまする（＝broke in on）", "He never [interrupted] them.", "彼は一度も子どもたちの話をさえぎらなかった。"),

    (3, "obvious", "明らかな", "It is [obvious] that she is not mad.", "彼女の頭がおかしくないのは明らかだ。"),
    (3, "warn", "警告する、前もって注意する", "I should [warn] you that this is a very strange house.", "言っておきますが、ここはとても不思議な家ですよ。"),
    (3, "unless", "〜しない限り", "[Unless] any further evidence turns up, we must assume that she is telling the truth.", "ほかに証拠が出てこない限り、彼女は本当のことを言っていると考えなければならない。"),
    (3, "assume", "（〜だと）考える、仮定する", "Unless any further evidence turns up, we must [assume] that she is telling the truth.", "ほかに証拠が出てこない限り、彼女は本当のことを言っていると考えなければならない。"),
    (3, "What has A to do with B?", "AはBとどんな関係があるのか", "What has that [to do] with it?", "それとこれとどういう関係があるのかね？"),
    (3, "of one's own", "それ自身の、それだけの", "The other world has a separate time [of its own].", "向こうの世界には、それだけの別の時間がある。"),
    (3, "make fun of 〜", "〜をからかう", "He was not [making fun] of them.", "彼は子どもたちをからかっているのではなかった。"),

    (4, "jeer at 〜", "〜をあざける、からかう（＝making fun of her）", "Edmund stopped [jeering at] her.", "エドマンドは彼女をからかうのをやめた。"),
    (4, "alarming", "心配な、不安にさせる（＝worrying）", "It became an [alarming] subject.", "それは気がかりな話題になった。"),
    (4, "spectacles", "めがね（＝the glasses）", "The professor took off [the spectacles] and began to polish them.", "教授はめがねを外して、磨き始めた。"),
    (4, "mutter to oneself", "ぶつぶつひとり言を言う（＝spoke softly under his breath）", "He [muttered to himself].", "彼はぶつぶつとひとり言を言った。"),
    (4, "get off the point", "要点を外れる、本題からそれる", "The conversation was beginning to [get off] the point.", "話が本題からそれ始めていた。"),
    (4, "be well worth -ing", "十分〜する価値がある", "This plan is well [worth] trying.", "この計画は試してみる価値が十分ある。"),
    (4, "mind one's own business", "他人に構わず自分のことだけ考える", "We try minding our own [business].", "私たちは、よけいな口出しをしないようにしている。"),
    (4, "see to it that 〜", "〜するように取り計らう、責任を持つ", "Peter [saw] to it that Edmund stopped talking.", "ピーターは、エドマンドが話すのをやめるように取り計らった。"),

    (5, "struggle to one's feet", "やっとのことで立ち上がる（＝stood up with great difficulty or effort）", "He [struggled to his feet].", "彼はやっとのことで立ち上がった。"),
    (5, "doubtfully", "ためらいながら、自信なさそうに（＝with hesitation or a lack of certainty）", "'What about putting on some of these coats?' 'They're not ours,' said Peter [doubtfully].", "「このコートを何着か着たらどう？」「僕たちのじゃないよ」とピーターはためらいがちに言った。"),
    (5, "give oneself away", "うっかり本心（秘密）を明かす、ぼろを出す（＝revealed his own secret, fault, or identity）", "He realized that he had [given himself away].", "彼は、自分がぼろを出してしまったことに気づいた。"),
    (5, "make out (that) 〜", "〜だと言う、〜のように見せかける（＝pretended, claimed, or made it appear）", "You [made out] she was telling lies.", "あなたは、彼女が嘘をついているように言った。"),
    (5, "bag", "（先に）取る、自分のものにする（＝secured, grabbed, or claimed for oneself）", "No one had [bagged] a coat.", "誰もコートを自分のものにしてはいなかった。"),
    (5, "put it that way", "そういうふうに言う、表現する", "Now you [put] it that way, I see.", "そう言われてみると、分かるよ。"),
    (5, "apologize", "謝る", "I [apologize] for not believing you.", "信じなくてごめんね。"),
    (5, "shake hands", "握手する", "Will you [shake] hands?", "握手してくれる？"),
    (5, "carry out", "実行する", "They immediately [carried out] Susan's very sensible plan.", "みんなはすぐに、スーザンのとても賢明な案を実行した。"),

    (6, "stamp (out)", "踏みつける、踏み消す（＝stepped down heavily or pressed with the foot）", "Someone had apparently flung it about the room and then [stamped] it out.", "誰かがそれを部屋じゅうにまき散らして、それから踏み消したらしかった。"),
    (6, "premises", "建物、家屋敷（＝building or property）", "The former occupant of these [premises] is awaiting his trial.", "この家の以前の住人は裁判を待っている。"),
    (6, "point（意味）", "意味、目的（＝purpose or use）", "I wonder if there's any [point] in going on.", "先に進んで何か意味があるのかしら。"),
    (6, "hinge", "ちょうつがい（＝movable joints on which a door turns）", "The door was wrenched off its [hinges].", "ドアはちょうつがいからもぎ取られていた。"),
    (6, "uneven", "でこぼこの（＝not flat or level）", "The ground was [uneven].", "地面はでこぼこしていた。"),
    (6, "good（2つの意味）", "1つ目＝徹底的な（a pretty good washout＝まったくの大失敗）、2つ目＝利益、役に立つこと（not much good＝あまり意味がない）", "This is a pretty [good] washout. Not much [good] coming here.", "これはまったくの大失敗だ。ここに来てもあまり意味がなかったね。"),
    (6, "under arrest", "逮捕されている", "He is [under] arrest.", "彼は逮捕されている。"),
    (6, "turn out to be 〜", "〜だと分かる、判明する", "They [turned] out to be the charred sticks.", "それは焦げた薪だと分かった。"),
    (6, "on the charge of 〜", "〜の罪で、〜の容疑で", "He was arrested on the [charge] of theft.", "彼は盗みの罪で逮捕された。"),
    (6, "deserve", "〜に値する、〜にふさわしい", "Lucy [deserves] to be a leader.", "ルーシーはリーダーにふさわしい。"),

    (7, "alight", "（鳥が）とまる、舞い降りる（＝landed）", "When the Robin [alighted], a little shower of snow would fall off the branch.", "コマドリがとまるたびに、枝から雪がぱらぱらと少し落ちた。"),
    (7, "imprison", "閉じ込める、投獄する（＝was locked up）", "If only we knew where the poor chap [was imprisoned].", "かわいそうなあいつがどこに閉じ込められているのか、分かりさえすればなあ。"),
    (7, "horrid", "ひどい、いやな（＝terrible）", "I have a [horrid] feeling that Lu is right.", "いやな予感がするけど、ルーの言うとおりだと思う。"),
    (7, "only（接続詞）", "ただし〜なのだが", "He is a good man, [only] that he sometimes drinks too much.", "彼はいい人だ。ただ、ときどき飲みすぎるけれど。"),
    (7, "be on 〜's side", "〜の味方だ（which side 〜 is on＝どっちの側、立場か）", "How do you know which side that bird is [on]?", "あの鳥がどっちの味方かなんて、どうして分かる？"),
    (7, "on one's account", "〜のために、〜のせいで", "It is [on] my [account] that he got into this trouble.", "彼がこんな目にあったのは、私のせいだ。"),
    (7, "mean 人 to do", "人に〜させるつもりだ", "I believe he [means] us to follow him.", "あの鳥は、私たちについて来てほしいんだと思う。"),
    (7, "if it comes to that", "それを言うなら、そのことについて言えば", "If it [comes] to that, which is trustworthy?", "それを言うなら、どっちが信用できるのさ？"),
    (7, "might as well do", "〜してもいいだろう、〜したほうがましだ", "We might as [well] try it.", "試してみてもいいんじゃないかな。"),

    (8, "hoarse", "しわがれた、かすれた（＝rough and raspy in sound）", "It spoke to them in a [hoarse] throaty whisper.", "それは、のどの奥からしわがれたささやき声で子どもたちに話しかけた。"),
    (8, "betray", "裏切る、（居場所などを）敵に知らせる（＝reveal the presence of）", "There are trees that would [betray] us to her.", "私たちをあの女に売り渡しかねない木もある。"),
    (8, "dodge", "身をかわす、避ける（＝it is avoiding being caught or seen by us）", "Whatever it is, [it's dodging us].", "何にしても、僕たちを避けているんだ。"),
    (8, "paw", "（動物の）足、前足（＝soft padded foot）", "The animal put its [paw] against its mouth.", "その動物は前足を口に当てた。"),
    (8, "beckon", "手招きする（＝signaled to come closer）", "It [beckoned] earnestly to them.", "それは子どもたちに熱心に手招きした。"),
    (8, "be on 〜's side", "〜の味方だ（which side 〜 is on＝どっちの側、立場か）", "How do you know which side that bird is [on]?", "あの鳥がどっちの味方かなんて、どうして分かる？"),
    (8, "hold one's breath", "息を止める、息をひそめる", "The children all stood holding their [breath].", "子どもたちはみな、息をひそめて立っていた。"),
    (8, "out of sight", "見えなくなって（right out of sight＝すっかり見えなくなって）", "It flew away right [out] of sight.", "それは飛んで行って、すっかり見えなくなった。"),
    (8, "risk it", "危険を覚悟でやってみる、思い切ってやってみる", "Shan't we [risk] it?", "思い切ってやってみるしかないんじゃない？"),
    (8, "but（前置詞）", "〜以外（no one but ourselves＝我々以外誰も…ない）", "There is no one here [but] ourselves.", "ここには僕たちしかいない。"),

    (9, "modest", "謙虚な、控えめな（＝humble）", "He had a sort of [modest] expression on his face.", "彼は何だか謙遜したような顔つきをしていた。"),
    (9, "level（形容詞）", "平らな、水平な（＝flat）", "There was a [level] floor of dark green ice.", "濃い緑色の氷の平らな床があった。"),
    (9, "icicle", "つらら（＝frozen drops of water hanging down）", "There was a glittering wall of [icicles].", "きらきら光るつららの壁があった。"),
    (9, "float", "ふわりと漂う（＝drifted）", "Susan felt as if some delicious smell had just [floated] by her.", "スーザンは、何かおいしそうなにおいがすぐそばを漂っていったような気がした。"),
    (9, "beehive", "ミツバチの巣箱（＝place where bees live）", "The house was like an enormous [beehive].", "その家は巨大なミツバチの巣箱のようだった。"),
    (9, "in single file", "一列縦隊で、一人ずつ縦に並んで（＝one line, one behind another）", "Mr Beaver led them [in single file].", "ビーバーさんは子どもたちを一列に並ばせて連れて行った。"),
    (9, "token", "しるし、証拠の品（＝proof）", "'How do we know you are our friend?' 'Quite right. Here is my [token].'", "「あなたが味方だって、どうして分かるんですか？」「ごもっとも。これが私の証拠の品です」"),
    (9, "get wind of 〜", "〜をかぎつける（＝heard a rumor or hint）", "The poor fellow [got wind of] the arrest before it actually happened.", "気の毒に、あの人は実際に逮捕される前にそのことをかぎつけた。"),
    (9, "tickle", "くすぐる（＝were lightly touched, causing a funny feeling）", "Their faces [were tickled] by his whiskers.", "子どもたちの顔は、ビーバーのひげでくすぐられた。"),
    (9, "out（in the middle）", "（岸から）離れて（＝away from the shore）", "And [out] in the middle, and part on top of the dam was a funny house.", "そして（岸から離れた）真ん中あたりに、一部はダムの上に乗るようにして、おかしな家が建っていた。"),
    (9, "common politeness", "ごく普通の礼儀、お世辞", "It was only common [politeness] when she said, 'What a lovely dam!'", "彼女が「なんてすてきなダムでしょう！」と言ったのは、当たり前の礼儀だった。"),
]


def entry(kt, term, gloss, sent, jp):
    assert '[' in sent, sent
    printed, ch = KT[kt]
    return {"term": term, "enHtml": sent.replace('[', '<mark>').replace(']', '</mark>'), "jp": jp,
            "chapter": ch, "gloss": gloss, "round": ROUND, "kt": kt, "ktPrinted": printed}


VOCAB = [entry(*it) for it in ITEMS]


def main():
    data = json.load(open('data.json', encoding='utf-8'))
    if any(x.get('round') == ROUND for x in data['vocab']):
        raise SystemExit(f'{ROUND} は既に追加済みです')
    data['vocab'] += VOCAB
    json.dump(data, open('data.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    from collections import Counter
    print(f'vocab+{len(VOCAB)}', dict(sorted(Counter(v["kt"] for v in VOCAB).items())))


if __name__ == '__main__':
    main()
