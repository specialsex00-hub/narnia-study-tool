#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""今までの小テスト（1〜10、本文のページ順）の問題と解答を1つの HTML にする → Chrome で PDF 化。"""
import html

B = '（　　　　）'


def blank(first=''):
    return f'（{first}　　　　）' if first else B


# 問題の種類: ('fill', 文, ヒント, 答え) / ('choice', 文(<u>), [選択肢], 正解の記号) / ('trans', 文(<u>), 答え)
TESTS = [
 dict(no=1, printed='第1回', pages='p.52〜53', parts=[
  ('Q1. 与えられた意味になるように、空所にもっとも適切な語を入れなさい。なお、最初の文字が指定されている場合がある。', [
    ('fill', f"He went {B} to say 'There she goes again.'", '続けて言った', 'on'),
    ('fill', f"He did it just {B} fun.", '冗談で、面白半分で', 'for'),
    ('fill', f"You did it simply out of {blank('s')}.", '意地悪で', 'spite'),
  ]),
  ('Q2. 下線部の意味としてもっとも適切なものを選びなさい。', [
    ('choice', "That is <u>the point</u>.", ['the location', 'the main idea', 'the sharp end', 'the goal'], 'B'),
    ('choice', "You have been perfectly <u>beastly</u> to her.", ['friendly', 'wild', 'unkind', 'polite'], 'C'),
    ('choice', "He <u>was taken aback</u>.", ['was surprised', 'was moved backward', 'was disappointed', 'was satisfied'], 'A'),
  ])]),
 dict(no=2, printed='第2回', pages='p.54〜55', parts=[
  ('Q1. 与えられた意味になるように、空所にもっとも適切な語を入れなさい。なお、最初の文字が指定されている場合がある。', [
    ('fill', f"It is getting {B} us.", '手に負えない', 'beyond'),
    ('fill', f"He was quite {B} their disposal.", '思い通りになる', 'at'),
    ('fill', f"He said the {B} thing they expected.", '思わぬこと', 'last'),
    ('fill', f"That is a point which certainly {blank('d')} consideration.", '考える価値がある', 'deserves'),
    ('fill', f"Do you regard him {B} reliable?", '信頼できるとみなす', 'as'),
    ('fill', f"{B} general, I would trust Lucy.", '基本的には', 'In'),
  ]),
  ('Q2. 下線部の意味としてもっとも適切なものを選びなさい。', [
    ('choice', "Susan <u>pulled herself together</u>.", ['changed her opinion', 'recovered her self-control', 'stood up quickly', 'gathered her belongings'], 'B'),
    ('choice', "A <u>charge</u> of lying against someone whom you always trust is a very serious thing.", ['cost', 'accusation', 'responsibility', 'attack'], 'B'),
    ('choice', "What <u>good</u> do you think you will do by jeering her?", ['benefit', 'skill', 'moral', 'kindness'], 'A'),
    ('choice', "He never <u>interrupted</u> them.", ['supported', 'broke in on', 'ignored', 'encouraged'], 'B'),
  ])]),
 dict(no=3, printed='第2回（2枚目）', pages='p.56〜57', parts=[
  ('Q1. 下線部を訳しましょう', [
    ('trans', "It is <u>obvious</u> that she is not mad.", '明らかな（彼女の頭がおかしくないのは明らかだ）'),
    ('trans', "I should <u>warn</u> you that this is a very strange house.", '警告する（言っておきますが、ここはとても不思議な家ですよ）'),
  ]),
  ('Q2. 空所に最も適切な語を入れなさい。', [
    ('fill', f"{B} any further evidence turns up, we must {blank('a')} that she is telling the truth.", '〜しない限りは ／ …と考えよう、仮定しよう', 'Unless ／ assume'),
    ('fill', f"What has that {B}{B} with it?", 'それとこれとはどう関係があるのかね？', 'to ／ do'),
    ('fill', f"The other world has a separate time {B} its own.", 'それ自身の、それだけの', 'of'),
    ('fill', f"He was not making {B} of them.", 'からかっているのではなかった', 'fun'),
  ])]),
 dict(no=4, printed='第4回', pages='p.57〜58', parts=[
  ('Q1. 下線部の意味として最も適切なものを選びなさい。', [
    ('choice', "Edmund stopped <u>jeering at her</u>.", ['calling out for her', 'making fun of her', 'listening carefully to her', 'looking after her'], 'B'),
    ('choice', "It became an <u>alarming</u> subject.", ['exciting', 'amusing', 'worrying', 'boring'], 'C'),
    ('choice', "The professor took off <u>the spectacles</u> and began to polish them.", ['the glasses', 'the gloves', 'the shoes', 'the headphones'], 'A'),
    ('choice', "He <u>muttered to himself</u>.", ['spoke softly under his breath', 'shouted loudly to the crowd', 'laughed heartily by himself', 'explained clearly to everyone'], 'A'),
  ]),
  ('Q2. 空所に最も適切な語を入れなさい。', [
    ('fill', f"The conversation was beginning to get {B} the point.", '要点を外れる、本題からそれる', 'off'),
    ('fill', f"This plan is well {B} trying.", '試してみる価値がある', 'worth'),
    ('fill', f"We try minding our own {B}.", '他人にかまけず自分のことだけ考える', 'business'),
    ('fill', f"Peter {B} to it that Edmund stopped talking.", '取り計らった、〜に責任を持った', 'saw'),
  ])]),
 dict(no=5, printed='第5回', pages='p.59〜61', parts=[
  ('Q1. 下線部を訳しなさい', [
    ('choice', "Peter <u>flung</u> open the wardrobe.", ['pushed slowly and gently', 'locked tightly and carefully', 'opened forcefully and suddenly', 'painted in a bright color'], 'C'),
    ('choice', "Someone was <u>fumbling</u> at the door.", ['knocking firmly and rhythmically', 'moving hands clumsily or searching awkwardly', 'locking with a key securely', 'painting the surface smoothly'], 'B'),
    ('choice', "They wondered if they could <u>take the armour to bits</u>.", ['wear it for a long journey', 'break or dismantle into separate pieces', 'clean and polish with a cloth', 'hide it in a safe place'], 'B'),
    ('choice', "They bundled inside the wardrobe and sat there, <u>panting</u>, in the dark.", ['laughing happily together', 'breathing with short, quick breaths', 'sleeping soundly', 'whispering very quietly'], 'B'),
    ('choice', "Every <u>sensible</u> person knows that you should not shut yourself up.", ['having or showing good sense or judgment', 'extremely quiet and shy', 'being overly emotional and nervous', 'young and inexperienced'], 'A'),
    ('choice', "They <u>made off</u> through the door.", ['turned around completely', 'walked in slowly', 'cleaned up thoroughly', 'ran away or escaped quickly'], 'D'),
  ]),
  ('Q2. 空所に入る最も適切な単語を入れなさい', [
    ('fill', f"Mrs Macready showed them {B}.", '案内して回った', 'around'),
    ('fill', f"Oh, {blank('b')} those trippers!", 'いまいましい旅行客ね！', 'bother'),
    ('fill', f"She told them {blank('a')} with other instructions that they should be quiet.", '〜と一緒に、合わせて', 'along'),
    ('fill', f"She didn't like to be {blank('i')} when she was telling a story.", '邪魔されたくない', 'interrupted'),
  ])]),
 dict(no=6, printed='第6回', pages='p.62〜64', parts=[
  ('Q1. 下線部の意味として最も適切なものを選びなさい。', [
    ('choice', "He <u>struggled to his feet</u>.", ['stood up with great difficulty or effort', 'jumped up quickly and happily', 'sat down on the chair slowly', 'fell down heavily on the floor'], 'A'),
    ('choice', "'What about putting on some of these coats?' 'They're not ours,' said Peter <u>doubtfully</u>.", ['with a loud and confident voice', 'with hesitation or a lack of certainty', 'in an angry and rude manner', 'with great excitement and joy'], 'B'),
    ('choice', "He realized that he had <u>given himself away</u>.", ['hidden his true feelings successfully', 'given a valuable present to someone', 'lost his way in the dark', 'revealed his own secret, fault, or identity'], 'D'),
    ('choice', "You <u>made out</u> she was telling lies.", ['pretended, claimed, or made it appear', 'listened to her story carefully', 'forgave her mistakes easily', 'asked her a difficult question'], 'A'),
    ('choice', "No one had <u>bagged</u> a coat.", ['washed and cleaned', 'thrown away or discarded', 'secured, grabbed, or claimed for oneself', 'lost or misplaced'], 'C'),
  ]),
  ('Q2. 空所に入る最も適切な単語を入れなさい', [
    ('fill', f"Now you {B} it that way, I see.", '述べる、表現する', 'put'),
    ('fill', f"I {blank('a')} for not believing you.", '信じなくてごめんね', 'apologize'),
    ('fill', f"Will you {B} hands?", '握手してくれる？', 'shake'),
    ('fill', f"They immediately {blank('c')}{B} Susan's very sensible plan.", '実行した', 'carried ／ out'),
  ])]),
 dict(no=7, printed='第3回', pages='p.65〜67', parts=[
  ('Q1. 下線部の意味として最も適当なものを選びなさい。', [
    ('choice', "Someone had apparently flung it about the room and then <u>stamped</u> it out.", ['stepped down heavily or pressed with the foot', 'marked with an official seal or ink', 'moved quickly in a circle', 'touched gently with the fingertips'], 'A'),
    ('choice', "The former occupant of these <u>premises</u> is awaiting his trial.", ['temporary shelters', 'building or property', 'written documents', 'legal contracts'], 'B'),
    ('choice', "I wonder if there's any <u>point</u> in going on.", ['end or final destination', 'sharp edge or tip', 'purpose or use', 'specific time or moment'], 'C'),
    ('choice', "The door was wrenched off its <u>hinges</u>.", ['movable joints on which a door turns', 'locks and security keys', 'handles used for pulling', 'wooden frames surrounding the opening'], 'A'),
    ('choice', "The ground was <u>uneven</u>.", ['not flat or level', 'extremely soft and wet', 'covered with deep snow', 'completely dark and silent'], 'A'),
  ]),
  ('Q2. 空所に最も適切な語を入れなさい（最初の文字が指定されていることがある）', [
    ('fill', "This is a pretty（1　　　　）washout. Not much（2　　　　）coming here.　＊同じ単語が入ります。", '1 = thorough　2 = benefit, advantage to someone', 'good'),
    ('fill', f"He is {B} arrest.", '逮捕されている', 'under'),
    ('fill', f"They {blank('t')} out to be the charred sticks.", '〜だとわかった、判明した', 'turned'),
    ('fill', f"He was arrested on the {blank('c')} of theft.", '盗みの廉で、罪で', 'charge'),
    ('fill', f"Lucy {blank('d')} a leader.", 'リーダーにふさわしい、値する', 'deserves（本文 p.65：goodness knows she deserves it）'),
  ])]),
 dict(no=8, printed='第8回', pages='p.68〜71', parts=[
  ('Q1. 下線部の意味として最も適切なものを選びなさい。', [
    ('choice', "When the Robin <u>alighted</u>, a little shower of snow would fall off the branch.", ['landed', 'chirped', 'disappeared', 'trembled'], '1'),
    ('choice', "If only we knew where the poor chap <u>was imprisoned</u>.", ['was rescued', 'was locked up', 'was injured', 'was abandoned'], '2'),
    ('choice', "I have a <u>horrid</u> feeling that Lu is right.", ['mysterious', 'vague', 'terrible', 'comforting'], '3'),
  ]),
  ('Q2. 空所に最も適切な語を入れなさい（最初の文字が指定されていることがある）', [
    ('fill', f"He is a good man, {blank('o')} that he sometimes drinks too much.", '飲みすぎなければ', 'only'),
    ('fill', f"How do you know which side that bird is {B}?", 'どっちの側、立場か？', 'on'),
    ('fill', f"It is {B} my {B} that he got into this trouble.", '私のせい', 'on ／ account'),
    ('fill', f"I believe he {blank('m')} us to follow him.", 'ついてきて欲しい', 'means'),
    ('fill', f"If it {B} to that, which is trustworthy?", 'そのこととなったら、そのことについて言えば', 'comes'),
    ('fill', f"We might as {B} try it.", '試しても良いだろう', 'well'),
  ])]),
 dict(no=9, printed='第9回', pages='p.72〜75', parts=[
  ('Q1. 下線部の意味として最も適切なものを選びなさい。', [
    ('choice', "It spoke to them in a <u>hoarse</u> throaty whisper.", ['rough and raspy in sound', 'clear and high-pitched', 'loud and echoing', 'gentle and melodic'], 'A'),
    ('choice', "There are trees that would <u>betray</u> us to her.", ['shelter and protect', 'reveal the presence of', 'guide safely home', 'ignore completely'], 'B'),
    ('choice', "Whatever is it, <u>it's dodging us</u>.", ['it is charging straight toward us', 'it is calling out loudly to us', 'it is avoiding being caught or seen by us', 'it is waiting patiently for us'], 'C'),
    ('choice', "The animal put its <u>paw</u> against its mouth.", ['bushy rear tail', 'large feathered wing', 'hard rounded hoof', 'soft padded foot'], 'D'),
    ('choice', "It <u>beckoned</u> earnestly to them.", ['glared angrily at', 'signaled to come closer', 'backed away slowly from', 'shouted warnings toward'], 'B'),
  ]),
  ('Q2. 空所に最も適切な語を入れなさい（最初の文字が指定されていることがある）', [
    ('fill', f"How do you know which side that bird is {B}?", 'どっちの側、立場か？', 'on'),
    ('fill', f"The children all stood holding their {blank('b')}.", '息を止めて、潜めて', 'breath'),
    ('fill', f"It flew away right {B} of sight.", '飛んで姿を消した、見えなくなった', 'out'),
    ('fill', f"Shan't we {blank('r')} it?", '危険を覚悟でそれをやってみる', 'risk'),
    ('fill', f"There is no one here {blank('b')} ourselves.", '我々以外誰もいない', 'but'),
  ])]),
 dict(no=10, dense=True, printed='第10回', pages='p.76〜80', note='未採点のため、解答は本文から付けました。', parts=[
  ('Q1. 下線部の意味として最も適切なものを選びなさい。', [
    ('choice', "He had a sort of <u>modest</u> expression on his face.", ['angry', 'humble', 'proud', 'frightened'], 'B'),
    ('choice', "There was a <u>level</u> floor of dark green ice.", ['flat', 'rough', 'steep', 'slippery'], 'A'),
    ('choice', "There was a glittering wall of <u>icicles</u>.", ['snowballs', 'frozen drops of water hanging down', 'sharp stones', 'wooden fences'], 'B'),
    ('choice', "Susan felt as if some delicious smell had just <u>floated</u> by her.", ['drifted', 'disappeared', 'fallen', 'exploded'], 'A'),
    ('choice', "The house was like an enormous <u>beehive</u>.", ['castle made of stone', 'place where bees live', 'deep underground cave', 'tall wooden tower'], 'B'),
    ('choice', "Mr Beaver led them <u>in single file</u>.", ['a small circle', 'pairs side by side', 'one line, one behind another', 'a large crowd'], 'C'),
    ('choice', "'How do we know you are our friend?' 'Quite right. Here is my <u>token</u>.'", ['weapon', 'map', 'proof', 'secret'], 'C'),
    ('choice', "The poor fellow <u>got wind of</u> the arrest before it actually happened.", ['caught in a storm', 'heard a rumor or hint', 'escaped from', 'forgot all about'], 'B'),
    ('choice', "Their faces <u>were tickled</u> by his whiskers.", ['were scratched painfully', 'were lightly touched, causing a funny feeling', 'were cleaned gently', 'were covered completely'], 'B'),
    ('choice', "And <u>out</u> in the middle, and part on top of the dam was a funny house.", ['underground', 'away from the shore', 'underwater', 'high above'], 'B'),
  ]),
  ('Q2. 空所に最も適切な語を入れなさい。最初の一文字が指定されている場合がある。', [
    ('fill', f"It was only common {blank('p')} when she said, 'What a lovely dam!'", 'お世辞、礼儀', 'politeness'),
  ])]),
]


def esc(s):
    # 文中の <u> だけ残す
    return html.escape(s).replace('&lt;u&gt;', '<u>').replace('&lt;/u&gt;', '</u>')


def letters(ans):
    return ['1', '2', '3', '4'] if ans.isdigit() else ['A', 'B', 'C', 'D']


def render():
    out = []
    for t in TESTS:
        q_html, a_html = [], []
        for head, items in t['parts']:
            qn = head.split('.')[0]
            q_html.append(f'<div class="qhead">{esc(head)}</div><ol class="items">')
            a_rows = []
            for k, it in enumerate(items, 1):
                if it[0] == 'fill':
                    _, sent, hint, ans = it
                    q_html.append(f'<li><span class="en">{esc(sent)}</span><span class="hint">{esc(hint)}</span></li>')
                    a_rows.append(f'<li><b>{esc(ans)}</b></li>')
                elif it[0] == 'trans':
                    _, sent, ans = it
                    q_html.append(f'<li><span class="en">{esc(sent)}</span></li>')
                    a_rows.append(f'<li><b>{esc(ans)}</b></li>')
                else:
                    _, sent, choices, ans = it
                    ls = letters(ans)
                    ch = ''.join(f'<span class="ch">({l}) {esc(c)}</span>' for l, c in zip(ls, choices))
                    q_html.append(f'<li><span class="en">{esc(sent)}</span><div class="choices">{ch}</div></li>')
                    a_rows.append(f'<li><b>({ans})</b> {esc(choices[ls.index(ans)])}</li>')
            q_html.append('</ol>')
            a_html.append(f'<div class="ahead">{qn}</div><ol class="ans">{"".join(a_rows)}</ol>')
        note = f'<div class="note">※{t["note"]}</div>' if t.get('note') else ''
        out.append(f'''
<section class="test{' dense' if t.get('dense') else ''}">
  <h2><span class="no">小テスト {t["no"]}</span><span class="meta">プリントの表記：{t["printed"]}　／　範囲：{t["pages"]}</span></h2>
  {''.join(q_html)}
  <div class="answer"><div class="atitle">解答</div>{note}<div class="acols">{''.join(f'<div>{a}</div>' for a in a_html)}</div></div>
</section>''')
    return out


CSS = '''
@page { size: A4; margin: 14mm 14mm 14mm 14mm; }
* { box-sizing: border-box; }
body { font-family: "Hiragino Sans", "Hiragino Kaku Gothic ProN", sans-serif; color: #222; font-size: 10.5pt; line-height: 1.55; margin: 0; }
.en { font-family: "Times New Roman", "Hiragino Mincho ProN", serif; font-size: 11.5pt; }
h1 { font-size: 17pt; margin: 0 0 4px; }
.lead { color: #555; font-size: 9.5pt; margin-bottom: 10px; }
table.toc { border-collapse: collapse; width: 100%; font-size: 9.5pt; margin-bottom: 6px; }
table.toc th, table.toc td { border: 1px solid #bbb; padding: 3px 6px; text-align: left; }
table.toc th { background: #f1ebe3; }
.test + .test { page-break-before: always; }
.test:first-of-type { margin-top: 12px; }
h2 { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 2px solid #8a5a3b; padding-bottom: 3px; margin: 0 0 8px; }
h2 .no { font-size: 15pt; color: #6b4428; }
h2 .meta { font-size: 9.5pt; color: #555; font-weight: normal; }
.qhead { font-weight: 700; margin: 8px 0 3px; }
ol.items { margin: 0 0 4px; padding-left: 22px; }
ol.items li { margin: 3px 0 6px; break-inside: avoid; }
.hint { margin-left: 10px; color: #555; font-size: 9.5pt; }
.choices { display: grid; grid-template-columns: 1fr 1fr; column-gap: 14px; margin-top: 1px; }
.ch { font-family: "Times New Roman", serif; font-size: 10.5pt; }
.answer { margin-top: 10px; border: 1.5px solid #c0392b; border-radius: 6px; padding: 6px 10px 4px; break-inside: avoid; }
.atitle { color: #c0392b; font-weight: 700; margin-bottom: 2px; }
.acols { display: grid; grid-template-columns: 1fr 1fr; column-gap: 16px; }
.ahead { font-weight: 700; color: #c0392b; font-size: 9.5pt; }
ol.ans { margin: 0 0 4px; padding-left: 22px; font-family: "Times New Roman", "Hiragino Sans", serif; }
ol.ans li { margin: 1px 0; }
ol.ans b { color: #c0392b; }
.dense ol.items li { margin: 1px 0 2px; } .dense { line-height: 1.32; font-size: 10pt; } .dense .en { font-size: 11pt; } .dense .ch { font-size: 10pt; } .dense .choices { grid-template-columns: repeat(4, auto); justify-content: start; column-gap: 18px; } .dense .qhead { margin: 5px 0 2px; }
.note { font-size: 9pt; color: #555; margin-bottom: 2px; }
'''


def main():
    toc = ''.join(f'<tr><td>小テスト {t["no"]}</td><td>{t["printed"]}</td><td>{t["pages"]}</td></tr>' for t in TESTS)
    doc = f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>今までの小テスト 問題と解答</title><style>{CSS}</style></head><body>
<h1>ナルニア国物語　今までの小テスト　問題と解答</h1>
<div class="lead">本文のページ順に並べ、番号を付け直しています。答えは先生の採点（赤字）の正解に合わせています。</div>
<table class="toc"><tr><th>番号</th><th>プリントの表記</th><th>範囲</th></tr>{toc}</table>
{''.join(render())}
</body></html>'''
    open('kt.html', 'w', encoding='utf-8').write(doc)


if __name__ == '__main__':
    main()
