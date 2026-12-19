#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""「まとめ」タブ（summary_data.json）を第7章 p.83 まで進める（2026-12-19）。

- 第5章：あらすじを章の最後まで書き足し、文法ポイントとキーワードを入れる（これまで空だった）
- 第6章・第7章を追加（第7章は p.83 まで。続きを読んだら summary を書き足す）
- 登場人物：ビーバーさん・ビーバー夫人・コマドリ・アスラン・モーグリムを追加、タムナスさんの説明を更新
何度実行しても同じ結果になる（同じ章・人物は置き換える）。
"""
import json

CH5 = {
    "chapter": 5, "title": "Back on This Side of the Door", "title_jp": "扉のこちら側へ戻って", "svg": "hideseek",
    "summary": "ルーシーとエドマンドが戻ると、屋敷ではまだかくれんぼが続いていた。ルーシーは「エドマンドもナルニアに行った」とピーターとスーザンに話すが、意地悪な気持ちに負けたエドマンドは「ただのごっこ遊びだった」と否定し、ルーシーはひどく傷つく。心配したピーターとスーザンが教授に相談すると、教授は「ルーシーは嘘をつかないし、頭がおかしいわけでもない。それなら、ほかに証拠が出てこない限り、本当のことを言っていると考えるべきだ」と筋道を立てて話す。数日後、マクレディ夫人が見学の客を連れて屋敷を案内して回ったとき、見つからないように逃げ回った四人は、とうとう洋服だんすの中に飛び込んだ。",
    "grammar_points": [
        {"point": "go on to do（続けて〜する）", "explain": "went on at once to say, \"There she goes again.\"＝すぐに続けて「ほら、また始まった」と言った。go on -ing（〜し続ける）とは意味が違う。"},
        {"point": "out of＋名詞（動機：〜から）", "explain": "out of spite＝意地悪から。out of curiosity（好奇心から）、out of politeness（礼儀から）も同じ形。"},
        {"point": "修辞疑問 What good …?", "explain": "What good do you think you will do?＝「何の役に立つと思うのか」→「何の役にも立たない」。good は名詞で「利益、役に立つこと」。"},
        {"point": "regard A as B（AをBとみなす）", "explain": "does your experience lead you to regard your brother or your sister as the more reliable?＝お兄さんと妹さんのどちらを信頼できるとみなしますか。lead O to do（Oに〜させる）と組み合わさっている。"},
        {"point": "unless（〜しない限り）", "explain": "Unless any further evidence turns up, we must assume that she is telling the truth.＝ほかに証拠が出てこない限り、本当のことを言っていると考えなければならない。"},
        {"point": "have A to do with B", "explain": "What has that to do with it?＝それとこれとどんな関係があるのか。have nothing to do with 〜 なら「〜と関係がない」。"},
        {"point": "be worth -ing（〜する価値がある）", "explain": "be well worth trying＝試してみる価値が十分ある。worth の後は動名詞。well で「十分に」と強めている。"},
    ],
    "keywords": [
        {"term": "beastly", "gloss": "ひどく意地悪な"},
        {"term": "be taken aback", "gloss": "驚く、面くらう"},
        {"term": "get beyond 人", "gloss": "人の手に負えなくなる"},
        {"term": "at 人's disposal", "gloss": "人の思いどおりになる"},
        {"term": "pull oneself together", "gloss": "気を取り直す"},
        {"term": "make fun of 〜", "gloss": "〜をからかう"},
        {"term": "mind one's own business", "gloss": "他人に構わず自分のことだけ考える"},
        {"term": "fling open", "gloss": "（扉を）さっと開ける"},
    ],
}

CH6 = {
    "chapter": 6, "title": "Into the Forest", "title_jp": "森の中へ", "svg": "robin",
    "summary": "四人は洋服だんすの奥から雪のナルニアに出て、ルーシーの話が本当だったと分かる。たんすの毛皮のコートを着て歩き出すと、エドマンドは「街灯を目指すならもっと左だ」とうっかり口をすべらせ、前にもナルニアに来ていたという嘘がばれて、ピーターにしかられる。ルーシーの案内でタムナスさんのほら穴へ行くと、ドアは壊され、中はめちゃめちゃに荒らされていた。床にはくぎで打ちつけた紙があり、タムナスさんが女王に対する大逆罪などで逮捕されたという、秘密警察長モーグリムの告示が書かれていた。ルーシーは「タムナスさんがこんな目にあったのは私のせい」と言い、何としても助けたいと言う。そこへ一羽のコマドリが現れ、木から木へと飛んで子どもたちを森の奥へ導く。途中でエドマンドはピーターに「あの鳥がどっちの味方か分からない」「帰り道を誰も知らない」とささやく。",
    "grammar_points": [
        {"point": "What about -ing?（〜するのはどう？）", "explain": "What about putting on some of these coats?＝このコートを着たらどう？ about は前置詞なので後ろは動名詞。"},
        {"point": "再帰代名詞 give oneself away", "explain": "He realized that he had given himself away.＝自分でぼろを出してしまったと気づいた。主語と目的語が同じ人なので himself。"},
        {"point": "It is … that 〜（強調構文）", "explain": "It is all on my account that the poor Faun has got into this trouble.＝フォーンがこんな目にあったのは全部私のせいだ。on my account を強調している。"},
        {"point": "If only＋仮定法過去", "explain": "If only we knew where the poor chap was imprisoned!＝どこに閉じ込められているか分かりさえすればなあ（実際は分からない）。"},
        {"point": "mean 人 to do（人に〜させるつもりだ）", "explain": "I really believe he means us to follow him.＝あの鳥は私たちについて来させるつもりなんだと思う。"},
        {"point": "might as well do", "explain": "We might as well try it.＝試してみてもいいだろう（ほかにいい手もないし）。助動詞なので後ろは原形。"},
        {"point": "had better do", "explain": "something to say which you'd better listen to＝聞いておいたほうがいい話。you'd better＝you had better で、強い忠告。"},
    ],
    "keywords": [
        {"term": "give oneself away", "gloss": "ぼろを出す、本心を明かす"},
        {"term": "carry out", "gloss": "実行する"},
        {"term": "wash-out", "gloss": "大失敗"},
        {"term": "premises", "gloss": "建物、家屋敷"},
        {"term": "under arrest", "gloss": "逮捕されている"},
        {"term": "on one's account", "gloss": "〜のせいで"},
        {"term": "be on 〜's side", "gloss": "〜の味方だ"},
        {"term": "high and mighty", "gloss": "偉そうな、お高くとまった"},
    ],
}

CH7 = {
    "chapter": 7, "title": "A Day with the Beavers", "title_jp": "ビーバー夫妻との一日", "svg": "dam",
    "summary": "コマドリが飛び去ってしまい、子どもたちは自分たちが道に迷ったことに気づく。木のかげから現れたビーバーは、ルーシーがタムナスさんにあげたハンカチを「証拠の品」として見せ、タムナスさんが逮捕される前にそれを預けていったことを話す。そして「アスランが動き出した」とささやく。アスランの名を聞くと、エドマンドだけは得体の知れない恐ろしさを感じ、ほかの三人はわくわくするような、うれしい気持ちになった。ビーバーさんは子どもたちを、凍った川のダムの上にある自分の家へ案内する。そこでエドマンドは、魔女の宮殿があるはずの二つの丘を見つけ、よからぬことを考え始める。家ではビーバー夫人が待っていて、ビーバーさんがとってきたマスとじゃがいも、熱々のマーマレード・ロールで楽しい夕食になる。（p.83まで）",
    "grammar_points": [
        {"point": "be to do（〜すべきだ）", "explain": "And now what are we to do?＝さあ、これからどうすればいいんだ。be to do は予定・義務などを表す。"},
        {"point": "Only＋副詞節が文頭 → 倒置", "explain": "Only when it had led them into a dark spot … did it begin to talk to them.＝暗い場所まで連れて来て、ようやく話し始めた。only＋副詞節が前に出ると、主節は疑問文の語順になる。"},
        {"point": "not … any more than 〜", "explain": "None of the children knew who Aslan was any more than you do.＝皆さんと同じで、子どもたちも誰もアスランを知らなかった。"},
        {"point": "find oneself -ing", "explain": "found themselves looking down on a fine sight＝気がつくと、すばらしい景色を見下ろしていた。"},
        {"point": "ought to have＋過去分詞", "explain": "what ought to have been a deep pool＝本来なら深い淵であるはずのもの（実際は凍って平らな氷になっていた）。"},
        {"point": "To think that 〜 should …!（感嘆）", "explain": "To think that ever I should live to see this day!＝生きているうちにこんな日が来るなんて！ 驚きや感激を表す that 節の中の should。"},
        {"point": "so as to do（〜するために）", "explain": "shoved back his (or her) stool so as to be able to lean against the wall＝壁にもたれられるように、腰かけを後ろに押しやった。"},
    ],
    "keywords": [
        {"term": "dodge", "gloss": "身をかわす、避ける"},
        {"term": "beckon", "gloss": "手招きする"},
        {"term": "risk it", "gloss": "思い切ってやってみる"},
        {"term": "be a match for 〜", "gloss": "〜に負けない"},
        {"term": "token", "gloss": "しるし、証拠の品"},
        {"term": "get wind of 〜", "gloss": "〜をかぎつける"},
        {"term": "on the move", "gloss": "動き出して"},
        {"term": "common politeness", "gloss": "ごく普通の礼儀"},
        {"term": "in single file", "gloss": "一列になって"},
        {"term": "stick to 〜", "gloss": "〜を変えずに通す"},
    ],
}

NEW_CHARS = [
    {"name_en": "Mr Beaver", "name_jp": "ビーバーさん", "svg": "beaver",
     "desc": "タムナスさんの友だちのビーバー。ルーシーのハンカチを見せて子どもたちの味方だと示し、凍った川のダムの上にある自分の家へ案内する。ダムをほめられると照れて謙遜する。"},
    {"name_en": "Mrs Beaver", "name_jp": "ビーバー夫人", "svg": "beaver_mrs",
     "desc": "ビーバーさんの妻。ミシンで仕事をしながら子どもたちの来る日を待っていて、とれたての魚とマーマレード・ロールの夕食でもてなす。"},
    {"name_en": "the Robin", "name_jp": "コマドリ", "svg": "robin",
     "desc": "タムナスさんのほら穴の前に現れ、木から木へと飛んで子どもたちをビーバーのところへ導いた鳥。エドマンドは「どっちの味方か分からない」と疑った。"},
    {"name_en": "Aslan", "name_jp": "アスラン", "svg": "aslan",
     "desc": "ビーバーが「動き出した、もう上陸しているかもしれない」とささやいた名前。名前を聞いただけで、子どもたちはそれぞれ不思議な気持ちになる（エドマンドだけは恐ろしさを感じた）。"},
    {"name_en": "Maugrim", "name_jp": "モーグリム", "svg": "maugrim",
     "desc": "白い魔女の秘密警察長。タムナスさんのほら穴に残されていた、逮捕を知らせる告示に名前があった。"},
]

TUMNUS_DESC = "山羊の脚を持つフォーン（半身半獣）。ルーシーと友達になり、白い魔女への義務よりも良心を選ぶ。ルーシーを逃がしたため、魔女の秘密警察に逮捕されてしまう。"


def main():
    d = json.load(open('summary_data.json', encoding='utf-8'))
    chapters = {c['chapter']: c for c in d['chapters']}
    for c in (CH5, CH6, CH7):
        chapters[c['chapter']] = c
    d['chapters'] = [chapters[k] for k in sorted(chapters)]
    chars = [c for c in d['characters'] if c['name_en'] not in {n['name_en'] for n in NEW_CHARS}]
    for c in chars:
        if c['name_en'] == 'Mr Tumnus':
            c['desc'] = TUMNUS_DESC
    d['characters'] = chars + NEW_CHARS
    json.dump(d, open('summary_data.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('chapters', [c['chapter'] for c in d['chapters']], 'characters', len(d['characters']))


if __name__ == '__main__':
    main()
