#!/usr/bin/env python3
"""Assemble the final narnia_study_tool.html from data.json + grammar.json +
comprehension.json + summary_data.json."""
import hashlib
import json
import re
import sys

# アップデート履歴。新しい版を公開するときは先頭に1件足す（APP_VERSION も自動で変わる）。
# ツールを開いたとき、前回から増えた分が「アップデートしました」として表示される。
CHANGELOG = [
    ("2026.12.21", [
        "単語の一覧で、日本語で検索すると入力中の文字が消えたりおかしくなったりしていたのを直しました",
        "検索で、ひらがな・カタカナ、全角・半角の違いを気にせず見つかるようにしました",
    ]),
    ("2026.12.20-2", [
        "小テスト2と5の interrupt の意味を同じ書き方にそろえました",
        "⭐️が授業の回の単語と小テストの同じ語でそろうようにしました（どちらでつけても外しても両方に反映）",
        "「すべての単語」に、授業の回にない小テストの語（for fun・spectacles・hoarse など9語）も入るようにしました",
    ]),
    ("2026.12.20", [
        "「今までの小テスト」に第5回（p.59〜61）の10語を追加しました。本文のページ順に並べているので、これまでの第5〜9回は第6〜10回になります",
    ]),
    ("2026.12.19-2", [
        "「まとめ」を第7章（p.83）まで進めました：第5章を最後まで書き足し、第6章・第7章を追加（あらすじ・文法ポイント・キーワード）",
        "登場人物にビーバーさん・ビーバー夫人・コマドリ・アスラン・モーグリムを追加しました",
    ]),
    ("2026.12.19", [
        "単語に「今までの小テスト」セットを追加しました：第1〜9回の小テストで出た80語（本文のページ順に番号を付け直し、回ごとに絞り込めます）",
        "第11回（Chapter 7・p.79 l.11〜83）のセットを追加しました：単語43語",
        "練習問題も追加：下線部訳15問（第10回課題の残り3問＋第11回課題12問）・訳の4択16問・内容理解8問・文法10問",
    ]),
    ("2026.11.30", [
        "第10回（Chapter 7・p.76〜79 l.10）のセットを追加しました：単語34語（授業で赤字の重要語句7件をすべて含む）",
        "練習問題も追加：下線部訳12問（第10回の課題）・訳の4択16問・内容理解8問・文法10問",
    ]),
    ("2026.11.29", [
        "第9回（Chapter 7・p.72〜75）のセットを追加しました：単語36語（授業で赤字の重要語句13件をすべて含む）",
        "練習問題も追加：下線部訳13問（第9回の課題）・訳の4択15問・内容理解8問・文法10問",
    ]),
    ("2026.11.22", [
        "第8回（Chapter 6・p.68〜71）のセットを追加しました：単語30語（授業で赤字の重要語句10件をすべて含む）",
        "練習問題も追加：下線部訳12問（第8回の課題）・訳の4択14問・内容理解8問・文法10問",
    ]),
    ("2026.11.16-3", [
        "単語カードの⭐️が2つ表示されることがあったのを直しました",
    ]),
    ("2026.11.16-2", [
        "⭐️をタップしたときに、⭐️が消えて見えることがあったのを直しました",
    ]),
    ("2026.11.16", [
        "単語に⭐️マークを付けられるようになりました：カード・一覧・学習・テスト・マッチの結果で☆をタップ（もう一度タップで外せます）",
        "⭐️だけで復習：「すべて表示」の切り替えで「⭐️だけ」を選ぶか、セット一覧のいちばん上の「⭐️をつけた単語」から、全部の回の⭐️をまとめて学習できます",
        "一覧で英語か日本語を隠せるようになりました（隠した所をタップすると、その行だけ見えます）",
        "スマホで一覧やマッチの文字が細かく折り返されて読みにくかったのを直しました",
    ]),
    ("2026.11.15", [
        "第7回（Chapter 6・p.65〜67）のセットを追加しました：単語30語（授業で赤字の重要語句21件をすべて含む）",
        "練習問題も追加：下線部訳8問（第6回の課題）・訳の4択14問・内容理解9問・文法10問",
    ]),
    ("2026.11.07", [
        "第6回（Chapter 6・p.62〜64）のセットを追加しました：単語28語",
        "練習問題も追加：下線部訳8問（第5回の課題）・訳の4択14問・内容理解8問・文法10問",
    ]),
    ("2026.10.26-2", [
        "第5回（p.59〜61）のセットを追加しました：単語28語（授業で赤字の重要語句15件を含む）",
        "練習問題も追加：下線部訳6問（第4回の課題）・訳の4択14問・内容理解8問・文法10問",
    ]),
    ("2026.10.26", [
        "単語カードの向きを選べるようになりました：「英語 ▶︎ 日本語」と「日本語 ▶︎ 英語」（選んだ向きは次に開いたときも続きます）",
    ]),
    ("2026.10.24", [
        "第4回（p.57 l.17〜58）のセットを追加しました：単語28語（授業で赤字の重要語句をすべて含む）",
        "練習問題も追加：下線部訳7問（第3回の課題の続き）・訳の4択12問・内容理解8問・文法10問",
    ]),
    ("2026.10.13", [
        "第3回（p.56〜57 l.16）のセットを追加しました：単語28語（授業で赤字の重要語句8件を含む）",
        "練習問題も追加：下線部訳6問（第3回の課題）・訳の4択14問・内容理解9問・文法10問",
    ]),
    ("2026.10.09-2", [
        "マッチ終了後、ランキングがすぐ表示されるようになりました（前回の結果に新しいタイムを入れて先に表示し、裏で最新の順位に更新します）",
        "パソコンでマッチのカードが大きく、文字も見やすくなりました",
    ]),
    ("2026.10.09", [
        "マッチにランキングを追加しました：ニックネームを決めると、セットごとにみんなのタイムと順位が見られます",
        "ランキングに載るのはニックネームとタイムだけです（参加しないこともできます）",
    ]),
    ("2026.10.05-4", [
        "第2回（p.53〜55）のセットを追加しました：単語28語（授業で赤字の重要語句14件を含む）",
        "練習問題も追加：下線部訳4問（p.55の課題）・訳の4択13問・内容理解8問・文法9問",
    ]),
    ("2026.10.05-3", [
        "テストを新しくしました：1問ずつ解く集中モード（上に進み具合のバー、問題番号から移動もできます）",
        "○×・4択は選ぶと自動で次の問題へ。マッチングはタップで組み合わせる形になりました",
        "結果画面にライオンと評価、点数・時間・前回比、まちがえた問題だけの答え合わせを追加しました",
        "テストの設定画面を見やすくし、これまでの成績をグラフで見られるようにしました",
    ]),
    ("2026.10.05-2", [
        "下のタブバーのデザインを新しくしました（塗りつぶしのアイコン、選んでいるタブに色が付く）",
        "パソコンでも、スマホと同じ下のタブバーになりました",
    ]),
    ("2026.10.05", [
        "単語・練習タブを開くと、まず学習するセット（授業の回）を選ぶ画面になりました",
        "選んだセットは「‹ セット一覧」を押すまで、カード・学習・テスト・マッチ・練習問題すべてに適用されます",
        "「すべての章」の選択欄はなくしました",
    ]),
    ("2026.10.04", [
        "学習記録の保存方法を改善しました。今後ツールを更新しても記録は消えません",
        "記録のバックアップ（ファイルへの書き出し・読み込み）をホーム画面の下に追加しました",
        "スマホで、選んでいない選択肢に色が付いて見えることがある問題を直しました",
        "アップデートがあると、このお知らせが出るようになりました",
    ]),
]
APP_VERSION = CHANGELOG[0][0]

# 授業の回ごとの表示名（セット一覧の副題）。回を追加したらここにも1行足す。
ROUND_INFO = {
    "第1回": {"title": "Chapter 5, part 2", "pages": "p.52〜54"},
    "第2回": {"title": "Chapter 5, part 2", "pages": "p.53〜55"},
    "第3回": {"title": "Chapter 5, part 3", "pages": "p.56〜57 l.16"},
    "第4回": {"title": "Chapter 5, part 3", "pages": "p.57 l.17〜58"},
    "第5回": {"title": "Chapter 5, part 3", "pages": "p.59〜61"},
    "第6回": {"title": "Chapter 6, part 1", "pages": "p.62〜64"},
    "第7回": {"title": "Chapter 6, part 2", "pages": "p.65〜67"},
    "第8回": {"title": "Chapter 6, part 3", "pages": "p.68〜71"},
    "第9回": {"title": "Chapter 7, part 1", "pages": "p.72〜75"},
    "第10回": {"title": "Chapter 7, part 3", "pages": "p.76〜79 l.10"},
    "第11回": {"title": "Chapter 7, part 4", "pages": "p.79 l.11〜83"},
}


def stable_id(prefix, key, used):
    """Short id derived from an item's content, so saved progress follows the
    item even if the arrays are reordered or new items are inserted."""
    base = prefix + hashlib.sha1(key.encode('utf-8')).hexdigest()[:10]
    uid, n = base, 2
    while uid in used:
        uid = f'{base}-{n}'; n += 1
    used.add(uid)
    return uid


def add_ids(items, prefix, keyfn):
    used = set()
    for it in items:
        it['id'] = stable_id(prefix, keyfn(it), used)
    return items


def strip_tags(h):
    return re.sub(r'<[^>]+>', '', h or '')

def main():
    data = json.load(open('data.json', encoding='utf-8'))
    grammar = json.load(open('grammar.json', encoding='utf-8'))
    comprehension = json.load(open('comprehension.json', encoding='utf-8'))
    summary = json.load(open('summary_data.json', encoding='utf-8'))
    kotest = json.load(open('kotest.json', encoding='utf-8'))

    add_ids(data['vocab'], 'v', lambda v: f"{v['term']}|{v['chapter']}|{v.get('round','')}")
    # 小テストの語 → 授業の回の同じ語の id（⭐️をそろえる・「すべての単語」で重ねない）
    vid = {(v.get('round'), v['term']): v['id'] for v in data['vocab'] if v.get('round') != '小テスト'}
    for v in data['vocab']:
        if 'same' in v:
            v['link'] = [vid[tuple(x)] for x in v.pop('same')]
    add_ids(data['underline'], 'u', lambda u: f"{strip_tags(u['enHtml'])}|{u.get('underline','')}|{u['chapter']}")
    add_ids(data['quiz'], 'q', lambda q: q['en'])
    add_ids(grammar, 'g', lambda g: f"{g['en']}|{g['answer']}")
    add_ids(comprehension, 'c', lambda c: c['q'])
    add_ids(kotest, 'k', lambda k: f"{k['en']}|{k['answer']}")

    vocab_json = json.dumps(data['vocab'], ensure_ascii=False)
    underline_json = json.dumps(data['underline'], ensure_ascii=False)
    quiz_json = json.dumps(data['quiz'], ensure_ascii=False)
    grammar_json = json.dumps(grammar, ensure_ascii=False)
    comprehension_json = json.dumps(comprehension, ensure_ascii=False)
    summary_json = json.dumps(summary, ensure_ascii=False)
    kotest_json = json.dumps(kotest, ensure_ascii=False)

    html = TEMPLATE.replace('__VOCAB_JSON__', vocab_json) \
                    .replace('__UNDERLINE_JSON__', underline_json) \
                    .replace('__QUIZ_JSON__', quiz_json) \
                    .replace('__GRAMMAR_JSON__', grammar_json) \
                    .replace('__COMPREHENSION_JSON__', comprehension_json) \
                    .replace('__SUMMARY_JSON__', summary_json) \
                    .replace('__KOTEST_JSON__', kotest_json) \
                    .replace('__APP_VERSION__', APP_VERSION) \
                    .replace('__CHANGELOG_JSON__', json.dumps(CHANGELOG, ensure_ascii=False)) \
                    .replace('__ROUND_INFO_JSON__', json.dumps(ROUND_INFO, ensure_ascii=False))

    outpath = sys.argv[1] if len(sys.argv) > 1 else 'narnia_study_tool.html'
    with open(outpath, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'wrote {outpath} ({len(html)} bytes)')


TEMPLATE = r"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ナルニア国物語 期末試験対策ツール</title>
<meta name="theme-color" content="#8a5a3b">
<link rel="icon" id="favicon" href="">
<script>try{var t=localStorage.getItem("narnia-theme");if(t)document.documentElement.setAttribute("data-theme",t);}catch(e){}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@500;700;800&display=swap" rel="stylesheet">
<style>
  :root{
    --bg:#f7f4ee;
    --card:#ffffff;
    --ink:#2b2622;
    --sub:#6f675e;
    --line:#e7e0d4;
    --accent:#8a5a3b;
    --accent-dark:#66401f;
    --accent-bg:#f4e8da;
    --on-accent:#ffffff;
    --good:#4c8a1f;
    --good-dark:#356414;
    --good-bg:#eaf5dc;
    --bad:#c0392b;
    --bad-dark:#8f2a20;
    --bad-bg:#fdecea;
    --warn:#e3a33b;
    --mark:#fde68a;
    --mark-ink:#3a2c00;
    color-scheme:light;
    font-family: -apple-system, BlinkMacSystemFont, "Hiragino Sans", "Yu Gothic", sans-serif;
  }
  @media (prefers-color-scheme: dark){
    :root{
      --bg:#17140f;
      --card:#231f19;
      --ink:#f1ebe3;
      --sub:#b1a797;
      --line:#3a332a;
      --accent:#d6a077;
      --accent-dark:#9c6b45;
      --accent-bg:#3a2d22;
      --on-accent:#1b1510;
      --good:#79c142;
      --good-dark:#4f8a26;
      --good-bg:#223119;
      --bad:#f0766a;
      --bad-dark:#b8483d;
      --bad-bg:#3a2020;
      --warn:#e8b04f;
      --mark:#6b5410;
      --mark-ink:#fff4cc;
      color-scheme:dark;
    }
  }
  *{box-sizing:border-box;}
  body{margin:0; background:var(--bg); color:var(--ink); line-height:1.7;}
  .wrap{max-width:780px; margin:0 auto; padding:24px 16px 60px;}
  h1{font-size:20px; font-weight:600; margin:0 0 4px;}
  .lead{color:var(--sub); font-size:13px; margin:0 0 20px;}
  .tabs{display:flex; gap:8px; margin-bottom:20px; border-bottom:1px solid var(--line); flex-wrap:wrap;}
  .tab{padding:10px 14px; font-size:14px; cursor:pointer; color:var(--sub); border-bottom:2px solid transparent; user-select:none; transition:color 0.2s, border-color 0.2s;}
  @media (hover: hover){ .tab:hover{color:var(--accent);} }
  .tab.active{color:var(--accent); border-bottom-color:var(--accent); font-weight:600;}
  .subtabs{display:flex; gap:6px; margin-bottom:14px; flex-wrap:wrap;}
  .subtab{padding:6px 12px; font-size:12.5px; cursor:pointer; color:var(--sub); border:1px solid var(--line); border-radius:20px; background:var(--card); transition:all 0.2s;}
  @media (hover: hover){ .subtab:hover{background:var(--accent-bg);} }
  .subtab.active{background:var(--accent); color:#fff; border-color:var(--accent);}
  .panel{display:none;}
  .panel.active{display:block;}
  .card{background:var(--card); border:1px solid var(--line); border-radius:12px; padding:20px; margin-bottom:16px; animation:fadeInUp 0.35s ease;}
  @keyframes fadeInUp{ from{opacity:0; transform:translateY(6px);} to{opacity:1; transform:translateY(0);} }
  @keyframes shakeX{ 10%,90%{transform:translateX(-2px);} 20%,80%{transform:translateX(3px);} 30%,50%,70%{transform:translateX(-5px);} 40%,60%{transform:translateX(5px);} }
  @keyframes popScale{ 0%{transform:scale(1);} 45%{transform:scale(1.035);} 100%{transform:scale(1);} }
  @keyframes confettiFall{ to{ transform:translateY(70px) rotate(320deg); opacity:0; } }
  @keyframes floaty{ 0%,100%{transform:translateY(0);} 50%{transform:translateY(-4px);} }
  .statrow{display:flex; gap:10px; margin-bottom:16px; flex-wrap:wrap;}
  .stat{background:var(--card); border:1px solid var(--line); border-radius:10px; padding:10px 14px; font-size:13px; flex:1; min-width:100px; transition:transform 0.15s;}
  @media (hover: hover){ .stat:hover{transform:translateY(-2px);} }
  .stat b{display:block; font-size:20px; font-weight:600; margin-top:2px;}
  mark{background:var(--mark); color:var(--mark-ink); padding:0 2px; border-radius:2px;}
  u{text-decoration-color:var(--accent); text-decoration-thickness:2px;}
  .en{font-size:16px; margin-bottom:14px;}
  .jp{font-size:15px; color:var(--sub); border-top:1px dashed var(--line); padding-top:12px; margin-top:12px;}
  .btnrow{display:flex; gap:10px; flex-wrap:wrap; margin-top:14px;}
  button{font-family:inherit; font-size:14px; padding:9px 16px; border-radius:8px; border:1px solid var(--line); background:var(--card); cursor:pointer; color:var(--ink); transition:background 0.15s, transform 0.1s;}
  @media (hover: hover){ button:hover{background:var(--accent-bg);} }
  button:active{transform:scale(0.96);}
  button.primary{background:var(--accent); color:#fff; border-color:var(--accent);}
  @media (hover: hover){ button.primary:hover{opacity:0.9;} }
  button.good{background:var(--good-bg); color:var(--good); border-color:var(--good);}
  button.bad{background:var(--bad-bg); color:var(--bad); border-color:var(--bad);}
  .term{font-size:22px; font-weight:600; margin-bottom:6px;}
  .flip-outer{cursor:pointer; padding:0; overflow:hidden;}
  .flip-3d{perspective:1400px;}
  .flip-inner{display:grid; transition:transform 0.6s cubic-bezier(.5,.05,.15,1); transform-style:preserve-3d;}
  .flip-inner.flipped{transform:rotateY(180deg);}
  .flip-face{grid-area:1/1; backface-visibility:hidden; -webkit-backface-visibility:hidden; padding:34px 20px; text-align:center;}
  .flip-face.back{transform:rotateY(180deg); text-align:left; padding:26px 24px;}
  .flip-face .hint{color:var(--sub); font-size:13px; margin-top:10px;}
  .gloss-big{font-size:21px; font-weight:700; color:var(--accent); margin:4px 0 4px;}
  .srsbadge{display:inline-block; font-size:11px; color:var(--sub); margin-top:6px;}
  .context-toggle{margin-top:12px;}
  .context-box{margin-top:14px; text-align:left; border-top:1px dashed var(--line); padding-top:12px;}
  .context-box.hidden{display:none;}
  .progress{font-size:13px; color:var(--sub); margin-bottom:10px;}
  textarea{width:100%; min-height:70px; font-family:inherit; font-size:15px; padding:10px; border-radius:8px; border:1px solid var(--line); resize:vertical;}
  .choice{display:block; width:100%; text-align:left; margin-bottom:8px; padding:12px 14px;}
  .choice.correct{background:var(--good-bg); border-color:var(--good); color:var(--good); animation:popScale 0.35s;}
  .choice.wrong{background:var(--bad-bg); border-color:var(--bad); color:var(--bad); animation:shakeX 0.4s;}
  .choice:disabled{cursor:default; opacity:1;}
  .filterrow{display:flex; gap:8px; margin-bottom:14px; align-items:center; flex-wrap:wrap;}
  select{font-family:inherit; font-size:13px; padding:6px 10px; border-radius:8px; border:1px solid var(--line); background:var(--card);}
  input[type=text]{font-family:inherit; font-size:13px; padding:6px 10px; border-radius:8px; border:1px solid var(--line); background:var(--card);}
  .badge{display:inline-block; font-size:12px; padding:2px 8px; border-radius:20px; background:var(--accent-bg); color:var(--accent); margin-left:8px;}
  .point-badge{display:inline-block; font-size:12px; padding:3px 10px; border-radius:20px; background:var(--accent-bg); color:var(--accent); margin-bottom:12px; font-weight:600;}
  .explain{background:var(--accent-bg); border-radius:8px; padding:12px 14px; font-size:13px; margin-top:14px; color:var(--ink); line-height:1.6;}
  .reveal{margin-top:14px;}
  .empty{text-align:center; color:var(--sub); padding:30px 10px;}
  .wronglist{margin-top:10px;}
  .wrongitem{padding:10px 0; border-top:1px dashed var(--line); font-size:14px;}
  .subhead{font-size:15px; font-weight:600; margin:0 0 10px;}
  .reviewSection{margin-bottom:20px;}
  .reviewSection:last-child{margin-bottom:0;}
  /* vocab list view: phones stack the meaning under the English; wide screens put them side by side */
  .vlistRow{display:flex; gap:8px; align-items:flex-start; padding:10px 0; border-top:1px dashed var(--line); font-size:14px;}
  .vlistRow:first-child{border-top:none;}
  .vlistBody{flex:1; min-width:0;}
  .vlistTop{display:flex; align-items:baseline; justify-content:space-between; gap:8px;}
  .vlistTerm{font-weight:600;}
  .vlistGloss{color:var(--sub); margin-top:2px; line-height:1.5;}
  .vlistChap{font-size:11px; color:var(--sub); background:var(--accent-bg); border-radius:10px; padding:1px 7px; white-space:nowrap; flex:0 0 auto;}
  .vlistRow .lvl{flex:0 0 auto; align-self:center;}
  @media (min-width:720px){
    .vlistBody{display:flex; align-items:center; gap:10px;}
    .vlistTop{display:contents;}
    .vlistTerm{min-width:160px;}
    .vlistGloss{flex:1; text-align:right; margin-top:0; order:1;}
    .vlistChap{order:2;}
  }
  /* list: hide one side, tap to peek */
  .hid{color:transparent !important; background:var(--line); border-radius:6px; cursor:pointer; user-select:none; -webkit-user-select:none;}
  .hid *{visibility:hidden;}
  .vlistTerm.hid{display:inline-block; min-width:7em;}
  .vlistGloss.hid{display:block; min-height:1.5em;}
  .hid.shown{color:inherit !important; background:transparent; cursor:pointer;}
  .vlistGloss.hid.shown{color:var(--sub) !important;}
  .hid.shown *{visibility:visible;}
  .vlistTools{display:flex; flex-wrap:wrap; gap:8px; align-items:center; justify-content:space-between; margin-bottom:12px;}
  @media (min-width:720px){ .vlistGloss.hid{min-width:8em;} }
  /* ⭐️ marks */
  /* ⭐️ button. Don't give it generic class names: ".pop" is the theme popover (display:none),
     and adding it here once made the star vanish after a tap. */
  .starBtn{flex:0 0 auto; width:34px; height:34px; padding:0; display:inline-flex; align-items:center; justify-content:center; border:none; background:transparent; box-shadow:none; border-radius:50%; cursor:pointer; -webkit-tap-highlight-color:transparent;}
  .starBtn svg{width:22px; height:22px; display:block; pointer-events:none;}
  .starBtn:active{transform:none; box-shadow:none; opacity:0.6;}
  @media (hover: hover){ .starBtn:hover{background:var(--accent-bg);} }
  .cardStar, .learnStar, .examStar{position:absolute; top:8px; right:8px; z-index:2;}
  .learnCard, .examCard{position:relative;}
  .matchWords{text-align:left; margin-top:14px;}
  .matchWords .setupLabel{margin-bottom:4px;}
  .nw{white-space:nowrap;}
  /* match game (Quizlet-style: all tiles visible, click two to pair them off) */
  .matchTop{display:flex; justify-content:space-between; align-items:center; margin-bottom:12px; font-size:13px; color:var(--sub); flex-wrap:wrap; gap:8px;}
  .matchGrid{display:grid; grid-template-columns:repeat(auto-fill, minmax(110px,1fr)); gap:10px;}
  .matchTile{min-height:64px; padding:12px 10px; border-radius:10px; border:1px solid var(--line); background:var(--card);
    display:flex; align-items:center; justify-content:center; text-align:center; font-size:13px; line-height:1.35;
    cursor:pointer; user-select:none; transition:background 0.25s ease, border-color 0.25s ease, color 0.25s ease, opacity 0.5s ease;}
  @media (hover: hover){ .matchTile:hover{background:var(--accent-bg);} }
  .matchTile.selected{background:var(--accent); color:#fff; border-color:var(--accent);}
  .matchTile.wrong{background:var(--bad-bg); border-color:var(--bad); color:var(--bad);}
  .matchTile.clearing{opacity:0; transition:opacity 0.5s ease;}
  .matchTile.cleared{opacity:0; pointer-events:none; cursor:default; border-color:transparent; background:transparent;}
  /* match game extras */
  .matchStart{text-align:center; padding:34px 20px;}
  .matchStartIcon{font-size:34px; margin-bottom:6px;}
  .matchClock{font-size:18px; font-weight:700; color:var(--ink); font-variant-numeric:tabular-nums; position:relative;}
  .matchPenalty{position:absolute; right:0; top:-14px; font-size:12px; color:var(--bad); opacity:0;}
  .matchPenalty.show{animation:penaltyUp 0.9s ease-out;}
  @keyframes penaltyUp{ 0%{opacity:1; transform:translateY(6px);} 100%{opacity:0; transform:translateY(-10px);} }
  .matchResult{font-size:40px; font-weight:700; color:var(--accent); font-variant-numeric:tabular-nums; margin-bottom:6px;}
  /* learn mode (Quizlet Learn) */
  .learnHead{margin-bottom:14px;}
  .learnBar{display:flex; height:8px; border-radius:6px; background:var(--line); overflow:hidden; margin-bottom:8px;}
  .learnBar span{display:block; height:100%; transition:width 0.4s ease;}
  .lbMastered{background:var(--good);}
  .lbLearning{background:#e0a340;}
  .learnLegend{display:flex; gap:14px; flex-wrap:wrap; font-size:12.5px; color:var(--sub); align-items:center;}
  .dot{display:inline-block; width:9px; height:9px; border-radius:50%; margin-right:5px; vertical-align:-1px;}
  .dFresh{background:var(--line);} .dLearning{background:#e0a340;} .dMastered{background:var(--good);}
  .learnOpt{margin-left:auto; cursor:pointer;}
  .learnCard{padding:24px;}
  .learnLabel{font-size:12px; color:var(--sub); font-weight:600; margin-bottom:8px;}
  .learnPrompt{font-size:24px; font-weight:600; margin-bottom:22px; line-height:1.4;}
  .learnInput{width:100%; font-size:17px !important; padding:12px 14px !important; margin-bottom:4px;}
  .learnInput.good{border-color:var(--good); background:var(--good-bg);}
  .learnInput.bad{border-color:var(--bad); background:var(--bad-bg);}
  .learnFb{margin-top:10px; font-weight:600; font-size:14px; animation:fadeInUp 0.25s ease;}
  .learnFb.good{color:var(--good);} .learnFb.bad{color:var(--bad);}
  .learnAns{margin-top:10px; padding:10px 12px; border-radius:8px; font-size:15px; animation:fadeInUp 0.25s ease;}
  .learnAns span{display:block; font-size:11px; font-weight:600; margin-bottom:2px;}
  .learnAns.good{background:var(--good-bg); color:var(--good);} .learnAns.bad{background:var(--bad-bg); color:var(--bad);}
  .keyhint{display:inline-block; min-width:18px; font-size:11px; color:var(--sub); border:1px solid var(--line); border-radius:4px; padding:0 4px; margin-right:10px; text-align:center;}
  .keyhint.inv{color:#fff; border-color:rgba(255,255,255,0.6); margin:0 0 0 8px;}
  .lvl{font-size:11px; border-radius:10px; padding:1px 8px; align-self:center; white-space:nowrap;}
  .lvl.mastered{background:var(--good-bg); color:var(--good);} .lvl.learning{background:#fbeed5; color:#a06a10;} .lvl.fresh{background:var(--accent-bg); color:var(--sub);}
  .missMark{font-size:11px; color:var(--bad); font-weight:400;}
  .confetti{position:relative; height:50px; width:220px; margin:0 auto 6px;}
  .confetti span{position:absolute; top:-6px; width:8px; height:8px; border-radius:2px; animation:confettiFall 1.1s ease-in forwards;}
  /* summary tab */
  .banner{width:100%; border-radius:10px; margin-bottom:14px; display:block;}
  .charGrid{display:grid; grid-template-columns:repeat(auto-fill, minmax(140px,1fr)); gap:12px; margin-bottom:20px;}
  .charCard{background:var(--card); border:1px solid var(--line); border-radius:12px; padding:14px; text-align:center; transition:transform 0.15s;}
  @media (hover: hover){ .charCard:hover{transform:translateY(-3px);} }
  .charCard svg{width:56px; height:56px; margin-bottom:8px; animation:floaty 3s ease-in-out infinite;}
  .charName{font-weight:600; font-size:13px;}
  .charNameEn{font-size:11px; color:var(--sub); margin-bottom:6px;}
  .charDesc{font-size:12px; color:var(--sub); line-height:1.5;}
  .chapTitle{font-size:17px; font-weight:700; margin-bottom:2px;}
  .chapTitleEn{font-size:12px; color:var(--sub); margin-bottom:12px; font-style:italic;}
  .summaryText{font-size:14.5px; line-height:1.85; margin-bottom:16px;}
  .miniHead{font-size:13px; font-weight:600; color:var(--accent); margin:14px 0 8px;}
  .chip{display:inline-block; font-size:12.5px; background:var(--accent-bg); color:var(--accent); border-radius:20px; padding:4px 10px; margin:0 6px 6px 0;}
  .gpointRow{padding:8px 0; border-top:1px dashed var(--line); font-size:13px;}
  .gpointRow:first-child{border-top:none;}
  .gpointName{font-weight:600; margin-bottom:2px;}
  .toc{display:flex; gap:8px; flex-wrap:wrap; margin-bottom:18px;}
  .toc a{font-size:12.5px; color:var(--accent); background:var(--accent-bg); border-radius:20px; padding:5px 12px; text-decoration:none;}
  @media (hover: hover){ .toc a:hover{opacity:0.8;} }
  /* ================= UI refresh (education-app style) ================= */
  body{font-family:"M PLUS Rounded 1c", -apple-system, BlinkMacSystemFont, "Hiragino Sans", "Yu Gothic", sans-serif; -webkit-tap-highlight-color:transparent;}
  .wrap{max-width:760px; padding:16px 16px 110px;}
  /* app bar + navigation */
  .appbar{position:sticky; top:0; z-index:30; background:color-mix(in srgb, var(--bg) 88%, transparent); backdrop-filter:blur(10px); -webkit-backdrop-filter:blur(10px); border-bottom:1px solid var(--line);}
  .appbarIn{max-width:760px; margin:0 auto; padding:10px 16px; display:flex; align-items:center; gap:12px;}
  .brand{display:flex; align-items:center; gap:10px; flex:1; min-width:0;}
  .logo{width:38px; height:38px; border-radius:12px; background:var(--accent); color:var(--on-accent); display:grid; place-items:center; font-size:20px; box-shadow:0 3px 0 var(--accent-dark); flex:none;}
  .brandTitle{font-weight:800; font-size:16px; line-height:1.2;}
  .brandSub{font-size:11.5px; color:var(--sub); line-height:1.2;}
  .streakChip{display:flex; align-items:center; gap:3px; padding:5px 12px; border-radius:20px; background:var(--card); border:2px solid var(--line); font-size:15px;}
  .streakChip .flame{filter:grayscale(1); opacity:0.5;}
  .streakChip .flame.lit{filter:none; opacity:1;}
  .streakUnit{font-size:11px; color:var(--sub);}
  /* bottom tab bar (filled icons; active tab colored with a soft pill) */
  .nav{position:fixed; left:0; right:0; bottom:0; z-index:40; display:flex; background:var(--card); border-top:1px solid var(--line); padding:6px 6px calc(6px + env(safe-area-inset-bottom)); box-shadow:0 -4px 18px rgba(0,0,0,0.04);}
  .navItem{--off:color-mix(in srgb, var(--sub) 62%, var(--card)); flex:1; display:flex; flex-direction:column; align-items:center; gap:2px; padding:4px 2px; border:none; background:none; box-shadow:none; color:var(--off); font-size:11px; font-weight:800; border-radius:14px; position:relative; transition:color 0.2s;}
  .navPill{position:relative; width:54px; height:34px; border-radius:13px; display:grid; place-items:center; transition:background 0.25s, transform 0.25s;}
  .navItem svg{width:26px; height:26px; display:block;}
  .navItem .knock{fill:var(--card);}
  .navItem .knockLine{stroke:var(--card); stroke-width:1.6; fill:none;}
  .navItem.active{color:var(--accent);}
  .navItem.active .navPill{background:var(--accent-bg); animation:navPop 0.35s ease;}
  @keyframes navPop{ 0%{transform:scale(0.85);} 60%{transform:scale(1.08);} 100%{transform:scale(1);} }
  @media (hover: hover){ .navItem:hover{color:var(--accent);} }
  .navItem:active .navPill{transform:scale(0.9);}
  .navItem:active{transform:none;}
  .navItem .badge{position:absolute; top:-3px; left:calc(50% + 8px); margin:0; background:var(--bad); color:#fff; font-size:10px; padding:0 6px; line-height:1.5; border:2px solid var(--card); border-radius:10px;}
  @media (min-width:720px){
    .nav{left:50%; right:auto; bottom:16px; transform:translateX(-50%); width:min(520px, calc(100% - 32px)); border:1px solid var(--line); border-radius:24px; padding:8px 6px; box-shadow:0 10px 30px rgba(0,0,0,0.10);}
  }
  /* buttons: chunky "pressable" style */
  button{font-weight:700; border-width:2px; border-radius:12px; box-shadow:0 3px 0 var(--line); transition:transform 0.08s, box-shadow 0.08s, background 0.15s;}
  button:active{transform:translateY(2px); box-shadow:0 1px 0 var(--line);}
  button.primary{background:var(--accent); border-color:var(--accent); color:var(--on-accent); box-shadow:0 4px 0 var(--accent-dark);}
  button.primary:active{box-shadow:0 1px 0 var(--accent-dark);}
  @media (hover: hover){ button.primary:hover{opacity:1; filter:brightness(1.05);} }
  button.good{box-shadow:0 3px 0 var(--good);}
  button.bad{box-shadow:0 3px 0 var(--bad);}
  button.good.solid{background:var(--good); border-color:var(--good); color:#fff; box-shadow:0 4px 0 var(--good-dark);}
  button.bad.solid{background:var(--bad); border-color:var(--bad); color:#fff; box-shadow:0 4px 0 var(--bad-dark);}
  button.ghost{background:transparent; box-shadow:none; border-color:transparent; text-decoration:underline; font-weight:600;}
  button.big{font-size:16px; padding:13px 22px;}
  button.small{font-size:12.5px; padding:5px 12px;}
  button.block{display:block; width:100%;}
  button:disabled{cursor:default;}
  button:focus-visible, select:focus-visible, input:focus-visible{outline:3px solid color-mix(in srgb, var(--accent) 45%, transparent); outline-offset:2px;}
  .card{border-radius:18px; border-width:2px; box-shadow:0 2px 0 var(--line);}
  .subtabs{gap:6px; margin-bottom:12px; overflow-x:auto; flex-wrap:nowrap; scrollbar-width:none; background:var(--card); border:2px solid var(--line); border-radius:14px; padding:4px;}
  .subtabs::-webkit-scrollbar{display:none;}
  .subtab{flex:1; text-align:center; white-space:nowrap; border:none; border-radius:10px; padding:8px 10px; font-size:13px; font-weight:700; background:transparent;}
  .subtab.active{background:var(--accent); color:var(--on-accent); box-shadow:0 3px 0 var(--accent-dark);}
  select, input[type=text]{border-width:2px; border-radius:10px; color:var(--ink); background:var(--card); font-size:14px;}
  select{padding:7px 10px;}
  .choice{border-radius:14px; padding:13px 16px; font-weight:600; font-size:15px;}
  .choice.on{border-color:var(--accent); background:var(--accent-bg); box-shadow:0 3px 0 var(--accent);}
  .choice.correct{box-shadow:0 3px 0 var(--good);}
  .choice.wrong{box-shadow:0 3px 0 var(--bad);}
  .matchTile{border-width:2px; border-radius:14px; box-shadow:0 3px 0 var(--line); font-weight:600;}
  .matchTile.selected{color:var(--on-accent); box-shadow:0 3px 0 var(--accent-dark);}
  .learnBar{height:12px; border-radius:8px;}
  .lbLearning{background:var(--warn);}
  .dLearning{background:var(--warn);}
  .stat{border-radius:16px; border-width:2px;}
  .statrow{display:grid; grid-template-columns:repeat(3,1fr); gap:10px;}
  @media (max-width:520px){ .statrow{grid-template-columns:repeat(2,1fr);} }
  .stat{min-width:0;}
  /* practice segmented control */
  #practiceSeg{margin-bottom:12px;}
  .seg{display:flex; gap:4px; background:var(--card); border:2px solid var(--line); border-radius:14px; padding:4px; overflow-x:auto; scrollbar-width:none;}
  .seg button{flex:1; white-space:nowrap; border:none; box-shadow:none; background:transparent; padding:8px 10px; font-size:13px; border-radius:10px;}
  .seg button.on{background:var(--accent); color:var(--on-accent); box-shadow:0 3px 0 var(--accent-dark);}
  /* home */
  .hero{background:linear-gradient(135deg, var(--accent-bg), var(--card) 70%);}
  .heroTop{display:flex; justify-content:space-between; align-items:flex-start; gap:10px; margin-bottom:14px;}
  .heroGreet{font-size:21px; font-weight:800;}
  .heroMsg{font-size:13.5px; color:var(--sub);}
  .heroFlame{font-size:30px; line-height:1; text-align:center; filter:grayscale(1); opacity:0.55;}
  .heroFlame.lit{filter:none; opacity:1; animation:popScale 0.6s;}
  .heroFlame span{display:block; font-size:18px; font-weight:800; color:var(--ink); margin-top:2px;}
  .weekRow{display:flex; justify-content:space-between; gap:6px; margin-bottom:16px;}
  .weekDay{display:flex; flex-direction:column; align-items:center; gap:4px; flex:1;}
  .wdDot{width:32px; height:32px; border-radius:50%; border:2px solid var(--line); display:grid; place-items:center; font-size:14px; font-weight:800; color:#fff; background:var(--card);}
  .weekDay.on .wdDot{background:var(--warn); border-color:var(--warn);}
  .weekDay.today .wdDot{outline:2px solid var(--accent); outline-offset:2px;}
  .wdLbl{font-size:11px; color:var(--sub); font-weight:700;}
  .secHead{font-size:15px; font-weight:800; margin:22px 2px 10px;}
  .roundTop{display:flex; justify-content:space-between; align-items:flex-end; margin-bottom:10px;}
  .roundName{font-size:18px; font-weight:800;}
  .roundSub{font-size:12px; color:var(--sub);}
  .roundPct{font-size:26px; font-weight:800; color:var(--good); line-height:1;}
  .roundPct small{font-size:11px; color:var(--sub); font-weight:700; margin-left:2px;}
  .roundMeta{font-size:12px; color:var(--sub); margin:-2px 0 12px;}
  .roundBtns{display:grid; grid-template-columns:repeat(4,1fr); gap:8px;}
  .roundBtns button{padding:9px 4px; font-size:12.5px;}
  @media (max-width:420px){ .roundBtns{grid-template-columns:repeat(2,1fr);} }
  .tileGrid{display:grid; grid-template-columns:repeat(4,1fr); gap:10px;}
  @media (max-width:560px){ .tileGrid{grid-template-columns:repeat(2,1fr);} }
  .tile{display:flex; flex-direction:column; align-items:flex-start; gap:2px; padding:14px; border-radius:16px; text-align:left; background:var(--card);}
  .tileIcon{font-size:24px; line-height:1.2;}
  .tileName{font-size:14px; font-weight:800;}
  .tileSub{font-size:11.5px; color:var(--sub); font-weight:600;}
  .reviewCta{display:flex; align-items:center; gap:12px; width:100%; text-align:left; margin-top:14px; background:var(--bad-bg); border-color:var(--bad); box-shadow:0 3px 0 var(--bad); color:var(--ink); font-weight:600; padding:14px 16px;}
  .reviewCta small{color:var(--sub); font-weight:600;}
  .chev{margin-left:auto; font-size:24px; color:var(--bad);}
  .histRow{display:grid; grid-template-columns:1fr auto 52px; gap:10px; padding:9px 0; border-top:1px dashed var(--line); font-size:13.5px; align-items:center;}
  .histRow:first-of-type{border-top:none;}
  .histRow b{text-align:right;}
  .goodTxt{color:var(--good);} .badTxt{color:var(--bad);}
  /* bottom feedback sheet */
  .sheet{position:fixed; left:0; right:0; bottom:0; z-index:60; transform:translateY(110%); transition:transform 0.28s cubic-bezier(.2,.9,.3,1.1); border-top:3px solid; padding:16px 16px calc(18px + env(safe-area-inset-bottom));}
  .sheet.show{transform:translateY(0);}
  .sheet.good{background:var(--good-bg); border-color:var(--good); color:var(--good);}
  .sheet.bad{background:var(--bad-bg); border-color:var(--bad); color:var(--bad);}
  .sheetIn{max-width:728px; margin:0 auto; display:flex; gap:14px; align-items:center; flex-wrap:wrap;}
  .sheetText{flex:1; min-width:200px;}
  .sheetTitle{font-size:19px; font-weight:800;}
  .sheetBody{font-size:15px; margin-top:2px; color:var(--ink);}
  .sheetBtns{display:flex; gap:8px; flex-wrap:wrap; align-items:center;}
  .sheet .ghost{color:inherit;}
  @media (max-width:560px){ .sheetBtns{width:100%;} .sheetBtns .solid{flex:1;} }
  /* test mode */
  .setupHead{display:flex; gap:12px; align-items:center; margin-bottom:16px;}
  .setupIcon{width:52px; height:52px; border-radius:16px; background:var(--accent-bg); display:grid; place-items:center; font-size:26px;}
  .setRow{margin-bottom:16px;}
  .setLabel{font-size:13px; font-weight:800; margin-bottom:6px;}
  .chipsel{display:flex; gap:8px; flex-wrap:wrap;}
  .chipsel button{border-radius:20px; padding:7px 14px; font-size:13px;}
  .chipsel button.on{background:var(--accent-bg); border-color:var(--accent); color:var(--accent); box-shadow:0 3px 0 var(--accent);}
  .chipsel button.on::before{content:"✓ ";}
  .testBar{position:sticky; top:62px; z-index:20; margin:0 -4px 12px;}
  .testBarIn{display:flex; align-items:center; gap:10px; background:var(--card); border:2px solid var(--line); border-radius:14px; padding:8px 10px 8px 14px; font-size:13px; font-weight:700;}
  .thinBar{flex:1; height:10px; background:var(--line); border-radius:6px; overflow:hidden;}
  .thinBar span{display:block; height:100%; background:var(--good); transition:width 0.3s;}
  .testSection{font-size:13px; font-weight:800; color:var(--sub); margin:18px 4px 8px; letter-spacing:0.05em;}
  .tq{position:relative; padding:18px 18px 16px;}
  .tqNo{position:absolute; top:14px; right:16px; font-size:12px; color:var(--sub); font-weight:700;}
  .tqLabel{font-size:12px; color:var(--sub); font-weight:700; margin-bottom:6px;}
  .tqPrompt{font-size:19px; font-weight:800; margin:0 40px 12px 0; line-height:1.4;}
  .tqShown{font-size:16px; font-weight:600; color:var(--accent); margin:-4px 0 12px;}
  .tqShownInline{display:block; font-size:14px; color:var(--accent); font-weight:600;}
  .tfRow{display:grid; grid-template-columns:1fr 1fr; gap:10px;}
  .tfBtn{padding:12px; font-size:15px;}
  .tfBtn.on{border-color:var(--accent); background:var(--accent-bg); box-shadow:0 3px 0 var(--accent);}
  .mcGrid{display:grid; grid-template-columns:1fr 1fr; gap:8px;}
  .mcGrid .choice{margin:0; height:100%;}
  @media (max-width:520px){ .mcGrid{grid-template-columns:1fr;} }
  .matchRow{display:grid; grid-template-columns:minmax(90px,38%) 1fr; gap:10px; align-items:center; padding:7px 0; border-top:1px dashed var(--line);}
  .matchRow:first-of-type{border-top:none;}
  .matchTerm{font-weight:800;}
  .matchRow select{width:100%; min-width:0;}
  .matchRow select.on{border-color:var(--accent);}
  .submitCard{text-align:center;}
  .warnBox{background:var(--accent-bg); border-radius:12px; padding:12px; margin-bottom:12px; font-size:14px;}
  .resultCard{text-align:center;}
  .ring{display:block; margin:0 auto 6px;}
  .ringArc{animation:ringFill 1s cubic-bezier(.3,.8,.3,1) 0.1s forwards;}
  @keyframes ringFill{ to{ stroke-dashoffset:var(--to); } }
  .ringTxt{font-size:26px; font-weight:800; fill:var(--ink); font-family:inherit;}
  .resultScore{font-size:18px; font-weight:800;}
  .resultMeta{display:flex; gap:14px; justify-content:center; flex-wrap:wrap; font-size:13px; font-weight:700; color:var(--sub); margin-top:6px;}
  .tq.review.ok{border-color:color-mix(in srgb, var(--good) 45%, var(--line));}
  .tq.review.ng{border-color:color-mix(in srgb, var(--bad) 45%, var(--line));}
  .tqMark{position:absolute; top:12px; right:44px; font-weight:800; font-size:16px;}
  .tq.review.ok .tqMark{color:var(--good);} .tq.review.ng .tqMark{color:var(--bad);}
  @media (prefers-reduced-motion: reduce){ *{animation:none !important; transition:none !important;} .ringArc{stroke-dashoffset:var(--to);} }
  /* theme colors (user-selectable) */
  @media not (prefers-color-scheme: dark){
    :root[data-theme="pink"]{--accent:#d9577f; --accent-dark:#ad3a60; --accent-bg:#fde4ec; --bg:#fdf6f8; --line:#f2dfe6;}
    :root[data-theme="blue"]{--accent:#3b7dd8; --accent-dark:#285ea9; --accent-bg:#e3eefc; --bg:#f4f7fc; --line:#dde6f1;}
    :root[data-theme="mint"]{--accent:#2f9e7a; --accent-dark:#1f7658; --accent-bg:#dcf3ea; --bg:#f3faf7; --line:#d8eae2;}
    :root[data-theme="purple"]{--accent:#8a5cd1; --accent-dark:#6a40ab; --accent-bg:#efe6fb; --bg:#f8f5fd; --line:#e5ddf2;}
    :root[data-theme="orange"]{--accent:#e2742a; --accent-dark:#b3561a; --accent-bg:#fdebdc; --bg:#fdf7f1; --line:#f0e2d4;}
  }
  @media (prefers-color-scheme: dark){
    :root[data-theme="pink"]{--accent:#f28fb0; --accent-dark:#c2607f; --accent-bg:#3d2230; --on-accent:#25121a;}
    :root[data-theme="blue"]{--accent:#7fb2f5; --accent-dark:#4f81c4; --accent-bg:#1f2c3f; --on-accent:#0f1826;}
    :root[data-theme="mint"]{--accent:#6fd3ad; --accent-dark:#3f9b78; --accent-bg:#193229; --on-accent:#0d1f18;}
    :root[data-theme="purple"]{--accent:#b797f0; --accent-dark:#8765c2; --accent-bg:#2c2240; --on-accent:#1a1228;}
    :root[data-theme="orange"]{--accent:#f5a064; --accent-dark:#c2733d; --accent-bg:#3a2718; --on-accent:#24170c;}
  }
  /* lion logo + theme picker */
  .logo{background:none; box-shadow:none; width:42px; height:42px; border-radius:0; display:block;}
  .logo svg{width:42px; height:42px; display:block; filter:drop-shadow(0 2px 0 color-mix(in srgb, var(--accent-dark) 35%, transparent)); transition:transform 0.3s;}
  @media (hover: hover){ .brand:hover .logo svg{transform:rotate(-8deg) scale(1.05);} }
  .appActions{display:flex; gap:8px; align-items:center;}
  .themeWrap{position:relative;}
  .themeBtn{width:40px; height:36px; padding:0; border-radius:20px; display:grid; place-items:center; background:var(--card);}
  .themeDot{width:18px; height:18px; border-radius:50%; background:conic-gradient(#d9577f 0 25%, #3b7dd8 0 50%, #2f9e7a 0 75%, #e2742a 0); box-shadow:0 0 0 2px var(--card), 0 0 0 4px var(--accent);}
  .pop{position:absolute; top:calc(100% + 8px); right:0; z-index:70; background:var(--card); border:2px solid var(--line); border-radius:18px; box-shadow:0 10px 30px rgba(0,0,0,0.12), 0 3px 0 var(--line); padding:12px; display:none; animation:popIn 0.18s ease-out;}
  .pop.open{display:block;}
  @keyframes popIn{ from{opacity:0; transform:translateY(-6px) scale(0.97);} to{opacity:1; transform:none;} }
  .popTitle{font-size:12px; font-weight:800; color:var(--sub); margin:0 4px 8px;}
  .swatches{display:grid; grid-template-columns:repeat(3, 76px); gap:8px;}
  .swatch{display:flex; flex-direction:column; align-items:center; gap:4px; padding:8px 4px; border-radius:14px; font-size:11.5px; box-shadow:none; border:2px solid transparent; background:transparent;}
  @media (hover: hover){ .swatch:hover{background:var(--accent-bg);} }
  .swatch i{width:30px; height:30px; border-radius:50%; display:block; box-shadow:inset 0 -3px 0 rgba(0,0,0,0.18);}
  .swatch.on{border-color:var(--accent); background:var(--accent-bg);}
  .swatch.on i::after{content:"✓"; color:#fff; font-style:normal; font-weight:800; display:grid; place-items:center; height:100%; font-size:15px;}
  /* pretty select (pill dropdown) */
  .psel{position:relative; display:inline-block;}
  .pselNative{display:none !important;}
  .pselBtn{display:inline-flex; align-items:center; gap:6px; padding:7px 12px 7px 10px; border-radius:999px; background:var(--accent-bg); border-color:transparent; color:var(--accent); font-size:13px; box-shadow:0 3px 0 color-mix(in srgb, var(--accent) 30%, transparent);}
  @media (hover: hover){ .pselBtn:hover{background:var(--accent-bg); filter:brightness(0.98);} }
  .pselIcon{font-size:14px; line-height:1;}
  .pselLbl{color:var(--ink); max-width:180px; overflow:hidden; text-overflow:ellipsis; white-space:nowrap;}
  .pselChev{width:12px; height:12px; transition:transform 0.2s;}
  .psel.open .pselChev{transform:rotate(180deg);}
  .psel.open .pselBtn{background:var(--accent); color:var(--on-accent);}
  .psel.open .pselLbl{color:var(--on-accent);}
  .pselMenu{position:absolute; top:calc(100% + 8px); left:0; z-index:50; min-width:100%; max-width:calc(100vw - 32px); max-height:min(320px, 60vh); overflow:auto; background:var(--card); border:2px solid var(--line); border-radius:16px; padding:6px; box-shadow:0 10px 30px rgba(0,0,0,0.12), 0 3px 0 var(--line); display:none; animation:popIn 0.16s ease-out;}
  .psel.open .pselMenu{display:block;}
  .psel.alignRight .pselMenu{left:auto; right:0;}
  .pselOpt{display:flex; align-items:center; gap:8px; width:100%; text-align:left; white-space:nowrap; padding:9px 12px; border:none; box-shadow:none; background:transparent; border-radius:10px; font-size:13.5px; font-weight:700;}
  .pselOpt::before{content:""; width:16px; flex:none; text-align:center; color:var(--accent);}
  .pselOpt.on{background:var(--accent-bg); color:var(--accent);}
  .pselOpt.on::before{content:"✓";}
  .pselOpt:active{transform:none;}
  /* remaining native selects (e.g. matching test) */
  select{appearance:none; -webkit-appearance:none; padding-right:30px; background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 12'%3E%3Cpath d='M3 4.5l3 3 3-3' fill='none' stroke='%23999' stroke-width='1.8' stroke-linecap='round'/%3E%3C/svg%3E"); background-repeat:no-repeat; background-position:right 10px center; background-size:12px; border-radius:12px;}
  /* flashcard: both faces centered */
  .flip-outer{overflow:visible; background:transparent; border:none; box-shadow:none; padding:0;}
  .flip-inner{transition:transform 0.55s cubic-bezier(.4,.2,.2,1);}
  .flip-face{display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; min-height:270px; padding:30px 22px; background:var(--card); border:2px solid var(--line); border-radius:22px; box-shadow:0 4px 0 var(--line);}
  .flip-face.back{text-align:center; padding:30px 22px; background:linear-gradient(180deg, var(--accent-bg), var(--card) 65%);}
  .flip-face.front .term{font-size:28px; font-weight:800;}
  .flip-outer{position:relative;}
  .cardStar{z-index:3;}
  #cardDir{flex:0 0 auto;}
  .flip-face.front .term.jpTerm{font-size:24px; line-height:1.45;}
  .backTerm{font-size:14px; font-weight:700; color:var(--sub); margin-bottom:6px;}
  .gloss-big{font-size:26px; font-weight:800; color:var(--accent); margin:2px 0 6px; line-height:1.4;}
  .context-toggle{margin-top:14px;}
  .context-toggle button{font-size:12.5px; padding:6px 14px; border-radius:20px;}
  .context-box{width:100%; max-width:560px; text-align:center; border-top:2px dashed var(--line);}
  .context-box .en{font-size:14.5px; margin-bottom:6px;}
  .context-box .jp{border-top:none; margin-top:0; padding-top:0; font-size:13.5px;}
  .flipHint{display:inline-flex; align-items:center; gap:6px; margin-top:14px; font-size:12px; color:var(--sub); font-weight:700;}
  .flipHint svg{width:14px; height:14px;}
  /* toast notices (update / backup) */
  .toastHost{position:fixed; left:0; right:0; top:calc(env(safe-area-inset-top) + 70px); z-index:90; display:flex; flex-direction:column; align-items:center; gap:10px; padding:0 12px; pointer-events:none;}
  .toast{pointer-events:auto; width:100%; max-width:520px; display:flex; gap:12px; align-items:flex-start; background:var(--card); border:2px solid var(--accent); border-radius:18px; padding:14px 14px 14px 16px; box-shadow:0 12px 30px rgba(0,0,0,0.16), 0 3px 0 var(--accent-dark); animation:toastIn 0.35s cubic-bezier(.2,.9,.3,1.2);}
  .toast.leaving{animation:toastOut 0.25s ease-in forwards;}
  @keyframes toastIn{ from{opacity:0; transform:translateY(-16px) scale(0.97);} to{opacity:1; transform:none;} }
  @keyframes toastOut{ to{opacity:0; transform:translateY(-12px);} }
  .toastIcon{font-size:26px; line-height:1.1;}
  .toastBody{flex:1; min-width:0;}
  .toastTitle{font-weight:800; font-size:15px; color:var(--accent);}
  .toastBody ul{margin:6px 0 0; padding-left:18px; font-size:13px; color:var(--ink); line-height:1.6;}
  .toastActions{display:flex; gap:8px; margin-top:10px;}
  .toastClose{border:none; box-shadow:none; background:transparent; font-size:20px; line-height:1; padding:2px 6px; color:var(--sub);}
  .backupLast{font-size:12.5px; font-weight:700; margin-bottom:2px;}
  .versionNote{text-align:center; font-size:11px; color:var(--sub); margin:18px 0 4px;}
  /* study sets */
  .setListHead{margin:2px 2px 14px;}
  .setListTitle{font-size:18px; font-weight:800; margin-bottom:2px;}
  .setCard{display:flex; align-items:center; gap:14px; width:100%; text-align:left; padding:16px; margin-bottom:12px; border-radius:20px; background:var(--card); font-weight:600; color:var(--ink);}
  .setBadge{flex:none; width:54px; height:54px; border-radius:16px; background:var(--accent); color:var(--on-accent); display:grid; place-items:center; font-size:24px; font-weight:800; box-shadow:0 3px 0 var(--accent-dark);}
  .allSet .setBadge{background:var(--accent-bg); box-shadow:0 3px 0 color-mix(in srgb, var(--accent) 35%, transparent);}
  .setMain{flex:1; min-width:0; display:flex; flex-direction:column; gap:3px;}
  .setName{font-size:17px; font-weight:800;}
  .setSub{font-size:12.5px; color:var(--sub);}
  .setStats{display:flex; flex-wrap:wrap; gap:6px; margin-top:4px;}
  .setStats span{font-size:11.5px; font-weight:700; color:var(--accent); background:var(--accent-bg); border-radius:20px; padding:2px 9px;}
  .setStats span.zero{color:var(--sub); background:transparent; border:1px dashed var(--line);}
  .learnBar.mini{height:8px; margin:6px 0 0;}
  .setChev{flex:none; width:22px; height:22px; color:var(--sub);}
  .setChev svg{width:22px; height:22px;}
  .setDivider{font-size:12px; font-weight:800; color:var(--sub); margin:18px 4px 10px;}
  .setBar{display:flex; align-items:center; gap:12px; margin-bottom:12px;}
  .backBtn{display:inline-flex; align-items:center; gap:4px; padding:8px 14px 8px 10px; border-radius:999px; font-size:13px; flex:none;}
  .backBtn svg{width:16px; height:16px;}
  .setBarTitle{min-width:0;}
  .setBarName{font-size:17px; font-weight:800; line-height:1.25;}
  .setBarSub{font-size:12px; color:var(--sub); white-space:nowrap; overflow:hidden; text-overflow:ellipsis;}
  /* ===== test: setup ===== */
  .testHero{display:flex; align-items:center; gap:16px; padding:18px; background:linear-gradient(135deg, var(--accent-bg), var(--card) 75%);}
  .testHeroLion svg{width:68px; height:68px; display:block; animation:floaty 3s ease-in-out infinite;}
  .testHeroTitle{font-size:21px; font-weight:800; line-height:1.3;}
  .testHeroSub{font-size:13px; color:var(--sub); font-weight:700;}
  .bestChip{display:inline-block; margin-top:6px; font-size:12px; font-weight:800; color:var(--accent); background:var(--card); border:2px solid var(--accent-bg); border-radius:20px; padding:2px 10px;}
  .setupSec{margin:18px 2px 0;}
  .setupLabel{font-size:13.5px; font-weight:800; margin:0 2px 8px; color:var(--ink);}
  .setupLabel b{color:var(--accent); margin-left:6px;}
  .chipRow{display:flex; gap:8px; flex-wrap:wrap;}
  .chipRow button{min-width:56px; border-radius:999px; padding:8px 14px; font-size:14px;}
  .chipRow button.on{background:var(--accent); border-color:var(--accent); color:var(--on-accent); box-shadow:0 3px 0 var(--accent-dark);}
  .typeGrid{display:grid; grid-template-columns:1fr 1fr; gap:10px;}
  .typeTile{position:relative; display:flex; flex-direction:column; align-items:flex-start; gap:2px; text-align:left; padding:14px; border-radius:18px; background:var(--card); opacity:0.7;}
  .typeTile.on{opacity:1; border-color:var(--accent); background:var(--accent-bg); box-shadow:0 3px 0 var(--accent);}
  .ttIcon{font-size:24px; line-height:1.2;}
  .ttName{font-size:15px; font-weight:800;}
  .ttDesc{font-size:11.5px; color:var(--sub); font-weight:600;}
  .ttCheck{position:absolute; top:10px; right:10px; width:22px; height:22px; border-radius:50%; border:2px solid var(--line); display:grid; place-items:center; font-size:12px; font-weight:800; color:transparent; background:var(--card);}
  .typeTile.on .ttCheck{background:var(--accent); border-color:var(--accent); color:var(--on-accent);}
  .startBtn{margin-top:22px; font-size:17px; padding:15px;}
  .histCard{padding:14px 12px 10px;}
  .histBars{display:flex; gap:8px; align-items:flex-end; justify-content:center; height:120px;}
  .hb{flex:1; max-width:42px; display:flex; flex-direction:column; align-items:center; gap:3px; height:100%;}
  .hbVal{font-size:11px; font-weight:800; color:var(--sub);}
  .hbBar{flex:1; width:100%; display:flex; align-items:flex-end; background:var(--bg); border-radius:8px; overflow:hidden;}
  .hbBar i{display:block; width:100%; border-radius:8px;}
  .hbBar i.g{background:var(--good);} .hbBar i.w{background:var(--warn);} .hbBar i.b{background:var(--bad);}
  .hbDate{font-size:10px; color:var(--sub);}
  .seg.small button{font-size:12px; padding:5px 10px;}

  /* ===== test: focus mode (one question per screen) ===== */
  body.examMode .nav, body.examMode .appbar, body.examMode #vocabSetBar, body.examMode #vocabSubtabs, body.examMode #panel-vocab .filterrow{display:none !important;}
  body.examMode .wrap{padding-top:12px; padding-bottom:40px;}
  .examTop{position:sticky; top:0; z-index:20; display:flex; align-items:center; gap:12px; padding:10px 0 8px; background:var(--bg);}
  .examClose{width:38px; height:38px; padding:0; border-radius:50%; font-size:16px; color:var(--sub); flex:none;}
  .examProg{flex:1; height:14px; background:var(--line); border-radius:10px; overflow:hidden;}
  .examProg span{display:block; height:100%; background:var(--good); border-radius:10px; transition:width 0.35s cubic-bezier(.3,.8,.3,1); box-shadow:inset 0 -3px 0 rgba(0,0,0,0.12);}
  .examCount{font-size:13px; font-weight:800; color:var(--sub); min-width:40px; text-align:right;}
  .examDots{display:flex; gap:6px; overflow-x:auto; padding:4px 2px 12px; scrollbar-width:none;}
  .examDots::-webkit-scrollbar{display:none;}
  .dot{flex:none; min-width:32px; height:32px; padding:0 8px; border-radius:16px; font-size:12px; box-shadow:none; color:var(--sub);}
  .dot.done{background:var(--accent-bg); border-color:var(--accent-bg); color:var(--accent);}
  .dot.cur{border-color:var(--accent); color:var(--accent); box-shadow:0 2px 0 var(--accent);}
  .examCard{padding:22px 20px 24px; min-height:52vh; display:flex; flex-direction:column; animation:qIn 0.28s ease-out;}
  @keyframes qIn{ from{opacity:0; transform:translateX(14px);} to{opacity:1; transform:none;} }
  .qType{align-self:flex-start; font-size:11.5px; font-weight:800; color:var(--accent); background:var(--accent-bg); border-radius:20px; padding:3px 10px; margin-bottom:14px;}
  .qLabel{font-size:13px; font-weight:700; color:var(--sub); margin-bottom:8px;}
  .qPrompt{font-size:28px; font-weight:800; line-height:1.35; margin-bottom:18px; word-break:break-word;}
  .qShown{align-self:flex-start; font-size:19px; font-weight:800; color:var(--accent); background:var(--accent-bg); border-radius:14px; padding:10px 16px; margin:-4px 0 22px;}
  .qHint{font-size:12px; color:var(--sub); margin-top:8px;}
  .qInput{font-size:20px !important; padding:14px 16px !important;}
  .tfBig{display:grid; grid-template-columns:1fr 1fr; gap:12px; margin-top:auto;}
  .tfBig button{display:flex; flex-direction:column; align-items:center; gap:2px; padding:16px 10px; border-radius:20px; font-size:14px;}
  .tfBig button span{font-size:34px; line-height:1.1; font-weight:800;}
  .tfO span{color:var(--good);} .tfX span{color:var(--bad);}
  .tfO.on{background:var(--good-bg); border-color:var(--good); box-shadow:0 4px 0 var(--good);}
  .tfX.on{background:var(--bad-bg); border-color:var(--bad); box-shadow:0 4px 0 var(--bad);}
  .optList{display:flex; flex-direction:column; gap:10px; margin-top:auto;}
  .opt{display:flex; align-items:center; gap:12px; text-align:left; padding:14px 16px; border-radius:16px; font-size:15.5px;}
  .optKey{flex:none; width:28px; height:28px; border-radius:9px; border:2px solid var(--line); display:grid; place-items:center; font-size:12px; font-weight:800; color:var(--sub);}
  .opt.on{border-color:var(--accent); background:var(--accent-bg); box-shadow:0 3px 0 var(--accent);}
  .opt.on .optKey{background:var(--accent); border-color:var(--accent); color:var(--on-accent);}
  .mtRows{display:flex; flex-direction:column; gap:8px; margin-bottom:16px;}
  .mtRow{display:grid; grid-template-columns:minmax(90px, 40%) 1fr; gap:10px; align-items:center; text-align:left; padding:11px 14px; border-radius:14px;}
  .mtTerm{font-weight:800; font-size:15px;}
  .mtSlot{font-size:13px; color:var(--sub); border:2px dashed var(--line); border-radius:10px; padding:6px 10px; font-weight:600;}
  .mtRow.filled .mtSlot{border-style:solid; border-color:var(--accent-bg); background:var(--accent-bg); color:var(--accent);}
  .mtRow.pick{border-color:var(--accent); box-shadow:0 3px 0 var(--accent);}
  .mtRow.pick .mtSlot{border-color:var(--accent); color:var(--accent);}
  .mtChips{display:flex; flex-wrap:wrap; gap:8px; margin-top:auto;}
  .mtChip{border-radius:999px; padding:8px 14px; font-size:13px;}
  .mtChip.used{opacity:0.35;}
  .examNav{display:flex; gap:10px; margin-top:14px;}
  .examNav button{flex:1; padding:13px; font-size:15px;}
  .examNav button:disabled{opacity:0.4;}
  .sheet.neutral{background:var(--card); border-color:var(--accent); color:var(--ink);}
  .sheet.neutral .sheetTitle{color:var(--accent);}
  .sheet.neutral .sheetBody{color:var(--sub);}

  /* ===== test: result ===== */
  .resultHero{text-align:center; padding:22px 18px 18px; background:linear-gradient(180deg, var(--accent-bg), var(--card) 55%);}
  .resultLion svg{width:96px; height:96px; display:block; margin:0 auto 4px; animation:lionHop 0.9s ease 0.1s both;}
  @keyframes lionHop{ 0%{transform:translateY(10px) scale(0.8); opacity:0;} 60%{transform:translateY(-8px) scale(1.05); opacity:1;} 100%{transform:none;} }
  .resultGrade{font-size:30px; font-weight:800; color:var(--accent); line-height:1.25;}
  .resultMsg{font-size:13.5px; color:var(--sub); font-weight:700; margin-bottom:16px;}
  .scoreBox{background:var(--card); border:2px solid var(--line); border-radius:18px; padding:14px; margin-bottom:16px;}
  .scoreMain{font-weight:800; line-height:1;}
  .scoreMain b{font-size:52px; color:var(--ink);}
  .scoreMain span{font-size:20px; color:var(--sub); margin-left:4px;}
  .scoreStats{display:grid; grid-template-columns:repeat(3,1fr); margin-top:12px; border-top:2px dashed var(--line); padding-top:10px;}
  .scoreStats div{display:flex; flex-direction:column; gap:2px;}
  .scoreStats span{font-size:11px; color:var(--sub); font-weight:700;}
  .scoreStats b{font-size:17px;}
  .resultBtns{display:flex; flex-direction:column; gap:10px;}
  .resultBtnRow{display:grid; grid-template-columns:1fr 1fr; gap:10px;}
  .reviewHead{display:flex; justify-content:space-between; align-items:center; gap:10px; margin:22px 2px 10px;}
  .reviewList{padding:4px 16px;}
  .rvRow{display:flex; gap:12px; align-items:flex-start; padding:12px 0; border-top:1px dashed var(--line);}
  .rvRow:first-child{border-top:none;}
  .rvMark{flex:none; width:26px; height:26px; border-radius:50%; display:grid; place-items:center; font-size:13px; font-weight:800; color:#fff; margin-top:2px;}
  .rvRow.ok .rvMark{background:var(--good);} .rvRow.ng .rvMark{background:var(--bad);}
  .rvMain{flex:1; min-width:0;}
  .rvQ{font-weight:800; font-size:15px;}
  .rvShown{display:block; font-size:12.5px; color:var(--accent); font-weight:700;}
  .rvA{font-size:13px; color:var(--sub);}
  .rvA.ng{color:var(--bad);} .rvA.ok{color:var(--good); font-weight:700;}
  .rvType{flex:none; font-size:10.5px; font-weight:800; color:var(--sub); border:1px solid var(--line); border-radius:10px; padding:1px 7px; margin-top:3px;}
  /* match leaderboard */
  .rkCard{padding:16px 16px 12px; margin-top:14px; text-align:left;}
  .rankAfter .rkCard{margin-top:18px;}
  .rkHead{display:flex; align-items:center; gap:8px; margin-bottom:10px;}
  .rkTitle{font-size:16px; font-weight:800;}
  .rkSet{font-size:11.5px; font-weight:800; color:var(--accent); background:var(--accent-bg); border-radius:20px; padding:2px 10px;}
  .rkList{list-style:none; margin:0; padding:0;}
  .rkList li{display:grid; grid-template-columns:34px 1fr auto; align-items:center; gap:8px; padding:8px 10px; border-radius:12px; font-size:14.5px;}
  .rkList li:nth-child(odd){background:var(--bg);}
  .rkList li.me{background:var(--accent-bg); font-weight:800;}
  .rkList li.fresh{animation:popScale 0.6s ease 2;}
  .rkList li.sep{margin-top:6px; border-top:2px dashed var(--line); border-radius:0 0 12px 12px;}
  .rkPos{font-size:18px; text-align:center; line-height:1;}
  .rkNum{display:inline-grid; place-items:center; width:24px; height:24px; border-radius:50%; background:var(--line); font-size:12px; font-weight:800; color:var(--sub);}
  .rkName{min-width:0; overflow:hidden; text-overflow:ellipsis; white-space:nowrap;}
  .rkName small{color:var(--accent); font-weight:700;}
  .rkTime{font-variant-numeric:tabular-nums; font-weight:800;}
  .rkMsg{font-size:13px; color:var(--sub); text-align:center; padding:10px 0 4px;}
  .rkMsg.small{font-size:12px; padding-top:8px;}
  .rkFoot{font-size:12.5px; color:var(--sub); margin-top:8px; display:flex; align-items:center; gap:4px; justify-content:flex-end;}
  .rkJoin{background:var(--accent-bg); border-radius:14px; padding:12px; margin-bottom:10px;}
  .rkJoinRow{display:flex; gap:8px;}
  .rkJoinRow input{flex:1; min-width:0; font-size:15px; padding:9px 12px;}
  button.ghost.small{font-size:12px; padding:2px 6px;}
  /* match tiles: fixed columns, bigger on wide screens */
  .matchGrid{grid-template-columns:repeat(3, 1fr); gap:10px;}
  .matchTile{min-height:76px; font-size:14.5px; line-height:1.4; padding:12px 10px; word-break:normal; overflow-wrap:break-word;}
  @media (max-width:560px){
    .matchGrid{grid-template-columns:repeat(2, 1fr); gap:9px;}
    .matchTile{min-height:62px; padding:10px 12px;}
  }
  @media (min-width:720px){
    .matchGrid{grid-template-columns:repeat(4, 1fr); gap:14px;}
    .matchTile{min-height:108px; font-size:18px; padding:16px 14px; border-radius:18px;}
    .matchTop{font-size:14px;}
    .matchClock{font-size:22px;}
  }
  .rkSync{font-size:11px; color:var(--sub); margin-left:4px; animation:fadePulse 1.2s ease-in-out infinite;}
  @keyframes fadePulse{ 50%{opacity:0.35;} }
</style>
</head>
<body>
<header class="appbar">
  <div class="appbarIn">
    <div class="brand"><span class="logo"><svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><g style="fill:var(--accent-dark)"><circle cx="53.0" cy="33.0" r="9"/><circle cx="50.2" cy="43.5" r="9"/><circle cx="42.5" cy="51.2" r="9"/><circle cx="32.0" cy="54.0" r="9"/><circle cx="21.5" cy="51.2" r="9"/><circle cx="13.8" cy="43.5" r="9"/><circle cx="11.0" cy="33.0" r="9"/><circle cx="13.8" cy="22.5" r="9"/><circle cx="21.5" cy="14.8" r="9"/><circle cx="32.0" cy="12.0" r="9"/><circle cx="42.5" cy="14.8" r="9"/><circle cx="50.2" cy="22.5" r="9"/></g><g style="fill:var(--accent)"><circle cx="48.4" cy="37.4" r="7"/><circle cx="44.0" cy="45.0" r="7"/><circle cx="36.4" cy="49.4" r="7"/><circle cx="27.6" cy="49.4" r="7"/><circle cx="20.0" cy="45.0" r="7"/><circle cx="15.6" cy="37.4" r="7"/><circle cx="15.6" cy="28.6" r="7"/><circle cx="20.0" cy="21.0" r="7"/><circle cx="27.6" cy="16.6" r="7"/><circle cx="36.4" cy="16.6" r="7"/><circle cx="44.0" cy="21.0" r="7"/><circle cx="48.4" cy="28.6" r="7"/><circle cx="32" cy="33" r="19"/></g><circle cx="19.5" cy="21.5" r="5.5" fill="#ffd9a3"/><circle cx="19.5" cy="21.5" r="2.8" fill="#f2a877"/><circle cx="44.5" cy="21.5" r="5.5" fill="#ffd9a3"/><circle cx="44.5" cy="21.5" r="2.8" fill="#f2a877"/><ellipse cx="32" cy="35" rx="15.5" ry="14.5" fill="#ffe3b8"/><ellipse cx="25.5" cy="32" rx="2.3" ry="2.9" fill="#3a2718"/><circle cx="26.3" cy="31" r="0.9" fill="#fff"/><ellipse cx="38.5" cy="32" rx="2.3" ry="2.9" fill="#3a2718"/><circle cx="39.3" cy="31" r="0.9" fill="#fff"/><ellipse cx="21.5" cy="38.5" rx="3" ry="2" fill="#ff8fa3" opacity=".55"/><ellipse cx="42.5" cy="38.5" rx="3" ry="2" fill="#ff8fa3" opacity=".55"/><ellipse cx="32" cy="40.5" rx="6.5" ry="5" fill="#fff4e2"/><path d="M29.2 36.8h5.6c.8 0 1.2.9.7 1.5l-2.8 2.6a1 1 0 0 1-1.4 0l-2.8-2.6c-.5-.6-.1-1.5.7-1.5z" fill="#6b3a26"/><path d="M32 40.6v1.6M32 42.2c-.9 1.6-2.9 1.9-4 .6M32 42.2c.9 1.6 2.9 1.9 4 .6" fill="none" stroke="#6b3a26" stroke-width="1.2" stroke-linecap="round"/></svg></span><div><div class="brandTitle">ナルニア国物語</div><div class="brandSub">期末試験対策ツール</div></div></div>
    <div class="appActions">
      <div class="streakChip" id="streakChip"></div>
      <div class="themeWrap">
        <button class="themeBtn" id="themeBtn" aria-label="テーマカラーを変える" title="テーマカラー"><span class="themeDot"></span></button>
        <div class="pop" id="themePop"><div class="popTitle">テーマカラー</div><div class="swatches" id="swatches"></div></div>
      </div>
    </div>
  </div>
</header>
<div class="navHost">
  <nav class="nav" id="nav">
    <button class="navItem" data-nav="home" aria-label="ホーム"><span class="navPill"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M11.1 2.9a1.4 1.4 0 0 1 1.8 0l8.3 7.1c.9.8.4 2.3-.8 2.3H19v7.4c0 .9-.7 1.6-1.6 1.6h-3.2v-5.1a2.2 2.2 0 0 0-4.4 0v5.1H6.6c-.9 0-1.6-.7-1.6-1.6v-7.4H3.6c-1.2 0-1.7-1.5-.8-2.3z"/></svg></span><span class="navLbl">ホーム</span></button>
    <button class="navItem" data-nav="vocab" aria-label="単語"><span class="navPill"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="8" y="2.5" width="13" height="15.5" rx="3" opacity=".4"/><rect x="3" y="6" width="13.5" height="15.5" rx="3"/><path d="M9.75 9.6 7.1 17.4h1.9l.5-1.6h2.6l.5 1.6h1.9l-2.65-7.8zm-.05 4.6.85-2.7.85 2.7z" class="knock"/></svg></span><span class="navLbl">単語</span></button>
    <button class="navItem" data-nav="practice" aria-label="練習"><span class="navPill"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M15.6 3.4a2.3 2.3 0 0 1 3.2 0l1.8 1.8a2.3 2.3 0 0 1 0 3.2L9.9 19.1l-5.6 1.6a.8.8 0 0 1-1-1l1.6-5.6z"/><path d="M13.6 5.4l5 5" class="knockLine"/></svg></span><span class="navLbl">練習</span></button>
    <button class="navItem" data-nav="summary" aria-label="まとめ"><span class="navPill"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M2 6.1c0-.9.7-1.6 1.6-1.6 3.1 0 5.8.8 7.4 2.3v13.7c-1.8-1.3-4.4-1.9-7.4-1.9-.9 0-1.6-.7-1.6-1.6zm20 0c0-.9-.7-1.6-1.6-1.6-3.1 0-5.8.8-7.4 2.3v13.7c1.8-1.3 4.4-1.9 7.4-1.9.9 0 1.6-.7 1.6-1.6z"/></svg></span><span class="navLbl">まとめ</span></button>
    <button class="navItem" data-nav="review" aria-label="復習"><span class="navPill"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3.5a8.5 8.5 0 0 1 7.1 3.8V5.2a1.4 1.4 0 0 1 2.8 0v5.6c0 .8-.6 1.4-1.4 1.4h-5.6a1.4 1.4 0 0 1 0-2.8h2.3A5.7 5.7 0 1 0 17.7 15a1.4 1.4 0 1 1 2.5 1.3A8.5 8.5 0 1 1 12 3.5z"/></svg><span class="badge" id="reviewBadge" style="display:none"></span></span><span class="navLbl">復習</span></button>
  </nav>
</div>
<main class="wrap">
  <div class="panel active" id="panel-home">
    <div id="homeArea"></div>
  </div>

  <div class="panel" id="panel-practiceSets">
    <div id="practiceSetList"></div>
  </div>
  <div class="setBar" id="practiceSetBar" style="display:none">
      <button class="backBtn" id="practiceBack"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>セット一覧</button>
      <div class="setBarTitle"><div class="setBarName" id="practiceSetName"></div><div class="setBarSub" id="practiceSetSub"></div></div>
    </div>
  <div class="seg" id="practiceSeg" style="display:none">
    <button data-p="underline">下線部訳</button>
    <button data-p="quiz">読解クイズ</button>
    <button data-p="grammar">文法</button>
    <button data-p="kotest">小テスト</button>
  </div>

  <div class="panel" id="panel-vocab">
    <div id="vocabSetList"></div>
    <div id="vocabSetView" style="display:none">
    <div class="setBar" id="vocabSetBar">
      <button class="backBtn" id="vocabBack"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>セット一覧</button>
      <div class="setBarTitle"><div class="setBarName" id="vocabSetName"></div><div class="setBarSub" id="vocabSetSub"></div></div>
    </div>
    <div class="subtabs" id="vocabSubtabs">
      <div class="subtab active" data-vmode="card">カード</div>
      <div class="subtab" data-vmode="learn">学習</div>
      <div class="subtab" data-vmode="test">テスト</div>
      <div class="subtab" data-vmode="match">マッチ</div>
      <div class="subtab" data-vmode="list">一覧</div>
    </div>
    <div class="filterrow">
      <div style="display:none"><select id="vocabRound"></select><select id="vocabChapter"></select></div>
      <select id="ktNo" style="display:none"></select>
      <select id="vocabFilter">
        <option value="all">すべて表示</option>
        <option value="star">⭐️ だけ</option>
        <option value="due">復習が必要な語のみ</option>
      </select>
      <div class="seg small" id="cardDir">
        <button data-d="en">英語 ▶︎ 日本語</button>
        <button data-d="jp">日本語 ▶︎ 英語</button>
      </div>
      <span class="progress" id="vocabProgress"></span>
    </div>
    <div id="vocabArea"></div>
    </div>
  </div>

  <div class="panel" id="panel-underline">
    <div style="display:none"><select id="underlineChapter"></select></div>
    <div id="underlineArea"></div>
  </div>

  <div class="panel" id="panel-quiz">
    <div class="subtabs" id="quizSubtabs">
      <div class="subtab active" data-qmode="translate">日本語訳を選ぶ</div>
      <div class="subtab" data-qmode="comprehension">内容理解</div>
    </div>
    <div style="display:none"><select id="quizChapter"></select></div>
    <div id="quizArea"></div>
  </div>

  <div class="panel" id="panel-grammar">
    <div id="grammarArea"></div>
  </div>

  <div class="panel" id="panel-kotest">
    <p class="lead" style="margin-top:0">授業の小テストで実際に出た穴埋め問題です。期末試験に出やすい重要表現なので優先的に押さえましょう。</p>
    <div id="kotestArea"></div>
  </div>

  <div class="panel" id="panel-summary">
    <div id="summaryArea"></div>
  </div>

  <div class="panel" id="panel-review">
    <div id="reviewArea"></div>
  </div>
</main>
<div class="sheet" id="sheet" aria-live="polite"></div>
<div class="toastHost" id="toastHost"></div>

<script>
const VOCAB = __VOCAB_JSON__;
const UNDERLINE = __UNDERLINE_JSON__;
const QUIZ = __QUIZ_JSON__;
const GRAMMAR = __GRAMMAR_JSON__;
const COMPREHENSION = __COMPREHENSION_JSON__;
const SUMMARY = __SUMMARY_JSON__;
const KOTEST = __KOTEST_JSON__;
</script>
<script>
(function(){

const STORAGE_KEY = 'narnia-progress';
// ---- toast + "アップデートしました" notice ----
const APP_VERSION = "__APP_VERSION__";
const CHANGELOG = __CHANGELOG_JSON__;
const SEEN_VERSION_KEY = 'narnia-app-version';

function showToast(icon, title, items, actions){
  const host = document.getElementById('toastHost');
  const el = document.createElement('div');
  el.className = 'toast';
  el.setAttribute('role', 'status');
  el.innerHTML = `
    <div class="toastIcon">${icon}</div>
    <div class="toastBody">
      <div class="toastTitle">${title}</div>
      ${items && items.length ? `<ul>${items.map(t=>`<li>${escapeHtml(t)}</li>`).join('')}</ul>` : ''}
      <div class="toastActions"></div>
    </div>
    <button class="toastClose" aria-label="閉じる">×</button>`;
  const close = ()=>{ el.classList.add('leaving'); setTimeout(()=>el.remove(), 250); };
  el.querySelector('.toastClose').onclick = close;
  const row = el.querySelector('.toastActions');
  (actions || []).forEach(a=>{
    const b = document.createElement('button');
    b.className = a.primary ? 'primary small' : 'small';
    b.textContent = a.label;
    b.onclick = ()=>{ a.onclick(); if(a.close !== false) close(); };
    row.appendChild(b);
  });
  if(!row.children.length) row.remove();
  host.appendChild(el);
  return {close};
}

function showUpdateNotice(){
  let seen = null;
  try{ seen = localStorage.getItem(SEEN_VERSION_KEY); }catch(e){}
  let hasProgress = false;
  try{ hasProgress = !!localStorage.getItem(STORAGE_KEY); }catch(e){}
  try{ localStorage.setItem(SEEN_VERSION_KEY, APP_VERSION); }catch(e){}
  if(seen === APP_VERSION) return;
  if(!seen && !hasProgress) return;  // first visit ever: nothing to announce
  // Everything newer than the version this device saw last (CHANGELOG is newest first).
  const fresh = [];
  for(const [ver, items] of CHANGELOG){ if(ver === seen) break; fresh.push(...items); }
  showToast('🎉', `アップデートしました（${APP_VERSION.replace(/\./g,'/')}）`, fresh.slice(0, 6));
}

// While the page stays open, look for a newer published version and offer a reload.
let newerVersionShown = false;
async function checkForNewerVersion(){
  if(newerVersionShown || !/^https?:/.test(location.protocol)) return;
  try{
    const res = await fetch(location.pathname + '?v=' + Date.now(), {cache: 'no-store'});
    const text = await res.text();
    const m = text.match(/const APP_VERSION = "([^"]+)"/);
    if(m && m[1] !== APP_VERSION){
      newerVersionShown = true;
      showToast('✨', '新しいバージョンがあります', ['更新すると最新の機能・問題が使えます（学習記録はそのまま残ります）'],
        [{label: '今すぐ更新', primary: true, onclick: ()=>{ store.save(true); location.reload(); }}]);
    }
  }catch(e){}
}
document.addEventListener('visibilitychange', ()=>{ if(document.visibilityState === 'visible') checkForNewerVersion(); });
setInterval(checkForNewerVersion, 15*60*1000);


const CHAPTER_COUNT = Math.max(0, ...VOCAB.map(v=>v.chapter), ...QUIZ.map(q=>q.chapter));

function defaultData(){
  return {
    version: 6,
    vocab: {},               // idx -> {box, due}
    underlineDone: {},       // idx -> true
    underlineWrong: {},      // idx -> true
    quizWrong: {},           // idx -> true
    quizScore: {correct:0, total:0},
    grammarWrong: {},        // idx -> true
    grammarScore: {correct:0, total:0},
    comprehensionWrong: {},  // idx -> true
    comprehensionScore: {correct:0, total:0},
    kotestWrong: {},         // idx -> true
    kotestScore: {correct:0, total:0},
    learn: {},               // vocab idx -> 1 (学習中) | 2 (習得)  学習モード
    learnWritten: true,      // 学習モードで記述問題を出すか
    cardDir: 'en',           // カードの向き：'en'＝英語→日本語、'jp'＝日本語→英語
    starred: {},             // vocab idx -> true  ⭐️マーク
    listHide: 'none',        // 一覧で隠す側：'none' | 'en' | 'jp'
    matchBest: {},           // "round|chapter" -> best time (ms)  マッチ
    testSettings: {count:10, types:{tf:true, mc:true, written:true, matching:true}, dir:'en'},  // テスト
    testHistory: [],         // [{ts, round, chapter, correct, total, pct}]  テスト
    days: {},                // "YYYY-MM-DD" -> true  学習した日（連続記録）
    _orphans: {},            // 今のデータに無い問題の記録（消さずに保管）
  };
}

// Progress is kept in memory keyed by array index (that's what the tabs use),
// but persisted keyed by each item's stable id. That way adding, removing or
// reordering questions in a later update never shifts or drops saved progress.
// Records whose item no longer exists are parked in `_orphans` instead of
// being thrown away, so they come back if the item returns.
const ID_KEYED = {
  vocab: ()=>VOCAB, learn: ()=>VOCAB, starred: ()=>VOCAB,
  underlineDone: ()=>UNDERLINE, underlineWrong: ()=>UNDERLINE,
  quizWrong: ()=>QUIZ, grammarWrong: ()=>GRAMMAR,
  comprehensionWrong: ()=>COMPREHENSION, kotestWrong: ()=>KOTEST,
};
const BACKUP_KEY = 'narnia-progress-backup';         // daily automatic snapshot
const BACKUP_DATE_KEY = 'narnia-progress-backup-date';

function toPersisted(data){
  const out = Object.assign({}, data, {version: 6, keyedById: true});
  const orphans = data._orphans || {};
  out._orphans = {};
  Object.keys(ID_KEYED).forEach(key=>{
    const arr = ID_KEYED[key]();
    const byId = Object.assign({}, orphans[key] || {});
    Object.entries(data[key] || {}).forEach(([idx, val])=>{
      const item = arr[Number(idx)];
      if(item && item.id) byId[item.id] = val;
    });
    out[key] = byId;
  });
  return out;
}

function fromPersisted(p){
  const data = Object.assign(defaultData(), p, {version: 6});
  data._orphans = {};
  Object.keys(ID_KEYED).forEach(key=>{
    const arr = ID_KEYED[key]();
    const index = {}; arr.forEach((it, i)=>{ if(it.id) index[it.id] = i; });
    const mem = {}, orphan = Object.assign({}, (p._orphans || {})[key] || {});
    Object.entries(p[key] || {}).forEach(([id, val])=>{
      if(index[id] !== undefined){ mem[index[id]] = val; delete orphan[id]; }
      else orphan[id] = val;
    });
    data[key] = mem;
    if(Object.keys(orphan).length) data._orphans[key] = orphan;
  });
  return data;
}

function parseSaved(raw){
  const parsed = JSON.parse(raw);
  if(!parsed || typeof parsed !== 'object') return null;
  if(parsed.keyedById) return fromPersisted(parsed);
  // Older saves (version 5 and before) were keyed by array index. Those
  // indices still match the current arrays (data has only been appended
  // since), so keep them as they are and merge in any new fields.
  return Object.assign(defaultData(), parsed, {version: 6, _orphans: {}});
}

const store = {
  data: defaultData(),
  async load(){
    let raw = null;
    try{
      if(window.storage && window.storage.get){
        const r = await window.storage.get(STORAGE_KEY);
        if(r && r.value) raw = r.value;
      }
    }catch(e){}
    if(!raw){ try{ raw = localStorage.getItem(STORAGE_KEY); }catch(e){} }
    if(!raw) return;
    try{
      const parsed = JSON.parse(raw);
      // Keep an untouched copy of the old-format save before its first migration.
      if(parsed && !parsed.keyedById && !localStorage.getItem(STORAGE_KEY + '-before-v6')){
        localStorage.setItem(STORAGE_KEY + '-before-v6', raw);
      }
    }catch(e){}
    let migrated = false;
    try{
      const d = parseSaved(raw);
      if(d){
        this.data = d;
        // Re-save an old index-keyed save right away in the id-keyed format, so
        // a later update that reorders questions can't shift these records.
        migrated = !JSON.parse(raw).keyedById;
      }
    }catch(e){
      // Unreadable save: keep it aside instead of overwriting it.
      try{ localStorage.setItem(STORAGE_KEY + '-unreadable-' + Date.now(), raw); }catch(_){}
    }
    // One automatic snapshot per day (the state as of the first visit that day).
    try{
      const today = todayKey();
      if(localStorage.getItem(BACKUP_DATE_KEY) !== today){
        localStorage.setItem(BACKUP_KEY, raw);
        localStorage.setItem(BACKUP_DATE_KEY, today);
      }
    }catch(e){}
    try{ if(navigator.storage && navigator.storage.persist) navigator.storage.persist(); }catch(e){}
    if(migrated) await this.save(true);
  },
  serialize(){ return JSON.stringify(toPersisted(this.data)); },
  async save(quiet){
    if(!quiet) markStudied();  // settings-only saves don't count as a study day
    const json = this.serialize();
    try{
      if(window.storage && window.storage.set){ await window.storage.set(STORAGE_KEY, json); }
    }catch(e){}
    try{ localStorage.setItem(STORAGE_KEY, json); }catch(e){}
  }
};

// ---- backup file export / import ----
function downloadBackup(){
  const json = JSON.stringify({app: 'narnia-study-tool', exportedAt: new Date().toISOString(), appVersion: APP_VERSION, progress: toPersisted(store.data)}, null, 1);
  const blob = new Blob([json], {type: 'application/json'});
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `narnia-backup-${todayKey()}.json`;
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(()=>URL.revokeObjectURL(a.href), 1000);
  showToast('💾', 'バックアップを保存しました', [`ファイル名：narnia-backup-${todayKey()}.json`]);
}

function restoreBackupFromFile(file, onDone){
  const reader = new FileReader();
  reader.onload = ()=>{
    try{
      const obj = JSON.parse(reader.result);
      const progress = obj && obj.progress ? obj.progress : obj;
      if(!progress || typeof progress !== 'object' || !('vocab' in progress)) throw new Error('format');
      // Keep the current state aside so a wrong file can be undone by hand.
      try{ localStorage.setItem(STORAGE_KEY + '-before-restore', store.serialize()); }catch(e){}
      store.data = parseSaved(JSON.stringify(progress));
      syncStarGroups();
      store.save(true);
      onDone(true);
    }catch(e){ onDone(false); }
  };
  reader.readAsText(file);
}

function shuffle(arr){
  const a = arr.slice();
  for(let i=a.length-1;i>0;i--){
    const j = Math.floor(Math.random()*(i+1));
    [a[i],a[j]]=[a[j],a[i]];
  }
  return a;
}

function escapeHtml(s){
  return String(s).replace(/[&<>"']/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
}

function chapterSelectHtml(includeAllLabel){
  let opts = `<option value="all">${includeAllLabel}</option>`;
  for(let c=1;c<=CHAPTER_COUNT;c++) opts += `<option value="${c}">第${c}章</option>`;
  return opts;
}

function fireConfetti(container){
  const colors = ['#8a5a3b','#c9793f','#3b6d11','#a32d2d','#7891a8','#dbb35a'];
  const wrap = document.createElement('div');
  wrap.className = 'confetti';
  for(let i=0;i<14;i++){
    const s = document.createElement('span');
    s.style.left = (Math.random()*100)+'%';
    s.style.background = colors[i % colors.length];
    s.style.animationDelay = (Math.random()*0.3)+'s';
    s.style.transform = `rotate(${Math.random()*360}deg)`;
    wrap.appendChild(s);
  }
  container.appendChild(wrap);
}

// ---------- Leitner spaced repetition (vocab) ----------
const BOX_INTERVAL_DAYS = [0, 0, 1, 2, 4, 7, 14];
const MS_DAY = 86400000;

function vocabState(idx){
  return store.data.vocab[idx] || {box:0, due:0};
}
function isDue(state){
  return !state.due || state.due <= Date.now();
}
function markVocab(idx, correct){
  const cur = vocabState(idx);
  let box = cur.box || 0;
  box = correct ? Math.min(box+1, BOX_INTERVAL_DAYS.length-1) : 0;
  const due = correct ? Date.now() + BOX_INTERVAL_DAYS[box]*MS_DAY : Date.now();
  store.data.vocab[idx] = {box, due};
  store.save();
  updateStats();
}

function updateStats(){
  const learned = Object.values(store.data.vocab).filter(s=>s.box>0).length;
  const dueCount = VOCAB.reduce((n,_,i)=> n + (isDue(vocabState(i)) ? 1 : 0), 0);
  const underDone = Object.keys(store.data.underlineDone).length;
  const qs = store.data.quizScore;
  const gs = store.data.grammarScore;
  const cs = store.data.comprehensionScore;
  const ks = store.data.kotestScore;
  const wrongTotal = Object.keys(store.data.quizWrong).length + Object.keys(store.data.underlineWrong).length + Object.keys(store.data.grammarWrong).length + Object.keys(store.data.comprehensionWrong).length + Object.keys(store.data.kotestWrong).length;
  renderStreakChip();
  const statrow = document.getElementById('statrow');
  if(statrow) statrow.innerHTML = `
    <div class="stat">習得した語彙<b>${learned} / ${VOCAB.length}</b></div>
    <div class="stat">復習が必要な語<b>${dueCount}</b></div>
    <div class="stat">下線部訳 練習済み<b>${underDone} / ${UNDERLINE.length}</b></div>
    <div class="stat">クイズ正答率<b>${qs.total? Math.round(qs.correct/qs.total*100):0}%</b></div>
    <div class="stat">文法問題正答率<b>${gs.total? Math.round(gs.correct/gs.total*100):0}%</b></div>
    <div class="stat">小テスト正答率<b>${ks.total? Math.round(ks.correct/ks.total*100):0}%</b></div>
  `;
  const badge = document.getElementById('reviewBadge');
  if(wrongTotal > 0){ badge.style.display='inline-block'; badge.textContent = wrongTotal; }
  else{ badge.style.display='none'; }
}

// ================= VOCAB TAB =================
let vocabMode = 'card';
let vocabOrder = [];
let vocabIdx = 0;
let vocabFlipped = false;
let vocabShowContext = false;
let vocabChapter = 'all';
let vocabRound = 'all';
let vocabFilterMode = 'all';
// 授業の回（"第1回" など）。語彙に round が付いているものだけ回で絞り込める。
const VOCAB_ROUNDS = [...new Set(VOCAB.map(v=>v.round).filter(Boolean))];
// 「今までの小テスト」セット：round が KT_ROUND の語。kt は本文のページ順に付け直した小テストの番号。
// 「すべての単語」には入れず（授業の回の単語だけ）、⭐️ のセットには入る。
const KT_ROUND = '小テスト';
const KT_NOS = [...new Set(VOCAB.filter(v=>v.round===KT_ROUND).map(v=>v.kt))].sort((a,b)=>a-b);
let ktNo = 'all';
function isKt(i){ return VOCAB[i].round === KT_ROUND; }
// 「すべての単語」に入るか：授業の回の単語と、授業の回に同じ語がない小テストの語
function inAll(i){ return !isKt(i) || !(VOCAB[i].link||[]).length; }
// 同じ語のグループ（授業の回の語＋それと結んだ小テストの語）。⭐️はグループでそろえる。
const STAR_GROUP = (()=>{
  const byId = {}; VOCAB.forEach((v,i)=>{ byId[v.id] = i; });
  const parent = VOCAB.map((_,i)=>i);
  const find = i => parent[i]===i ? i : (parent[i] = find(parent[i]));
  VOCAB.forEach((v,i)=>(v.link||[]).forEach(id=>{ const j = byId[id]; if(j!==undefined) parent[find(i)] = find(j); }));
  const groups = {};
  VOCAB.forEach((_,i)=>{ (groups[find(i)] = groups[find(i)] || []).push(i); });
  const g = {};
  Object.values(groups).forEach(m=>{ if(m.length > 1) m.forEach(i=>{ g[i] = m; }); });
  return g;
})();
function starGroup(i){ return STAR_GROUP[i] || [i]; }
// どれか1つに⭐️があれば同じ語の全部に⭐️（前の版でつけた⭐️を引き継ぐ）。変わったら true。
function syncStarGroups(){
  let changed = false;
  const seen = new Set();
  Object.values(STAR_GROUP).forEach(m=>{
    if(seen.has(m)) return; seen.add(m);
    if(m.some(isStarred)) m.forEach(i=>{ if(!isStarred(i)){ store.data.starred[i] = true; changed = true; } });
  });
  return changed;
}
function roundLabel(item){ return item.round===KT_ROUND ? `小テスト${item.kt}` : item.round; }
function ktSubtitle(){ return KT_NOS.length ? `第${KT_NOS[0]}〜${KT_NOS[KT_NOS.length-1]}回・本文のページ順` : ''; }

// ⭐️ marks (kept per item id like the rest of the progress)
// Colors are written into the SVG itself, so the icon never depends on outside CSS.
function starSvg(on){
  return `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.9l2.75 5.75 6.3.78-4.62 4.35 1.17 6.27L12 16.97l-5.6 3.08 1.17-6.27L2.95 9.43l6.3-.78z" fill="${on ? '#F5B400' : 'none'}" stroke="${on ? '#E0A000' : '#C9A227'}" stroke-width="1.8" stroke-linejoin="round"/></svg>`;
}
function isStarred(i){ return !!store.data.starred[i]; }
function starCount(){ return VOCAB.reduce((n,_,i)=> n + (isStarred(i) && inAll(i) ? 1 : 0), 0); }   // 同じ語は1つと数える
function starBtn(i, cls){
  const on = isStarred(i);
  return `<button type="button" class="starBtn ${cls||''} ${on?'on':''}" data-vi="${i}" aria-pressed="${on}" aria-label="⭐️マーク" title="⭐️マーク（もう一度タップで外す）">${starSvg(on)}</button>`;
}
// Capture phase so a star inside a flashcard doesn't also flip the card.
document.addEventListener('click', (e)=>{
  const b = e.target.closest && e.target.closest('.starBtn');
  if(!b) return;
  e.preventDefault(); e.stopPropagation();
  const i = Number(b.dataset.vi);
  const on = !isStarred(i);
  starGroup(i).forEach(j=>{ if(on) store.data.starred[j] = true; else delete store.data.starred[j]; });
  store.save(true);
  starGroup(i).forEach(j=>document.querySelectorAll(`.starBtn[data-vi="${j}"]`).forEach(x=>{ x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); x.innerHTML = starSvg(on); }));
  if(vocabSet === 'star') showVocabSetView();
}, true);

// The ⭐️ set gathers starred words from every class; the filter can also narrow any set to ⭐️ only.
function starOnly(){ return vocabSet === 'star' || vocabFilterMode === 'star'; }
// Which word filter is active ('all' when none), so match bests / test history don't mix with filtered runs.
function vocabFilterKey(){
  const f = vocabSet === 'star' ? 'star' : vocabFilterMode;
  return (vocabRound === KT_ROUND && ktNo !== 'all') ? `${f}|kt${ktNo}` : f;
}
function emptyPoolMsg(fallback){
  return starOnly() ? '⭐️をつけた単語はまだありません。カードや一覧などで単語の☆をタップすると、ここで復習できます。' : fallback;
}

function vocabPool(){
  let idxs = VOCAB.map((_,i)=>i);
  if(vocabChapter !== 'all'){
    idxs = idxs.filter(i => VOCAB[i].chapter === Number(vocabChapter));
  }
  if(vocabRound !== 'all'){
    idxs = idxs.filter(i => VOCAB[i].round === vocabRound);
  } else {
    idxs = idxs.filter(inAll);   // 「すべての単語」と⭐️：同じ語を重ねて出さない
  }
  if(vocabRound === KT_ROUND && ktNo !== 'all') idxs = idxs.filter(i => VOCAB[i].kt === Number(ktNo));
  if(starOnly()) idxs = idxs.filter(isStarred);
  if(vocabFilterMode === 'due'){
    idxs = idxs.filter(i => isDue(vocabState(i)));
  } else if(vocabFilterMode === 'exam'){
    idxs = idxs.filter(i => VOCAB[i].exam);
  }
  return idxs;
}

// The filter now applies to every mode (card, list, learn, test, match).
function vocabPoolWithDueFilter(){ return vocabPool(); }

function buildVocabOrder(){
  const pool = vocabPoolWithDueFilter();
  const due = pool.filter(i=>isDue(vocabState(i)));
  const notDue = pool.filter(i=>!isDue(vocabState(i)));
  const grouped = {};
  due.forEach(i=>{ const b=vocabState(i).box; (grouped[b]=grouped[b]||[]).push(i); });
  let dueOrdered = [];
  Object.keys(grouped).sort((a,b)=>a-b).forEach(b=>{ dueOrdered = dueOrdered.concat(shuffle(grouped[b])); });
  notDue.sort((a,b)=> (vocabState(a).due||0) - (vocabState(b).due||0));
  vocabOrder = dueOrdered.concat(notDue);
  vocabIdx = 0;
}

function renderVocabRoot(){
  if(vocabMode !== 'test') setExamMode(false);
  document.getElementById('vocabFilter').style.display = '';
  document.getElementById('vocabProgress').style.display = (vocabMode==='card') ? '' : 'none';
  document.getElementById('cardDir').style.display = (vocabMode==='card') ? '' : 'none';
  if(vocabMode === 'card') renderVocabCard();
  else if(vocabMode === 'list') renderVocabList();
  else if(vocabMode === 'match') renderVocabMatch();
  else if(vocabMode === 'learn') renderVocabLearn();
  else if(vocabMode === 'test') renderVocabTest();
}

document.getElementById('vocabSubtabs').querySelectorAll('.subtab').forEach(t=>{
  t.onclick = ()=>{
    document.getElementById('vocabSubtabs').querySelectorAll('.subtab').forEach(x=>x.classList.remove('active'));
    t.classList.add('active');
    vocabMode = t.dataset.vmode;
    hideSheet();
    if(vocabMode==='match') buildMatchGame();
    renderVocabRoot();
  };
});

function renderVocabCard(){
  // Full rebuild: only called when the card itself changes (new term / filter
  // change). Flipping and the context-toggle mutate the existing DOM nodes
  // afterwards (see below) so their CSS transitions actually get to animate --
  // replacing the whole subtree on every interaction skips the transition.
  const area = document.getElementById('vocabArea');
  document.getElementById('vocabProgress').textContent = vocabOrder.length ? `${Math.min(vocabIdx+1,vocabOrder.length)} / ${vocabOrder.length}` : '';
  if(VOCAB.length===0){
    area.innerHTML = `<div class="card empty">まだ単語が登録されていません。</div>`;
    return;
  }
  if(vocabOrder.length===0){
    area.innerHTML = `<div class="card empty">${emptyPoolMsg('この条件のカードはありません。すべて覚えました！')}</div>`;
    return;
  }
  if(vocabIdx>=vocabOrder.length) vocabIdx = 0;
  const gi = vocabOrder[vocabIdx];
  const item = VOCAB[gi];
  const st = vocabState(gi);
  const boxLabel = st.box>0 ? `習熟度 ${st.box} / ${BOX_INTERVAL_DAYS.length-1}` : '未学習';
  const jpFirst = store.data.cardDir === 'jp';
  document.querySelectorAll('#cardDir button').forEach(b => b.classList.toggle('on', b.dataset.d === (jpFirst ? 'jp' : 'en')));
  // 日本語→英語では、表に意味（末尾のかっこ書きは答えのヒントになるので省く）、裏に英語
  const frontText = jpFirst ? shortGloss(item.gloss || '') : item.term;
  const backSmall = jpFirst ? (item.gloss || '') : item.term;
  const backBig = jpFirst ? item.term : (item.gloss || '');
  area.innerHTML = `
    <div class="card flip-outer flip-3d" id="flipOuter">
      ${starBtn(gi, 'cardStar')}
      <div class="flip-inner" id="flipInner">
        <div class="flip-face front">
          <div class="term${jpFirst ? ' jpTerm' : ''}">${frontText}</div>
          <div class="flipHint"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 11a8 8 0 1 0-2.3 5.7"/><path d="M20 5v6h-6"/></svg>${jpFirst ? 'タップして英語を確認' : 'タップして意味を確認'}</div>
          <div class="srsbadge">${item.round ? roundLabel(item)+'・' : ''}第${item.chapter}章・${boxLabel}${item.exam ? ' <span class="badge">小テスト</span>' : ''}</div>
        </div>
        <div class="flip-face back">
          <div class="backTerm">${backSmall}</div>
          <div class="gloss-big">${backBig}</div>
          <div class="srsbadge">${item.round ? roundLabel(item)+'・' : ''}第${item.chapter}章・${boxLabel}${item.exam ? ' <span class="badge">小テスト</span>' : ''}</div>
          <div class="context-toggle"><button id="toggleContext">例文を見る</button></div>
          <div class="context-box hidden" id="ctxBox">
            <div class="en">${item.enHtml}</div>
            <div class="jp">${item.jp}</div>
          </div>
        </div>
      </div>
    </div>
    <div class="btnrow">
      <button id="prevVocab">前へ</button>
      <button class="bad" id="markUnknown">まだ</button>
      <button class="good" id="markKnown">覚えた</button>
      <button class="primary" id="nextVocab">次へ</button>
    </div>
  `;
  vocabFlipped = false;
  vocabShowContext = false;
  document.getElementById('flipOuter').onclick = ()=>{
    vocabFlipped = !vocabFlipped;
    document.getElementById('flipInner').classList.toggle('flipped', vocabFlipped);
  };
  document.getElementById('toggleContext').onclick = (e)=>{
    e.stopPropagation();
    vocabShowContext = !vocabShowContext;
    const box = document.getElementById('ctxBox');
    box.classList.toggle('hidden', !vocabShowContext);
    e.currentTarget.textContent = vocabShowContext ? '例文を隠す' : '例文を見る';
  };
  const advance = (correct)=>{
    if(correct!==null) markVocab(gi, correct);
    vocabIdx++;
    renderVocabCard();
  };
  document.getElementById('nextVocab').onclick = (e)=>{ e.stopPropagation(); advance(null); };
  document.getElementById('prevVocab').onclick = (e)=>{ e.stopPropagation(); vocabIdx=Math.max(0,vocabIdx-1); renderVocabCard(); };
  document.getElementById('markKnown').onclick = (e)=>{ e.stopPropagation(); advance(true); };
  document.getElementById('markUnknown').onclick = (e)=>{ e.stopPropagation(); advance(false); };
}

// ---- vocab list view ----
let vocabListSearch = '';
function vlistRowHtml(i, hide, right){
  const item = VOCAB[i];
  const hidT = hide==='en' ? ' hid' : '', hidG = hide==='jp' ? ' hid' : '';
  return `<div class="vlistRow">${starBtn(i)}<div class="vlistBody">
      <div class="vlistTop"><span class="vlistTerm${hidT}">${item.term}${item.exam ? ' <span class="badge">小テスト</span>' : ''}</span>${right === undefined ? `<span class="vlistChap">${item.round ? roundLabel(item)+'・' : ''}第${item.chapter}章</span>` : right}</div>
      <div class="vlistGloss${hidG}">${item.gloss||''}</div>
    </div></div>`;
}

// The search box is built once; typing only redraws the rows below it. Rebuilding
// the box on every keystroke broke Japanese input (the IME's unconverted text was cut off).
function renderVocabList(){
  const area = document.getElementById('vocabArea');
  const hide = store.data.listHide || 'none';
  area.innerHTML = `
    <div class="card">
      <input type="text" id="vlistSearch" placeholder="検索（英語 or 日本語）" style="width:100%; margin-bottom:12px;" value="${escapeHtml(vocabListSearch)}">
      <div class="vlistTools">
        <span class="progress" style="margin:0" id="vlistCount"></span>
        <div class="seg small" id="vlHide">
          <button data-h="none" class="${hide==='none'?'on':''}">両方表示</button>
          <button data-h="en" class="${hide==='en'?'on':''}">英語を隠す</button>
          <button data-h="jp" class="${hide==='jp'?'on':''}">日本語を隠す</button>
        </div>
      </div>
      <div id="vlistRows"></div>
    </div>
  `;
  const input = document.getElementById('vlistSearch');
  const update = ()=>{ vocabListSearch = input.value; renderVocabListRows(); };
  input.addEventListener('input', update);
  input.addEventListener('compositionend', update);   // 変換を確定したときにも（ブラウザによって input が来ないことがある）
  area.querySelectorAll('#vlHide button').forEach(b => b.onclick = ()=>{
    store.data.listHide = b.dataset.h; store.save(true); renderVocabList();
  });
  renderVocabListRows();
}

// 検索語で絞り込み（大文字小文字・全角半角・ひらがなカタカナの違いは無視）
function normSearch(t){
  return (t||'').replace(/<[^>]+>/g, '').normalize('NFKC').toLowerCase().replace(/[\u30a1-\u30f6]/g, c=>String.fromCharCode(c.charCodeAt(0) - 0x60));
}
function renderVocabListRows(){
  const rowsEl = document.getElementById('vlistRows');
  if(!rowsEl) return;
  const hide = store.data.listHide || 'none';
  let idxs = vocabPoolWithDueFilter();
  const q = normSearch(vocabListSearch.trim());
  if(q){
    idxs = idxs.filter(i => normSearch(VOCAB[i].term).includes(q) || normSearch(VOCAB[i].gloss).includes(q));
  }
  document.getElementById('vlistCount').textContent = `${idxs.length} 件`;
  const rows = idxs.map(i => vlistRowHtml(i, hide)).join('');
  rowsEl.innerHTML = rows || `<div class="empty">${starOnly() && !q ? emptyPoolMsg('') : '該当する語がありません'}</div>`;
  rowsEl.querySelectorAll('.hid').forEach(el => el.onclick = ()=> el.classList.toggle('shown'));
}

// ---- vocab match game (Quizlet Match: start screen, every tile visible,
// tap two tiles that form a term/meaning pair and they clear off the board;
// a wrong pair adds a 1-second penalty; best time is kept per filter) ----
const MATCH_PENALTY_MS = 1000;
let matchCards = [];       // {uid, vocabIdx, side, text, cleared, clearing}
let matchSelected = [];    // up to 2 uids currently selected
let matchWrongIds = [];    // uids currently flashing red
let matchMoves = 0;
let matchLocked = false;
let matchStartTs = 0;
let matchPenaltyMs = 0;
let matchState = 'ready';  // ready | playing | done
let matchTimerHandle = null;

function matchBestKey(){ const f = vocabFilterKey(); return `${vocabRound}|${vocabChapter}` + (f==='all' ? '' : `|${f}`); }
function fmtSec(ms){ return (ms/1000).toFixed(1) + '秒'; }
function matchElapsed(){ return Date.now() - matchStartTs + matchPenaltyMs; }

// Match tiles drop trailing bracketed notes from the meaning, so tiles stay short.
function shortGloss(g){
  let t = (g||'').trim(), prev;
  do{ prev = t; t = t.replace(/\s*(（[^（）]*）|\([^()]*\))\s*$/, '').trim(); }while(t !== prev && t);   // trailing notes only
  return t || g;
}

function buildMatchGame(){
  const pool = vocabPool().filter(i => VOCAB[i].gloss);
  const n = Math.min(6, pool.length);
  const chosen = shuffle(pool).slice(0, n);
  const cards = [];
  chosen.forEach((vi, i)=>{
    cards.push({uid:'t'+i, vocabIdx:vi, side:'term', text:VOCAB[vi].term, cleared:false, clearing:false});
    cards.push({uid:'g'+i, vocabIdx:vi, side:'gloss', text:shortGloss(VOCAB[vi].gloss), cleared:false, clearing:false});
  });
  matchCards = shuffle(cards);
  matchSelected = [];
  matchWrongIds = [];
  matchMoves = 0;
  matchLocked = false;
  matchPenaltyMs = 0;
  matchState = 'ready';
  if(matchTimerHandle){ clearInterval(matchTimerHandle); matchTimerHandle = null; }
}

function startMatchGame(){
  matchState = 'playing';
  matchStartTs = Date.now();
  matchPenaltyMs = 0;
  if(matchTimerHandle) clearInterval(matchTimerHandle);
  matchTimerHandle = setInterval(()=>{
    const el = document.getElementById('matchTimer');
    if(el && matchState==='playing') el.textContent = fmtSec(matchElapsed());
  }, 100);
  renderVocabMatch();
}

// Builds the match-game DOM exactly once per game (new game / mode switch /
// filter change / restart). Taps afterwards only toggle classes on the
// existing tile elements via syncMatchTiles() -- rebuilding the whole
// innerHTML on every tap was recreating the outer .card wrapper each time,
// which replays its mount animation (fadeInUp) and reads as a "bounce" on
// every interaction.
function renderVocabMatch(){
  const area = document.getElementById('vocabArea');
  if(VOCAB.length===0){
    area.innerHTML = `<div class="card empty">まだ単語が登録されていません。</div>`;
    return;
  }
  if(matchCards.length===0){
    area.innerHTML = `<div class="card empty">${emptyPoolMsg('この条件の単語がないため、マッチゲームを作成できません。回・章の範囲を広げてみてください。')}</div>`;
    return;
  }
  const best = store.data.matchBest[matchBestKey()];
  if(matchState==='ready'){
    area.innerHTML = `
      <div class="card matchStart">
        <div class="matchStartIcon">⏱</div>
        <div class="term">マッチ</div>
        <div class="progress">すべての「英語」と「意味」を、できるだけ速くペアにして消していきましょう。<br>間違えると <b>+1秒</b> のペナルティ。</div>
        <div class="progress">${best ? `自己ベスト：<b>${fmtSec(best)}</b>` : 'まだ記録はありません'}</div>
        <div class="btnrow" style="justify-content:center"><button class="primary" id="matchStartBtn">ゲームを開始</button></div>
      </div>
      <div id="rankHost"></div>
    `;
    document.getElementById('matchStartBtn').onclick = startMatchGame;
    renderLeaderboard(document.getElementById('rankHost'));
    return;
  }
  area.innerHTML = `
    <div class="card">
      <div class="matchTop">
        <span>ペアになる「英語」と「意味」のタイルを2枚タップ</span>
        <span class="matchClock"><span id="matchTimer">${fmtSec(matchState==='playing' ? matchElapsed() : 0)}</span><span class="matchPenalty" id="matchPenalty"></span></span>
      </div>
      <div class="empty" id="matchDone" style="display:none"></div>
      <div class="matchGrid" id="matchGrid"></div>
    </div>
  `;
  const grid = document.getElementById('matchGrid');
  matchCards.forEach(c=>{
    const tile = document.createElement('div');
    tile.className = 'matchTile';
    tile.dataset.uid = c.uid;
    tile.textContent = c.text;
    tile.onclick = ()=> onMatchTileClick(c.uid);
    grid.appendChild(tile);
  });
  syncMatchTiles();
}

function finishMatchGame(){
  matchState = 'done';
  if(matchTimerHandle){ clearInterval(matchTimerHandle); matchTimerHandle = null; }
  const total = matchElapsed();
  const key = matchBestKey();
  const prev = store.data.matchBest[key];
  const isBest = !prev || total < prev;
  if(isBest){ store.data.matchBest[key] = total; store.save(); }
  const timerEl = document.getElementById('matchTimer');
  if(timerEl) timerEl.textContent = fmtSec(total);
  const doneEl = document.getElementById('matchDone');
  const grid = document.getElementById('matchGrid');
  if(grid) grid.style.display = 'none';
  doneEl.style.display = '';
  doneEl.innerHTML = `
    <div id="matchConf"></div>
    <div class="matchResult">${fmtSec(total)}</div>
    <div class="progress">${isBest ? (prev ? `🎉 自己ベスト更新！（前回のベスト ${fmtSec(prev)}）` : '🎉 初めての記録です！') : `自己ベスト：${fmtSec(prev)}`}</div>
    <div class="progress">うちペナルティ ${matchPenaltyMs/1000}秒・手数 ${matchMoves}</div>
    <div class="btnrow" style="justify-content:center"><button class="primary" id="matchAgain">もう一度</button></div>
    <div class="matchWords"><div class="setupLabel">今回の単語（☆で⭐️マーク）</div>${[...new Set(matchCards.map(c=>c.vocabIdx))].map(i => vlistRowHtml(i, 'none', '')).join('')}</div>
    <div id="rankHost" class="rankAfter"></div>`;
  if(isBest) fireConfetti(document.getElementById('matchConf'));
  document.getElementById('matchAgain').onclick = ()=>{ buildMatchGame(); startMatchGame(); };
  renderLeaderboard(document.getElementById('rankHost'), {finishedMs: total, moves: matchMoves, penaltyMs: matchPenaltyMs});
}

function syncMatchTiles(){
  matchCards.forEach(c=>{
    const tile = document.querySelector(`.matchTile[data-uid="${c.uid}"]`);
    if(!tile) return;
    tile.classList.toggle('selected', matchSelected.includes(c.uid));
    tile.classList.toggle('wrong', matchWrongIds.includes(c.uid));
    tile.classList.toggle('clearing', !!c.clearing);
    tile.classList.toggle('cleared', !!c.cleared);
  });
  if(matchState==='playing' && matchCards.every(c=>c.cleared)) finishMatchGame();
}

function flashMatchPenalty(){
  const el = document.getElementById('matchPenalty');
  if(!el) return;
  el.textContent = '+1秒';
  el.classList.remove('show'); void el.offsetWidth; el.classList.add('show');
}

function onMatchTileClick(uid){
  if(matchLocked || matchState!=='playing') return;
  const card = matchCards.find(c=>c.uid===uid);
  if(!card || card.cleared) return;
  if(matchSelected.includes(uid)){
    matchSelected = matchSelected.filter(id=>id!==uid);
    syncMatchTiles();
    return;
  }
  if(matchSelected.length>=2) return;
  matchSelected.push(uid);
  syncMatchTiles();
  if(matchSelected.length===2){
    matchLocked = true;
    matchMoves++;
    const [a,b] = matchSelected.map(id=>matchCards.find(c=>c.uid===id));
    const isMatch = a.vocabIdx===b.vocabIdx && a.side!==b.side;
    if(isMatch){
      setTimeout(()=>{
        a.clearing = true; b.clearing = true;
        syncMatchTiles();
        setTimeout(()=>{
          a.cleared = true; b.cleared = true;
          matchSelected = [];
          matchLocked = false;
          syncMatchTiles();
        }, 350);
      }, 120);
    } else {
      matchPenaltyMs += MATCH_PENALTY_MS;
      flashMatchPenalty();
      matchWrongIds = [a.uid, b.uid];
      syncMatchTiles();
      setTimeout(()=>{
        matchWrongIds = [];
        matchSelected = [];
        matchLocked = false;
        syncMatchTiles();
      }, 450);
    }
  }
}

// ================= MATCH LEADERBOARD (Firebase: anonymous auth + Firestore) =================
// Scores live at leaderboards/{set}/scores/{uid}: one doc per player per set,
// holding that player's best time.
// Speed: the last board seen for each set is cached on the device, so the board
// (with a just-finished time slotted in) shows instantly; the network requests
// run in parallel in the background and then replace it with the real ranking.
// The SDK and sign-in are warmed up shortly after the app opens for players
// who have joined the ranking.
const FIREBASE_CONFIG = {
  apiKey: "AIzaSyCXb5TpCaG4eD391WHEUJmLm6z3wmLeWVI",
  authDomain: "firestore-database-2c739.firebaseapp.com",
  projectId: "firestore-database-2c739",
  storageBucket: "firestore-database-2c739.firebasestorage.app",
  messagingSenderId: "108894892386",
  appId: "1:108894892386:web:625a773467a5cfcee37c3b",
};
const FB_VER = '10.14.1';
const NICK_KEY = 'narnia-nickname';
const RANK_OPTOUT_KEY = 'narnia-rank-optout';
const RANK_CACHE_KEY = 'narnia-rank-cache';
const RANK_MIN_MS = 2000;   // must match the Firestore rules
let fbPromise = null;

function nickname(){ try{ return localStorage.getItem(NICK_KEY) || ''; }catch(e){ return ''; } }
function rankOptOut(){ try{ return localStorage.getItem(RANK_OPTOUT_KEY) === '1'; }catch(e){ return false; } }
function rankSetKey(){ return vocabRound === 'all' ? 'すべて' : vocabRound; }

// ---- per-set cache: {rows:[{id,name,ms}], total, uid, mine:{name,ms}|null, myRank} ----
function rankCacheAll(){ try{ return JSON.parse(localStorage.getItem(RANK_CACHE_KEY) || '{}'); }catch(e){ return {}; } }
function rankCacheGet(set){ return rankCacheAll()[set] || null; }
function rankCachePut(set, board){
  const all = rankCacheAll();
  all[set] = {rows: board.rows.map(r=>({id:r.id, name:r.name, ms:r.ms})), total: board.total, uid: board.uid,
              mine: board.mine ? {name: board.mine.name, ms: board.mine.ms} : null, myRank: board.myRank};
  try{ localStorage.setItem(RANK_CACHE_KEY, JSON.stringify(all)); }catch(e){}
}

function fb(){
  if(!fbPromise){
    fbPromise = (async ()=>{
      const base = `https://www.gstatic.com/firebasejs/${FB_VER}/`;
      const [appM, authM, fsM] = await Promise.all([
        import(base + 'firebase-app.js'), import(base + 'firebase-auth.js'), import(base + 'firebase-firestore.js'),
      ]);
      const app = appM.initializeApp(FIREBASE_CONFIG);
      const auth = authM.getAuth(app);
      if(!auth.currentUser){
        await new Promise(res => { const off = authM.onAuthStateChanged(auth, ()=>{ off(); res(); }); });
      }
      if(!auth.currentUser) await authM.signInAnonymously(auth);
      return {db: fsM.getFirestore(app), uid: auth.currentUser.uid, fs: fsM};
    })().catch(e => { fbPromise = null; throw e; });
  }
  return fbPromise;
}

// Warm up the SDK + sign-in in the background for players in the ranking.
function warmUpRanking(){
  if(!nickname() || rankOptOut() || !/^https?:/.test(location.protocol)) return;
  const go = ()=> fb().catch(()=>{});
  if('requestIdleCallback' in window) requestIdleCallback(go, {timeout: 3000}); else setTimeout(go, 1500);
}

async function fetchLeaderboard(set){
  const {db, uid, fs} = await fb();
  const col = fs.collection(db, 'leaderboards', set, 'scores');
  // Independent requests in parallel.
  const [top, mineSnap, totalAgg] = await Promise.all([
    fs.getDocs(fs.query(col, fs.orderBy('ms'), fs.limit(10))),
    fs.getDoc(fs.doc(db, 'leaderboards', set, 'scores', uid)),
    fs.getCountFromServer(col).catch(()=>null),
  ]);
  const rows = top.docs.map(d => Object.assign({id: d.id}, d.data()));
  const mine = mineSnap.exists() ? mineSnap.data() : null;
  let myRank = null;
  if(mine){
    const k = rows.findIndex(r => r.id === uid);
    if(k >= 0) myRank = k + 1;   // in the top 10: no extra request needed
    else myRank = (await fs.getCountFromServer(fs.query(col, fs.where('ms', '<', mine.ms)))).data().count + 1;
  }
  const board = {rows, uid, mine, myRank, total: totalAgg ? totalAgg.data().count : null};
  rankCachePut(set, board);
  return board;
}

// Saves the time if it beats this player's stored best. Returns true when saved.
async function submitMatchScore(set, ms, moves, penaltyMs){
  if(rankOptOut() || !nickname() || ms < RANK_MIN_MS) return false;
  const {db, uid, fs} = await fb();
  const ref = fs.doc(db, 'leaderboards', set, 'scores', uid);
  const cached = rankCacheGet(set);
  // Skip the read when the cached best for this device already tells us the answer.
  let best = cached && cached.uid === uid ? (cached.mine ? cached.mine.ms : Infinity) : null;
  if(best === null){ const cur = await fs.getDoc(ref); best = cur.exists() ? cur.data().ms : Infinity; }
  if(best <= ms) return false;
  try{
    await fs.setDoc(ref, {name: nickname(), ms: Math.round(ms), set, moves, penalty: Math.round(penaltyMs), v: APP_VERSION, updatedAt: fs.serverTimestamp()});
    return true;
  }catch(e){
    // Rejected by the rules (e.g. a faster record already exists that the cache didn't know about).
    if(e && e.code === 'permission-denied') return false;
    throw e;
  }
}

// Rename: rewrite the name on every set this player has a score in.
async function renameEverywhere(name){
  const {db, uid, fs} = await fb();
  const sets = VOCAB_ROUNDS.concat(['すべて']);
  await Promise.all(sets.map(async set => {
    const ref = fs.doc(db, 'leaderboards', set, 'scores', uid);
    const cur = await fs.getDoc(ref);
    if(cur.exists()) await fs.setDoc(ref, Object.assign({}, cur.data(), {name, updatedAt: fs.serverTimestamp()}));
  }));
  try{ localStorage.removeItem(RANK_CACHE_KEY); }catch(e){}
}

// Board as it will look once a new time `ms` is saved (from the cache, no network).
function provisionalBoard(set, ms){
  const c = rankCacheGet(set);
  if(!c) return null;
  const uid = c.uid;
  const prev = c.mine ? c.mine.ms : Infinity;
  if(ms >= prev) return Object.assign({}, c, {provisional: true});
  const name = nickname();
  const others = c.rows.filter(r => r.id !== uid);
  const rows = others.concat([{id: uid, name, ms}]).sort((a,b)=>a.ms-b.ms).slice(0, 10);
  const k = rows.findIndex(r => r.id === uid);
  // Outside the cached top 10 we only know a lower bound, so leave the rank to the server.
  const myRank = k >= 0 ? k + 1 : null;
  const total = c.total !== null && c.total !== undefined ? c.total + (c.mine ? 0 : 1) : null;
  return {rows, uid, mine: {name, ms}, myRank, total, provisional: true};
}

function rankMedal(n){ return n===1 ? '🥇' : n===2 ? '🥈' : n===3 ? '🥉' : `<span class="rkNum">${n}</span>`; }

function boardListHtml(r, justSaved){
  if(!r.rows.length) return `<div class="rkMsg">まだ記録がありません。一番乗りを目指そう！</div>`;
  const meInTop = r.rows.some(x => x.id === r.uid);
  return `<ol class="rkList">${r.rows.map((x,i)=>`
      <li class="${x.id===r.uid?'me':''} ${x.id===r.uid && justSaved?'fresh':''}">
        <span class="rkPos">${rankMedal(i+1)}</span><span class="rkName">${escapeHtml(x.name||'???')}${x.id===r.uid?' <small>(あなた)</small>':''}</span><span class="rkTime">${fmtSec(x.ms)}</span>
      </li>`).join('')}
    ${r.mine && !meInTop ? `<li class="me sep"><span class="rkPos"><span class="rkNum">${r.myRank || '…'}</span></span><span class="rkName">${escapeHtml(r.mine.name)} <small>(あなた)</small></span><span class="rkTime">${fmtSec(r.mine.ms)}</span></li>` : ''}
    </ol>
    <div class="rkMsg small">${r.total ? `参加者 ${r.total}人` : ''}${r.myRank ? `${r.total ? '・' : ''}あなたは <b>${r.myRank}位</b>` : ''}${r.provisional ? ' <span class="rkSync">更新中…</span>' : ''}</div>`;
}

// Renders the leaderboard card into `host`.
// opts.finishedMs: a just-finished time — show it slotted into the cached board
// right away, save it, then refresh with the server's ranking.
async function renderLeaderboard(host, opts){
  if(!host) return;
  opts = opts || {};
  if(vocabFilterKey() !== 'all'){
    host.innerHTML = `<div class="card rkCard"><div class="progress" style="margin:0">⭐️や「復習が必要な語のみ」などで絞り込んだときのタイムはランキングには載りません（自己ベストは別に記録されます）。</div></div>`;
    return;
  }
  const set = rankSetKey();
  const nick = nickname();
  const head = `<div class="rkHead"><span class="rkTitle">🏆 ランキング</span><span class="rkSet">${escapeHtml(set)}</span></div>`;
  if(!nick && !rankOptOut()){
    host.innerHTML = `<div class="card rkCard">${head}
      <div class="rkJoin">
        <div class="progress" style="margin:0 0 8px">ニックネームを決めると、マッチのタイムがみんなのランキングに載ります。<br><b>本名は使わないでください。</b></div>
        <div class="rkJoinRow"><input type="text" id="rkNickIn" maxlength="12" placeholder="ニックネーム（12文字まで）"><button class="primary" id="rkJoinBtn">参加する</button></div>
        <button class="ghost small" id="rkSkip">参加しない</button>
      </div>
      <div id="rkList"></div></div>`;
    const join = ()=>{
      const v = document.getElementById('rkNickIn').value.trim().slice(0, 12);
      if(!v) return;
      try{ localStorage.setItem(NICK_KEY, v); localStorage.removeItem(RANK_OPTOUT_KEY); }catch(e){}
      renderLeaderboard(host, opts);
    };
    document.getElementById('rkJoinBtn').onclick = join;
    document.getElementById('rkNickIn').onkeydown = e => { if(e.key==='Enter' && !e.isComposing) join(); };
    document.getElementById('rkSkip').onclick = ()=>{ try{ localStorage.setItem(RANK_OPTOUT_KEY, '1'); }catch(e){} renderLeaderboard(host, opts); };
  } else {
    host.innerHTML = `<div class="card rkCard">${head}<div id="rkList"></div>
      <div class="rkFoot">${rankOptOut()
        ? `ランキングに参加していません <button class="ghost small" id="rkRejoin">参加する</button>`
        : `ニックネーム：<b>${escapeHtml(nick)}</b> <button class="ghost small" id="rkRename">変更</button>`}</div></div>`;
    const rj = document.getElementById('rkRejoin');
    if(rj) rj.onclick = ()=>{ try{ localStorage.removeItem(RANK_OPTOUT_KEY); }catch(e){} renderLeaderboard(host, {}); };
    const rn = document.getElementById('rkRename');
    if(rn) rn.onclick = ()=>{
      const v = (prompt('新しいニックネーム（12文字まで・本名は避けてください）', nick) || '').trim().slice(0, 12);
      if(!v || v === nick) return;
      try{ localStorage.setItem(NICK_KEY, v); }catch(e){}
      renameEverywhere(v).catch(()=>{}).finally(()=> renderLeaderboard(host, {}));
    };
  }
  const list = host.querySelector('#rkList');
  const joined = nick && !rankOptOut();
  const finished = opts.finishedMs !== undefined && joined;

  // 1) Instant: cached board (with the new time slotted in when just finished).
  const instant = finished ? provisionalBoard(set, opts.finishedMs) : rankCacheGet(set);
  if(instant) list.innerHTML = boardListHtml(Object.assign({provisional: true}, instant), finished);
  else list.innerHTML = `<div class="rkMsg">読み込み中…</div>`;

  // 2) Network: save (if finished) and fetch the real board.
  try{
    let saved = false;
    if(finished) saved = await submitMatchScore(set, opts.finishedMs, opts.moves, opts.penaltyMs);
    const r = await fetchLeaderboard(set);
    if(!host.isConnected) return;
    list.innerHTML = boardListHtml(r, saved);
  }catch(e){
    if(!host.isConnected) return;
    if(instant) list.querySelector('.rkSync') && (list.querySelector('.rkSync').textContent = '（オフラインのため前回の表示）');
    else list.innerHTML = `<div class="rkMsg">ランキングを読み込めませんでした（オフラインかもしれません）</div>`;
  }
}

// ---- vocab learn mode (Quizlet Learn: rounds of up to 7 terms; a new term is
// asked as multiple choice, a familiar one as a written answer; a term is
// mastered after one correct written answer; misses come back later in the
// same round). Per-term level is kept in store.data.learn:
//   0 / missing = 未学習, 1 = 学習中（4択は正解済み）, 2 = 習得 ----
const LEARN_ROUND_SIZE = 7;
let learnQueue = [];        // vocab indices still to ask in this round
let learnRoundItems = [];   // vocab indices in this round (for the summary)
let learnRoundNo = 0;
let learnRoundMissed = {};  // idx -> true if missed at least once this round
let learnCurrent = null;    // {idx, type:'mc'|'written', options?}
let learnAnswered = false;

function learnLevel(i){ return store.data.learn[i] || 0; }
function learnPool(){ return vocabPool().filter(i => VOCAB[i].gloss); }

function buildLearnRound(){
  const pool = learnPool();
  const remaining = pool.filter(i => learnLevel(i) < 2);
  // Terms already in progress come first, then new ones, like Quizlet.
  const inProgress = shuffle(remaining.filter(i => learnLevel(i) === 1));
  const fresh = remaining.filter(i => learnLevel(i) === 0);
  learnRoundItems = inProgress.concat(fresh).slice(0, LEARN_ROUND_SIZE);
  learnQueue = shuffle(learnRoundItems.slice());
  learnRoundMissed = {};
  learnRoundNo++;
  learnCurrent = null;
}

function resetLearnForPool(){
  learnPool().forEach(i => { delete store.data.learn[i]; });
  store.save();
  learnRoundNo = 0;
  buildLearnRound();
  renderVocabLearn();
}

function normalizeAnswer(s){
  return (s||'').toLowerCase()
    .replace(/[’‘`]/g, "'")
    .replace(/[〜~…]/g, ' ')
    .replace(/[.,!?;:"“”()（）]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

function learnCounts(){
  const pool = learnPool();
  const c = {total: pool.length, fresh:0, learning:0, mastered:0};
  pool.forEach(i => { const l = learnLevel(i); if(l>=2) c.mastered++; else if(l===1) c.learning++; else c.fresh++; });
  return c;
}

function learnHeaderHtml(){
  const c = learnCounts();
  const pct = n => c.total ? (n/c.total*100) : 0;
  return `
    <div class="learnHead">
      <div class="learnBar">
        <span class="lbMastered" style="width:${pct(c.mastered)}%"></span><span class="lbLearning" style="width:${pct(c.learning)}%"></span>
      </div>
      <div class="learnLegend">
        <span><i class="dot dFresh"></i>未学習 ${c.fresh}</span>
        <span><i class="dot dLearning"></i>学習中 ${c.learning}</span>
        <span><i class="dot dMastered"></i>習得 ${c.mastered}</span>
        <label class="learnOpt"><input type="checkbox" id="learnWrittenOpt" ${store.data.learnWritten ? 'checked' : ''}> 記述問題を出す</label>
      </div>
    </div>`;
}

function bindLearnHeader(){
  const opt = document.getElementById('learnWrittenOpt');
  if(opt) opt.onchange = (e)=>{ store.data.learnWritten = e.target.checked; store.save(true); if(!learnAnswered){ learnCurrent = null; renderVocabLearn(); } };
}

function renderVocabLearn(){
  const area = document.getElementById('vocabArea');
  if(VOCAB.length===0){
    area.innerHTML = `<div class="card empty">まだ単語が登録されていません。</div>`;
    return;
  }
  const pool = learnPool();
  if(pool.length===0){
    area.innerHTML = `<div class="card empty">${emptyPoolMsg('この条件の単語がありません。回・章の範囲を広げてみてください。')}</div>`;
    return;
  }
  const c = learnCounts();
  if(c.mastered === c.total){
    area.innerHTML = learnHeaderHtml() + `
      <div class="card empty" id="learnAllDone">
        <div class="term">🎉 すべての語を習得しました！</div>
        <div class="progress">この範囲の ${c.total} 語をすべて覚えました。</div>
        <div class="btnrow" style="justify-content:center"><button class="primary" id="learnRestart">最初からやり直す</button></div>
      </div>`;
    fireConfetti(document.getElementById('learnAllDone'));
    document.getElementById('learnRestart').onclick = resetLearnForPool;
    bindLearnHeader();
    return;
  }
  if(learnRoundItems.length===0) buildLearnRound();
  if(learnQueue.length===0){ renderLearnRoundSummary(); return; }
  if(!learnCurrent){
    const idx = learnQueue[0];
    const written = learnLevel(idx) >= 1 && store.data.learnWritten;
    learnCurrent = {idx, type: written ? 'written' : 'mc'};
    if(!written){
      const others = shuffle([...new Set(VOCAB.filter((v,j)=>j!==idx && v.gloss && v.gloss!==VOCAB[idx].gloss).map(v=>v.gloss))]).slice(0,3);
      learnCurrent.options = shuffle([VOCAB[idx].gloss, ...others]);
    }
  }
  learnAnswered = false;
  const item = VOCAB[learnCurrent.idx];
  const done = learnRoundItems.length - learnQueue.length;
  const top = `${learnHeaderHtml()}
    <div class="progress">ラウンド ${learnRoundNo}：${done} / ${learnRoundItems.length}</div>`;
  if(learnCurrent.type==='mc'){
    area.innerHTML = top + `
      <div class="card learnCard">
        ${starBtn(learnCurrent.idx, 'learnStar')}
        <div class="learnLabel">英語</div>
        <div class="learnPrompt">${item.term}</div>
        <div class="learnLabel">正しい意味を選んでください</div>
        <div id="learnChoices">${learnCurrent.options.map((o,k)=>`<button class="choice" data-k="${k}"><span class="keyhint">${k+1}</span>${escapeHtml(o)}</button>`).join('')}</div>
        <div id="learnFeedback"></div>
        <div class="btnrow" id="learnSkipRow"><button id="learnDontKnow">わからない</button></div>
      </div>`;
    document.querySelectorAll('#learnChoices .choice').forEach(b=>{
      b.onclick = ()=> answerLearnMc(learnCurrent.options[Number(b.dataset.k)]);
    });
  } else {
    area.innerHTML = top + `
      <div class="card learnCard">
        ${starBtn(learnCurrent.idx, 'learnStar')}
        <div class="learnLabel">意味</div>
        <div class="learnPrompt">${item.gloss}</div>
        <div class="learnLabel">英語で答えてください</div>
        <input type="text" class="learnInput" id="learnInput" placeholder="英語を入力" autocomplete="off" autocapitalize="off" spellcheck="false">
        <div id="learnFeedback"></div>
        <div class="btnrow" id="learnSkipRow"><button class="primary" id="learnSubmit">答える</button><button id="learnDontKnow">わからない</button></div>
      </div>`;
    const input = document.getElementById('learnInput');
    input.focus();
    input.onkeydown = (e)=>{ if(e.key==='Enter' && !e.isComposing){ e.preventDefault(); if(!learnAnswered) answerLearnWritten(input.value); } };
    document.getElementById('learnSubmit').onclick = ()=> answerLearnWritten(input.value);
  }
  document.getElementById('learnDontKnow').onclick = ()=>{
    if(learnCurrent.type==='mc') answerLearnMc(null); else answerLearnWritten(null);
  };
  bindLearnHeader();
}

const PRAISE = ['正解！', 'その調子！', 'すばらしい！', 'よくできました！', '完璧です！'];

function learnCorrect(){
  const idx = learnCurrent.idx;
  const lvl = learnLevel(idx);
  // With written questions off, a second correct multiple choice masters the term.
  store.data.learn[idx] = Math.min(2, lvl + 1);
  store.save();
  learnQueue.shift();
}

function learnWrong(){
  const idx = learnCurrent.idx;
  store.data.learn[idx] = 0;
  store.save();
  learnRoundMissed[idx] = true;
  learnQueue.shift();
  learnQueue.push(idx);   // ask again later in this round
}

function learnNext(){ hideSheet(); learnCurrent = null; if(vocabMode==='learn') renderVocabLearn(); }

function resetLearnSession(){
  learnQueue = []; learnRoundItems = []; learnRoundNo = 0; learnRoundMissed = {}; learnCurrent = null;
}

function praise(){ return PRAISE[Math.floor(Math.random()*PRAISE.length)]; }

function learnContinueButton(){
  return {id:'learnContinue', label:'続ける <span class="keyhint inv">Enter</span>', primary:true, onclick: learnNext};
}

function answerLearnMc(opt){
  if(learnAnswered) return;
  learnAnswered = true;
  const item = VOCAB[learnCurrent.idx];
  const ok = opt === item.gloss;
  document.querySelectorAll('#learnChoices .choice').forEach(b=>{
    b.disabled = true;
    const o = learnCurrent.options[Number(b.dataset.k)];
    if(o === item.gloss) b.classList.add('correct');
    else if(o === opt) b.classList.add('wrong');
  });
  document.getElementById('learnSkipRow').innerHTML = '';
  if(ok){
    learnCorrect();
    showSheet('good', praise(), '', [], 900);
    setTimeout(learnNext, 900);
  } else {
    learnWrong();
    showSheet('bad', opt===null ? 'あとでもう一度出題します' : 'おしい！',
      `正解：<b>${escapeHtml(item.gloss)}</b>`, [learnContinueButton()]);
  }
}

function answerLearnWritten(value){
  if(learnAnswered) return;
  const item = VOCAB[learnCurrent.idx];
  if(value !== null && !value.trim()) return;
  learnAnswered = true;
  const input = document.getElementById('learnInput');
  input.disabled = true;
  document.getElementById('learnSkipRow').innerHTML = '';
  const ok = value !== null && normalizeAnswer(value) === normalizeAnswer(item.term);
  if(ok){
    input.classList.add('good');
    learnCorrect();
    showSheet('good', praise(), `<b>${escapeHtml(item.term)}</b>`, [], 1100);
    setTimeout(learnNext, 1100);
    return;
  }
  input.classList.add('bad');
  if(value !== null){
    document.getElementById('learnFeedback').innerHTML =
      `<div class="learnAns bad"><span>あなたの答え</span>${escapeHtml(value)}</div>`;
  }
  learnWrong();
  const buttons = [learnContinueButton()];
  if(value !== null){
    buttons.push({label:'正解にする（入力ミスだった）', onclick: ()=>{
      // Undo the miss: take the re-queued copy out and count it as correct.
      const idx = learnCurrent.idx;
      learnQueue.pop();
      learnQueue.unshift(idx);
      delete learnRoundMissed[idx];
      store.data.learn[idx] = 1;
      learnCorrect();
      learnNext();
    }});
  }
  showSheet('bad', value===null ? 'あとでもう一度出題します' : 'おしい！',
    `正解：<b>${escapeHtml(item.term)}</b>`, buttons);
}

function renderLearnRoundSummary(){
  const area = document.getElementById('vocabArea');
  const rows = learnRoundItems.map(i=>{
    const l = learnLevel(i);
    const st = l>=2 ? '<span class="lvl mastered">習得</span>' : (l===1 ? '<span class="lvl learning">学習中</span>' : '<span class="lvl fresh">未学習</span>');
    return vlistRowHtml(i, 'none', (learnRoundMissed[i] ? '<span class="missMark">✕ 間違えた</span>' : '') + st);
  }).join('');
  area.innerHTML = learnHeaderHtml() + `
    <div class="card" id="learnRoundDone">
      <div class="term">ラウンド ${learnRoundNo} 完了！</div>
      <div class="progress">このラウンドで学習した語</div>
      ${rows}
      <div class="btnrow"><button class="primary" id="learnNextRound">次のラウンドへ</button></div>
    </div>`;
  fireConfetti(document.getElementById('learnRoundDone'));
  document.getElementById('learnNextRound').onclick = ()=>{ buildLearnRound(); renderVocabLearn(); };
  bindLearnHeader();
}

document.addEventListener('keydown', (e)=>{
  if(vocabMode!=='learn' || !document.getElementById('panel-vocab').classList.contains('active')) return;
  if(e.target && e.target.tagName==='INPUT' && e.target.type==='text') return;
  if(e.key==='Enter'){
    const btn = document.getElementById('learnContinue') || document.getElementById('learnNextRound');
    if(btn){ e.preventDefault(); btn.click(); }
    return;
  }
  if(learnCurrent && learnCurrent.type==='mc' && !learnAnswered && /^[1-4]$/.test(e.key)){
    const opt = learnCurrent.options[Number(e.key)-1];
    if(opt!==undefined) answerLearnMc(opt);
  }
});

// ---- vocab test mode (Quizlet Test: choose question count, question types
// and direction; answer every question on one page, then submit for a score
// and a per-question review). Results are appended to store.data.testHistory.
const TEST_TYPES = [
  {key:'tf', label:'○×'},
  {key:'mc', label:'4択'},
  {key:'written', label:'記述'},
  {key:'matching', label:'マッチング'},
];
let testState = 'setup';     // setup | taking | result
let testQuestions = [];      // see buildTest()
let testStartTs = 0;
let testRetakePool = null;   // vocab indices for "間違えた語で再テスト"
let testLastResult = null;

function testSettings(){ return store.data.testSettings; }

function testPool(){ return (testRetakePool || vocabPool()).filter(i => VOCAB[i].gloss); }

function testSide(idx, dir){
  // dir 'en' = show English, answer with meaning; 'jp' = show meaning, answer with English
  return dir === 'en' ? {prompt: VOCAB[idx].term, answer: VOCAB[idx].gloss, key:'gloss'}
                      : {prompt: VOCAB[idx].gloss, answer: VOCAB[idx].term, key:'term'};
}

function pickDir(){
  const d = testSettings().dir;
  return d === 'mix' ? (Math.random() < 0.5 ? 'en' : 'jp') : d;
}

function distractors(idx, key, n){
  const right = VOCAB[idx][key];
  return shuffle([...new Set(VOCAB.filter((v,j)=>j!==idx && v.gloss && v[key]!==right).map(v=>v[key]))]).slice(0, n);
}

function buildTest(){
  const st = testSettings();
  const pool = shuffle(testPool());
  const n = Math.min(st.count === 'all' ? pool.length : Number(st.count), pool.length);
  const chosen = pool.slice(0, n);
  let types = TEST_TYPES.map(t=>t.key).filter(k => st.types[k]);
  if(types.length === 0) types = ['mc'];
  // Split the chosen terms across the enabled types as evenly as possible.
  const buckets = {}; types.forEach(t => buckets[t] = []);
  chosen.forEach((idx, k) => buckets[types[k % types.length]].push(idx));
  // Matching needs at least 2 terms; a lone term becomes multiple choice.
  if(buckets.matching && buckets.matching.length === 1){
    (buckets.mc = buckets.mc || []).push(buckets.matching.pop());
  }
  const qs = [];
  (buckets.tf || []).forEach(idx=>{
    const dir = pickDir(); const s = testSide(idx, dir);
    const truth = Math.random() < 0.5;
    const shown = truth ? s.answer : (distractors(idx, s.key, 1)[0] || s.answer);
    qs.push({type:'tf', idx, dir, prompt:s.prompt, shown, correct: shown === s.answer, answer:null});
  });
  (buckets.mc || []).forEach(idx=>{
    const dir = pickDir(); const s = testSide(idx, dir);
    qs.push({type:'mc', idx, dir, prompt:s.prompt, right:s.answer,
             options: shuffle([s.answer, ...distractors(idx, s.key, 3)]), answer:null});
  });
  (buckets.written || []).forEach(idx=>{
    qs.push({type:'written', idx, prompt:VOCAB[idx].gloss, right:VOCAB[idx].term, answer:''});
  });
  const m = buckets.matching || [];
  for(let k=0; k<m.length; k+=5){
    const group = m.slice(k, k+5);
    if(group.length === 1){ // leftover single term
      const idx = group[0], s = testSide(idx, 'en');
      qs.push({type:'mc', idx, dir:'en', prompt:s.prompt, right:s.answer, options: shuffle([s.answer, ...distractors(idx, 'gloss', 3)]), answer:null});
      continue;
    }
    qs.push({type:'matching', items: group, options: shuffle(group.map(i=>VOCAB[i].gloss)), answer: group.map(()=>'')});
  }
  testQuestions = qs;
  testStartTs = Date.now();
  testState = 'taking';
}

function testQuestionCount(){
  return testQuestions.reduce((n,q)=> n + (q.type==='matching' ? q.items.length : 1), 0);
}

function testAnsweredCount(){
  return testQuestions.reduce((n,q)=>{
    if(q.type==='matching') return n + q.answer.filter(a=>a!=='').length;
    if(q.type==='written') return n + (q.answer.trim() ? 1 : 0);
    return n + (q.answer!==null ? 1 : 0);
  }, 0);
}

// ---- test UI: setup → one question per screen (focus mode) → result ----
const TEST_TYPE_INFO = {
  tf:       {icon:'⭕', name:'○×', desc:'意味が合っているか判断'},
  mc:       {icon:'🔤', name:'4択', desc:'4つの中から選ぶ'},
  written:  {icon:'⌨️', name:'記述', desc:'意味を見て英語を入力'},
  matching: {icon:'🧩', name:'マッチング', desc:'英語と意味を組み合わせる'},
};
let testPos = 0;            // index into testQuestions
let testMatchPick = null;   // matching: row index waiting for a meaning
let testReviewFilter = 'all';

function setExamMode(on){ document.body.classList.toggle('examMode', !!on); }

function renderVocabTest(){
  const area = document.getElementById('vocabArea');
  if(VOCAB.length===0){
    setExamMode(false);
    area.innerHTML = `<div class="card empty">まだ単語が登録されていません。</div>`;
    return;
  }
  setExamMode(testState==='taking');
  if(testState==='taking') return renderTestTaking();
  if(testState==='result') return renderTestResult();
  renderTestSetup();
}

function testHistoryHere(){
  return store.data.testHistory.filter(h => h.round===vocabRound && h.chapter===vocabChapter && (h.filter||'all')===vocabFilterKey());
}

function historyBars(hist){
  const last = hist.filter(h=>!h.retake).slice(-8);
  if(!last.length) return '';
  return `<div class="histBars">${last.map(h=>`
    <div class="hb"><span class="hbVal">${h.pct}</span><span class="hbBar"><i style="height:${Math.max(6,h.pct)}%" class="${h.pct>=80?'g':(h.pct>=50?'w':'b')}"></i></span><span class="hbDate">${new Date(h.ts).getMonth()+1}/${new Date(h.ts).getDate()}</span></div>`).join('')}</div>`;
}

function renderTestSetup(){
  const area = document.getElementById('vocabArea');
  const st = testSettings();
  const pool = testPool();
  if(pool.length===0){
    area.innerHTML = `<div class="card empty">${emptyPoolMsg('このセットには単語がありません。')}</div>`;
    return;
  }
  const counts = [5,10,15,20].filter(c => c < pool.length);
  const hist = testHistoryHere();
  const full = hist.filter(h=>!h.retake);
  const best = full.length && !testRetakePool ? Math.max(...full.map(h=>h.pct)) : null;
  const n = st.count==='all' || !counts.includes(Number(st.count)) ? pool.length : Number(st.count);
  area.innerHTML = `
    <div class="card testHero">
      <div class="testHeroLion">${LION_SVG}</div>
      <div class="testHeroText">
        <div class="testHeroTitle">${testRetakePool ? '間違えた語で再テスト' : '単語テスト'}</div>
        <div class="testHeroSub">${testRetakePool ? `前回まちがえた ${pool.length} 語` : `${vocabSet==='all' ? 'すべての単語' : (vocabSet==='star' ? '⭐️をつけた単語' : vocabRound)}${vocabFilterKey()==='star' && vocabSet!=='star' ? '・⭐️だけ' : ''}・${pool.length}語`}</div>
        ${best!==null ? `<span class="bestChip">🏆 ベスト ${best}%</span>` : ''}
      </div>
    </div>

    <div class="setupSec">
      <div class="setupLabel">問題数 <b>${n}問</b></div>
      <div class="chipRow" id="tCount">
        ${counts.map(c=>`<button data-v="${c}" class="${n===c?'on':''}">${c}</button>`).join('')}
        <button data-v="all" class="${n===pool.length?'on':''}">全部 ${pool.length}</button>
      </div>
    </div>

    <div class="setupSec">
      <div class="setupLabel">出題形式</div>
      <div class="typeGrid" id="tTypes">
        ${TEST_TYPES.map(t=>{ const i = TEST_TYPE_INFO[t.key]; return `
          <button class="typeTile ${st.types[t.key]?'on':''}" data-k="${t.key}">
            <span class="ttIcon">${i.icon}</span><span class="ttName">${i.name}</span><span class="ttDesc">${i.desc}</span><span class="ttCheck">✓</span>
          </button>`; }).join('')}
      </div>
    </div>

    <div class="setupSec">
      <div class="setupLabel">問題の向き</div>
      <div class="seg" id="tDir">
        <button data-v="en" class="${st.dir==='en'?'on':''}">英語 → 意味</button>
        <button data-v="jp" class="${st.dir==='jp'?'on':''}">意味 → 英語</button>
        <button data-v="mix" class="${st.dir==='mix'?'on':''}">ミックス</button>
      </div>
    </div>

    <button class="primary big block startBtn" id="tStart">テストをはじめる</button>
    ${testRetakePool ? '<button class="ghost block" id="tAll">セット全体のテストに戻す</button>' : ''}

    ${full.length ? `<div class="setupSec"><div class="setupLabel">これまでの成績</div><div class="card histCard">${historyBars(hist)}</div></div>` : ''}
  `;
  const save = ()=>{ store.save(true); renderTestSetup(); };
  area.querySelectorAll('#tCount button').forEach(b=> b.onclick = ()=>{ st.count = b.dataset.v==='all' ? 'all' : Number(b.dataset.v); save(); });
  area.querySelectorAll('#tDir button').forEach(b=> b.onclick = ()=>{ st.dir = b.dataset.v; save(); });
  area.querySelectorAll('#tTypes .typeTile').forEach(b=> b.onclick = ()=>{
    st.types[b.dataset.k] = !st.types[b.dataset.k];
    if(!Object.values(st.types).some(Boolean)) st.types[b.dataset.k] = true; // keep at least one
    save();
  });
  document.getElementById('tStart').onclick = startTest;
  const all = document.getElementById('tAll');
  if(all) all.onclick = ()=>{ testRetakePool = null; renderTestSetup(); };
}

function startTest(){
  buildTest();
  testPos = 0; testMatchPick = null;
  renderVocabTest();
  window.scrollTo({top:0});
}

function isAnswered(q){
  if(q.type==='matching') return q.answer.every(a=>a!=='');
  if(q.type==='written') return !!q.answer.trim();
  return q.answer !== null;
}

function questionNumberLabel(qi){
  // matching groups count as several questions
  let no = 1;
  for(let k=0;k<qi;k++) no += testQuestions[k].type==='matching' ? testQuestions[k].items.length : 1;
  const q = testQuestions[qi];
  return q.type==='matching' ? `${no}–${no+q.items.length-1}` : String(no);
}

function renderTestTaking(){
  const area = document.getElementById('vocabArea');
  const q = testQuestions[testPos];
  const total = testQuestionCount(), answered = testAnsweredCount();
  const last = testPos === testQuestions.length-1;
  const info = TEST_TYPE_INFO[q.type];
  let body = '';
  if(q.type==='tf'){
    body = `
      <div class="qLabel">${q.dir==='en' ? 'この英語の意味は合っている？' : 'この意味の英語は合っている？'}</div>
      <div class="qPrompt">${escapeHtml(q.prompt)}</div>
      <div class="qShown">${escapeHtml(q.shown)}</div>
      <div class="tfBig">
        <button class="tfO ${q.answer===true?'on':''}" data-v="1"><span>○</span>正しい</button>
        <button class="tfX ${q.answer===false?'on':''}" data-v="0"><span>×</span>まちがい</button>
      </div>`;
  } else if(q.type==='mc'){
    body = `
      <div class="qLabel">${q.dir==='en' ? '正しい意味を選んでください' : '正しい英語を選んでください'}</div>
      <div class="qPrompt">${escapeHtml(q.prompt)}</div>
      <div class="optList">${q.options.map((o,k)=>`<button class="opt ${q.answer===o?'on':''}" data-k="${k}"><span class="optKey">${'ABCD'[k]}</span><span>${escapeHtml(o)}</span></button>`).join('')}</div>`;
  } else if(q.type==='written'){
    body = `
      <div class="qLabel">この意味の英語を入力してください</div>
      <div class="qPrompt">${escapeHtml(q.prompt)}</div>
      <input type="text" class="learnInput qInput" id="tInput" value="${escapeHtml(q.answer)}" placeholder="英語で入力" autocomplete="off" autocapitalize="off" spellcheck="false">
      <div class="qHint">Enter で次の問題へ</div>`;
  } else {
    const used = q.answer.filter(Boolean);
    body = `
      <div class="qLabel">英語をタップ → 合う意味をタップ</div>
      <div class="mtRows">${q.items.map((idx,k)=>`
        <button class="mtRow ${testMatchPick===k?'pick':''} ${q.answer[k]?'filled':''}" data-k="${k}">
          <span class="mtTerm">${escapeHtml(VOCAB[idx].term)}</span>
          <span class="mtSlot">${q.answer[k] ? escapeHtml(q.answer[k]) : 'タップして選ぶ'}</span>
        </button>`).join('')}</div>
      <div class="mtChips">${q.options.map((o,k)=>`<button class="mtChip ${used.includes(o)?'used':''}" data-k="${k}">${escapeHtml(o)}</button>`).join('')}</div>`;
  }
  area.innerHTML = `
    <div class="examTop">
      <button class="examClose" id="tQuit" aria-label="テストを中断">✕</button>
      <div class="examProg"><span style="width:${answered/total*100}%"></span></div>
      <span class="examCount">${answered}/${total}</span>
    </div>
    <div class="examDots">${testQuestions.map((x,k)=>`<button class="dot ${isAnswered(x)?'done':''} ${k===testPos?'cur':''}" data-k="${k}">${questionNumberLabel(k)}</button>`).join('')}</div>
    <div class="examCard card" id="examCard">
      ${q.type==='matching' ? '' : starBtn(q.idx, 'examStar')}
      <span class="qType">${info.icon} ${info.name}</span>
      ${body}
    </div>
    <div class="examNav">
      <button id="tPrev" ${testPos===0?'disabled':''}>‹ 前へ</button>
      ${last ? `<button class="primary" id="tFinish">提出する</button>` : `<button class="primary" id="tNext">次へ ›</button>`}
    </div>`;

  const card = document.getElementById('examCard');
  const advance = ()=>{ setTimeout(()=>{ if(testState==='taking' && testPos < testQuestions.length-1){ testPos++; renderTestTaking(); } else renderTestTaking(); }, 260); };
  if(q.type==='tf'){
    card.querySelectorAll('.tfBig button').forEach(b=> b.onclick = ()=>{ q.answer = b.dataset.v==='1'; card.querySelectorAll('.tfBig button').forEach(x=>x.classList.toggle('on', x===b)); advance(); });
  } else if(q.type==='mc'){
    card.querySelectorAll('.opt').forEach(b=> b.onclick = ()=>{ q.answer = q.options[Number(b.dataset.k)]; card.querySelectorAll('.opt').forEach(x=>x.classList.toggle('on', x===b)); advance(); });
  } else if(q.type==='written'){
    const input = document.getElementById('tInput');
    input.oninput = ()=>{ q.answer = input.value; };
    input.onkeydown = (e)=>{ if(e.key==='Enter' && !e.isComposing){ e.preventDefault(); if(last) finishTest(); else { testPos++; renderTestTaking(); } } };
    setTimeout(()=>input.focus(), 50);
  } else {
    card.querySelectorAll('.mtRow').forEach(b=> b.onclick = ()=>{
      const k = Number(b.dataset.k);
      if(q.answer[k] && testMatchPick!==k){ q.answer[k] = ''; }   // tap a filled row to clear it
      testMatchPick = k; renderTestTaking();
    });
    card.querySelectorAll('.mtChip').forEach(b=> b.onclick = ()=>{
      const o = q.options[Number(b.dataset.k)];
      let k = testMatchPick;
      if(k===null) k = q.answer.findIndex(a=>!a);
      if(k<0) return;
      const prev = q.answer.indexOf(o); if(prev>=0) q.answer[prev] = '';
      q.answer[k] = o;
      const nextEmpty = q.answer.findIndex(a=>!a);
      testMatchPick = nextEmpty>=0 ? nextEmpty : null;
      renderTestTaking();
    });
  }
  area.querySelectorAll('.examDots .dot').forEach(d=> d.onclick = ()=>{ testPos = Number(d.dataset.k); testMatchPick = null; renderTestTaking(); });
  document.getElementById('tPrev').onclick = ()=>{ if(testPos>0){ testPos--; testMatchPick=null; renderTestTaking(); } };
  const nx = document.getElementById('tNext'); if(nx) nx.onclick = ()=>{ testPos++; testMatchPick=null; renderTestTaking(); };
  const fin = document.getElementById('tFinish'); if(fin) fin.onclick = finishTest;
  document.getElementById('tQuit').onclick = ()=>{
    showSheet('neutral', 'テストを中断しますか？', '途中までの回答は記録されません', [
      {label:'中断する', primary:true, onclick: ()=>{ hideSheet(); testState='setup'; renderVocabTest(); window.scrollTo({top:0}); }},
      {label:'続ける', onclick: hideSheet},
    ]);
  };
  const cur = area.querySelector('.examDots .dot.cur'); if(cur && cur.scrollIntoView) cur.scrollIntoView({block:'nearest', inline:'center'});
}

function finishTest(){
  const left = testQuestionCount() - testAnsweredCount();
  if(left > 0){
    showSheet('neutral', `未回答が ${left}問 あります`, 'このまま提出すると、未回答は不正解になります', [
      {label:'提出する', primary:true, onclick: ()=>{ hideSheet(); submitTest(); }},
      {label:'戻って解く', onclick: ()=>{ hideSheet(); testPos = testQuestions.findIndex(q=>!isAnswered(q)); renderTestTaking(); }},
    ]);
    return;
  }
  submitTest();
}

// keyboard: 1–4 / A–D choose, ←/→ move, O/X for ○×
document.addEventListener('keydown', (e)=>{
  if(testState!=='taking' || vocabMode!=='test' || !document.body.classList.contains('examMode')) return;
  if(e.target && e.target.tagName==='INPUT') return;
  const q = testQuestions[testPos]; if(!q) return;
  const k = e.key.toLowerCase();
  if(k==='arrowright' && testPos<testQuestions.length-1){ testPos++; testMatchPick=null; renderTestTaking(); }
  else if(k==='arrowleft' && testPos>0){ testPos--; testMatchPick=null; renderTestTaking(); }
  else if(q.type==='mc'){
    const i = '1234'.indexOf(k)>=0 ? '1234'.indexOf(k) : 'abcd'.indexOf(k);
    if(i>=0){ const b = document.querySelector(`.opt[data-k="${i}"]`); if(b) b.click(); }
  } else if(q.type==='tf'){
    if(k==='o' || k==='1'){ const b = document.querySelector('.tfO'); if(b) b.click(); }
    if(k==='x' || k==='2'){ const b = document.querySelector('.tfX'); if(b) b.click(); }
  }
});

function gradeTitle(pct){
  if(pct===100) return {t:'天才！', s:'全問正解、パーフェクトです 🎉'};
  if(pct>=80) return {t:'すばらしい！', s:'あと少しで満点。間違えた語をおさえよう'};
  if(pct>=60) return {t:'いい調子！', s:'間違えた語を復習すれば、もっと伸びます'};
  if(pct>=30) return {t:'その調子！', s:'学習モードで間違えた語を覚えてから再挑戦しよう'};
  return {t:'ここからスタート！', s:'まずはカードや学習モードで単語に慣れよう'};
}

function renderTestResult(){
  setExamMode(false);
  const area = document.getElementById('vocabArea');
  const R = testLastResult;
  const wrongIdx = [...new Set(R.rows.filter(r=>!r.ok).map(r=>r.idx))];
  const g = gradeTitle(R.pct);
  const sec = Math.round(R.ms/1000);
  const prev = R.prevPct;
  const diff = prev===null || prev===undefined ? '' : (R.pct-prev > 0 ? `<span class="goodTxt">▲ ${R.pct-prev}</span>` : (R.pct-prev < 0 ? `<span class="badTxt">▼ ${prev-R.pct}</span>` : '±0'));
  const rows = R.rows.map((r,n)=>({r,n})).filter(x => testReviewFilter==='all' || !x.r.ok);
  area.innerHTML = `
    <div class="card resultHero ${R.pct>=80?'great':''}" id="testResultCard">
      <div id="testConf"></div>
      <div class="resultLion">${LION_SVG}</div>
      <div class="resultGrade">${g.t}</div>
      <div class="resultMsg">${g.s}</div>
      <div class="scoreBox">
        <div class="scoreMain"><b>${R.correct}</b><span>/ ${R.total}</span></div>
        <div class="scoreStats">
          <div><span>正答率</span><b>${R.pct}%</b></div>
          <div><span>時間</span><b>${Math.floor(sec/60)}:${String(sec%60).padStart(2,'0')}</b></div>
          <div><span>前回比</span><b>${diff || '―'}</b></div>
        </div>
      </div>
      <div class="resultBtns">
        ${wrongIdx.length ? `<button class="primary big block" id="tRetake">間違えた ${wrongIdx.length} 語で再テスト</button>` : ''}
        <div class="resultBtnRow">
          <button id="tAgain">もう一度</button>
          <button id="tNew">設定を変える</button>
        </div>
      </div>
    </div>
    <div class="reviewHead">
      <div class="setupLabel" style="margin:0">答え合わせ</div>
      <div class="seg small" id="tFilter">
        <button data-v="all" class="${testReviewFilter==='all'?'on':''}">すべて ${R.total}</button>
        <button data-v="ng" class="${testReviewFilter==='ng'?'on':''}">まちがい ${R.total-R.correct}</button>
      </div>
    </div>
    <div class="card reviewList">
      ${rows.length ? rows.map(({r,n})=>`
        <div class="rvRow ${r.ok?'ok':'ng'}">
          <span class="rvMark">${r.ok?'✓':'✕'}</span>
          <div class="rvMain">
            <div class="rvQ">${escapeHtml(r.q.type==='matching' ? VOCAB[r.idx].term : r.q.prompt)}${r.q.type==='tf' ? `<span class="rvShown">＝ ${escapeHtml(r.q.shown)}</span>` : ''}</div>
            ${r.ok ? `<div class="rvA">${escapeHtml(r.yours)}</div>` : `<div class="rvA ng">あなた：${escapeHtml(r.yours)}</div><div class="rvA ok">正解：${escapeHtml(r.right)}</div>`}
          </div>
          <span class="rvType">${TEST_TYPE_INFO[r.q.type].name}</span>
          ${starBtn(r.idx)}
        </div>`).join('') : '<div class="empty">まちがいはありません 🎉</div>'}
    </div>`;
  if(R.pct>=80 && !R.celebrated){ R.celebrated = true; fireConfetti(document.getElementById('testConf')); }
  const rt = document.getElementById('tRetake');
  if(rt) rt.onclick = ()=>{ testRetakePool = wrongIdx; testState='setup'; startTest(); };
  document.getElementById('tAgain').onclick = ()=>{ testRetakePool = null; startTest(); };
  document.getElementById('tNew').onclick = ()=>{ testRetakePool = null; testState='setup'; renderVocabTest(); window.scrollTo({top:0}); };
  area.querySelectorAll('#tFilter button').forEach(b=> b.onclick = ()=>{ testReviewFilter = b.dataset.v; renderTestResult(); });
}

function gradeTest(){
  const rows = [];
  testQuestions.forEach(q=>{
    if(q.type==='tf'){
      rows.push({q, idx:q.idx, ok: q.answer!==null && q.answer===q.correct,
        yours: q.answer===null ? '（未回答）' : (q.answer ? '○ 正しい' : '× 誤り'),
        right: q.correct ? '○ 正しい' : `× 誤り（正しくは「${testSide(q.idx, q.dir).answer}」）`});
    } else if(q.type==='mc'){
      rows.push({q, idx:q.idx, ok: q.answer===q.right, yours: q.answer===null ? '（未回答）' : q.answer, right:q.right});
    } else if(q.type==='written'){
      rows.push({q, idx:q.idx, ok: normalizeAnswer(q.answer)===normalizeAnswer(q.right) && !!q.answer.trim(),
        yours: q.answer.trim() || '（未回答）', right:q.right});
    } else {
      q.items.forEach((idx,k)=> rows.push({q, idx, k, ok: q.answer[k]===VOCAB[idx].gloss,
        yours: q.answer[k] || '（未回答）', right: VOCAB[idx].gloss}));
    }
  });
  return rows;
}

function submitTest(){
  const rows = gradeTest();
  const correct = rows.filter(r=>r.ok).length;
  const total = rows.length;
  const pct = total ? Math.round(correct/total*100) : 0;
  const prevTests = store.data.testHistory.filter(h => h.round===vocabRound && h.chapter===vocabChapter && !h.retake && (h.filter||'all')===vocabFilterKey());
  const prevPct = !testRetakePool && prevTests.length ? prevTests[prevTests.length-1].pct : null;
  testLastResult = {rows, correct, total, pct, prevPct, ms: Date.now()-testStartTs};
  testReviewFilter = 'all';
  store.data.testHistory.push({ts: Date.now(), round: vocabRound, chapter: vocabChapter, correct, total, pct, retake: !!testRetakePool, filter: vocabFilterKey()});
  if(store.data.testHistory.length > 50) store.data.testHistory = store.data.testHistory.slice(-50);
  store.save();
  testState = 'result';
  renderVocabTest();
  window.scrollTo({top:0});
}

function resetTestSession(){ testState = 'setup'; testQuestions = []; testRetakePool = null; setExamMode(false); }

document.getElementById('vocabRound').innerHTML =
  `<option value="all">すべての回</option>` + VOCAB_ROUNDS.map(r=>`<option value="${r}">${r}</option>`).join('');
document.getElementById('vocabRound').style.display = VOCAB_ROUNDS.length ? '' : 'none';
document.getElementById('vocabRound').onchange = (e)=>{
  vocabRound = e.target.value; vocabFlipped=false; vocabShowContext=false;
  buildVocabOrder();
  resetLearnSession();
  resetTestSession();
  if(vocabMode==='match') buildMatchGame();
  renderVocabRoot();
};
document.getElementById('vocabChapter').innerHTML = chapterSelectHtml('すべての章');
document.getElementById('vocabChapter').onchange = (e)=>{
  vocabChapter = e.target.value; vocabFlipped=false; vocabShowContext=false;
  buildVocabOrder();
  resetLearnSession();
  resetTestSession();
  if(vocabMode==='match') buildMatchGame();
  renderVocabRoot();
};
document.querySelectorAll('#cardDir button').forEach(b => b.onclick = ()=>{
  if(store.data.cardDir === b.dataset.d) return;
  store.data.cardDir = b.dataset.d; store.save(true);
  renderVocabCard();   // 同じカードのまま、向きだけ変える
});
document.getElementById('ktNo').innerHTML =
  `<option value="all">すべての回</option>` + KT_NOS.map(n=>`<option value="${n}">第${n}回の小テスト</option>`).join('');
document.getElementById('ktNo').onchange = (e)=>{
  ktNo = e.target.value; vocabFlipped=false; vocabShowContext=false;
  buildVocabOrder();
  resetLearnSession();
  resetTestSession();
  if(vocabMode==='match') buildMatchGame();
  renderVocabRoot();
};
document.getElementById('vocabFilter').onchange = (e)=>{
  vocabFilterMode = e.target.value; vocabFlipped=false; vocabShowContext=false;
  buildVocabOrder();
  resetLearnSession();
  resetTestSession();
  if(vocabMode==='match') buildMatchGame();
  renderVocabRoot();
};

// ================= UNDERLINE TAB =================
let underlineOrder = [];
let underlineIdx = 0;
let underlineChapter = 'all';

function buildUnderlineOrder(){
  let idxs = UNDERLINE.map((_,i)=>i);
  if(practiceRound !== 'all') idxs = idxs.filter(i => UNDERLINE[i].round === practiceRound);
  underlineOrder = shuffle(idxs);
  underlineIdx = 0;
}

function renderUnderline(){
  const area = document.getElementById('underlineArea');
  if(UNDERLINE.length===0){
    area.innerHTML = `<div class="card empty">まだ問題が登録されていません。</div>`;
    return;
  }
  if(underlineOrder.length===0){
    area.innerHTML = `<div class="card empty">この条件の下線部はありません。</div>`;
    return;
  }
  if(underlineIdx >= underlineOrder.length) underlineIdx = 0;
  const gi = underlineOrder[underlineIdx];
  const item = UNDERLINE[gi];
  area.innerHTML = `
    <div class="progress">${underlineIdx+1} / ${underlineOrder.length}（${item.round ? roundLabel(item)+'・' : ''}第${item.chapter}章）：${item.enHtml.includes('<u>') ? '下線部' : '全文'}を日本語に訳してみましょう。</div>
    <div class="card">
      ${item.task ? `<div class="point-badge">課題：${item.task}</div>` : ''}
      <div class="en">${item.enHtml}</div>
      <textarea id="ansBox" placeholder="下線部の日本語訳を入力"></textarea>
      <div class="btnrow">
        <button class="primary" id="showAns">答えを見る</button>
      </div>
      <div class="reveal" id="revealArea" style="display:none">
        <div class="jp"><b style="color:var(--ink)">全体の日本語訳：</b><br>${item.jp}</div>
        ${item.note ? `<div class="explain">${item.note.replace(/。\s+(?=\S)/g, '。<br>')}</div>` : ''}
        <div class="btnrow">
          <button class="good" id="selfGood">できた</button>
          <button class="bad" id="selfBad">もう一度復習</button>
          <button id="nextUnderline">次の問題</button>
        </div>
      </div>
    </div>
  `;
  document.getElementById('showAns').onclick = ()=>{
    document.getElementById('revealArea').style.display = 'block';
  };
  document.getElementById('selfGood').onclick = ()=>{
    store.data.underlineDone[gi] = true;
    delete store.data.underlineWrong[gi];
    store.save(); updateStats();
    underlineIdx++; renderUnderline();
  };
  document.getElementById('selfBad').onclick = ()=>{
    store.data.underlineWrong[gi] = true;
    store.save(); updateStats();
    underlineIdx++; renderUnderline();
  };
  const nb = document.getElementById('nextUnderline');
  if(nb) nb.onclick = ()=>{ underlineIdx++; renderUnderline(); };
}

document.getElementById('underlineChapter').innerHTML = chapterSelectHtml('すべての章');
document.getElementById('underlineChapter').onchange = (e)=>{ underlineChapter = e.target.value; buildUnderlineOrder(); renderUnderline(); };

// ================= QUIZ TAB (translate + comprehension) =================
let quizMode = 'translate';
let quizOrder = [];
let quizIdx = 0;
let quizAnswered = false;
let quizChapter = 'all';

let compOrder = [];
let compIdx = 0;

function buildQuizOrder(){
  let idxs = QUIZ.map((_,i)=>i);
  if(practiceRound !== 'all') idxs = idxs.filter(i => QUIZ[i].round === practiceRound);
  quizOrder = shuffle(idxs).slice(0, 30);
  quizIdx = 0;
}

function buildCompOrder(){
  let idxs = COMPREHENSION.map((_,i)=>i);
  if(practiceRound !== 'all') idxs = idxs.filter(i => COMPREHENSION[i].round === practiceRound);
  compOrder = shuffle(idxs);
  compIdx = 0;
}

function buildChoices(correctIdx){
  const pool = QUIZ.filter((_,i)=>i!==correctIdx).map(q=>q.jp);
  const decoys = shuffle(pool).slice(0,3);
  const options = shuffle([QUIZ[correctIdx].jp, ...decoys]);
  return options;
}

function renderQuizRoot(){
  document.getElementById('quizChapter').querySelector('option[value="all"]').textContent =
    quizMode==='translate' ? 'すべての章（ランダム30問）' : 'すべての章';
  if(quizMode==='translate') renderQuiz();
  else renderComprehension();
}

document.getElementById('quizSubtabs').querySelectorAll('.subtab').forEach(t=>{
  t.onclick = ()=>{
    document.getElementById('quizSubtabs').querySelectorAll('.subtab').forEach(x=>x.classList.remove('active'));
    t.classList.add('active');
    quizMode = t.dataset.qmode;
    renderQuizRoot();
  };
});

function renderQuiz(){
  const area = document.getElementById('quizArea');
  if(QUIZ.length===0){
    area.innerHTML = `<div class="card empty">まだ問題が登録されていません。</div>`;
    return;
  }
  if(quizOrder.length===0){
    area.innerHTML = `<div class="card empty">この条件の問題はありません。</div>`;
    return;
  }
  if(quizIdx >= quizOrder.length){
    area.innerHTML = `<div class="card empty" id="quizDoneCard">クイズ終了です。お疲れ様でした。<div class="btnrow" style="justify-content:center"><button class="primary" id="restartQuiz">もう一度</button></div></div>`;
    fireConfetti(document.getElementById('quizDoneCard'));
    document.getElementById('restartQuiz').onclick = ()=>{ buildQuizOrder(); renderQuiz(); };
    return;
  }
  const qi = quizOrder[quizIdx];
  const item = QUIZ[qi];
  const options = buildChoices(qi);
  quizAnswered = false;
  area.innerHTML = `
    <div class="progress">${quizIdx+1} / ${quizOrder.length}（第${item.chapter}章）：正しい日本語訳を選んでください</div>
    <div class="card">
      <div class="en">${item.en}</div>
      <div id="choiceArea"></div>
    </div>
  `;
  const choiceArea = document.getElementById('choiceArea');
  options.forEach(opt=>{
    const b = document.createElement('button');
    b.className = 'choice';
    b.textContent = opt;
    b.onclick = ()=>{
      if(quizAnswered) return;
      quizAnswered = true;
      const correct = opt === item.jp;
      store.data.quizScore.total++;
      if(correct){ store.data.quizScore.correct++; delete store.data.quizWrong[qi]; }
      else{ store.data.quizWrong[qi] = true; }
      store.save(); updateStats();
      Array.from(choiceArea.children).forEach(c=>{
        c.disabled = true;
        if(c.textContent === item.jp) c.classList.add('correct');
        else if(c===b) c.classList.add('wrong');
      });
      const nextBtn = document.createElement('button');
      nextBtn.className = 'primary';
      nextBtn.textContent = '次へ';
      nextBtn.style.marginTop = '14px';
      nextBtn.onclick = ()=>{ quizIdx++; renderQuiz(); };
      choiceArea.appendChild(nextBtn);
    };
    choiceArea.appendChild(b);
  });
}

function renderComprehension(){
  const area = document.getElementById('quizArea');
  if(COMPREHENSION.length===0){
    area.innerHTML = `<div class="card empty">まだ問題が登録されていません。</div>`;
    return;
  }
  if(compOrder.length===0){
    area.innerHTML = `<div class="card empty">この条件の問題はありません。</div>`;
    return;
  }
  if(compIdx >= compOrder.length){
    area.innerHTML = `<div class="card empty" id="compDoneCard">内容理解クイズ終了です。お疲れ様でした。<div class="btnrow" style="justify-content:center"><button class="primary" id="restartComp">もう一度</button></div></div>`;
    fireConfetti(document.getElementById('compDoneCard'));
    document.getElementById('restartComp').onclick = ()=>{ buildCompOrder(); renderComprehension(); };
    return;
  }
  const ci = compOrder[compIdx];
  const item = COMPREHENSION[ci];
  let answered = false;
  area.innerHTML = `
    <div class="progress">${compIdx+1} / ${compOrder.length}（第${item.chapter}章）：本文の内容として正しいものを選んでください</div>
    <div class="card">
      <div class="en" style="font-size:16.5px; font-weight:600">${item.q}</div>
      <div id="compChoiceArea"></div>
    </div>
  `;
  const choiceArea = document.getElementById('compChoiceArea');
  const options = shuffle(item.choices);
  options.forEach(opt=>{
    const b = document.createElement('button');
    b.className = 'choice';
    b.textContent = opt;
    b.onclick = ()=>{
      if(answered) return;
      answered = true;
      const correct = opt === item.answer;
      store.data.comprehensionScore.total++;
      if(correct){ store.data.comprehensionScore.correct++; delete store.data.comprehensionWrong[ci]; }
      else{ store.data.comprehensionWrong[ci] = true; }
      store.save(); updateStats();
      Array.from(choiceArea.children).forEach(c=>{
        c.disabled = true;
        if(c.textContent === item.answer) c.classList.add('correct');
        else if(c===b) c.classList.add('wrong');
      });
      const ex = document.createElement('div');
      ex.className = 'explain';
      ex.textContent = item.explain;
      choiceArea.appendChild(ex);
      const nextBtn = document.createElement('button');
      nextBtn.className = 'primary';
      nextBtn.textContent = '次へ';
      nextBtn.style.marginTop = '14px';
      nextBtn.onclick = ()=>{ compIdx++; renderComprehension(); };
      choiceArea.appendChild(nextBtn);
    };
    choiceArea.appendChild(b);
  });
}

document.getElementById('quizChapter').innerHTML = chapterSelectHtml('すべての章（ランダム30問）');
document.getElementById('quizChapter').onchange = (e)=>{
  quizChapter = e.target.value;
  buildQuizOrder(); buildCompOrder();
  renderQuizRoot();
};

// ================= GRAMMAR TAB =================
let grammarOrder = [];
let grammarIdx = 0;
let grammarAnswered = false;
let grammarHintShown = false;

function buildGrammarOrder(){
  grammarOrder = shuffle(GRAMMAR.map((_,i)=>i).filter(i => practiceRound==='all' || GRAMMAR[i].round===practiceRound));
  grammarIdx = 0;
}

function renderGrammar(){
  const area = document.getElementById('grammarArea');
  if(GRAMMAR.length===0){
    area.innerHTML = `<div class="card empty">まだ問題が登録されていません。</div>`;
    return;
  }
  if(grammarOrder.length===0){
    area.innerHTML = `<div class="card empty">このセットには文法問題がありません。</div>`;
    return;
  }
  if(grammarIdx >= grammarOrder.length){
    area.innerHTML = `<div class="card empty" id="gramDoneCard">文法問題は以上です。お疲れ様でした。<div class="btnrow" style="justify-content:center"><button class="primary" id="restartGrammar">もう一度</button></div></div>`;
    fireConfetti(document.getElementById('gramDoneCard'));
    document.getElementById('restartGrammar').onclick = ()=>{ buildGrammarOrder(); renderGrammar(); };
    return;
  }
  const gi = grammarOrder[grammarIdx];
  const item = GRAMMAR[gi];
  grammarAnswered = false;
  grammarHintShown = false;
  area.innerHTML = `
    <div class="progress">${grammarIdx+1} / ${grammarOrder.length}</div>
    <div class="card">
      <div id="gHintArea">
        <button id="gShowHint">💡 ヒント（文法ポイント）を見る</button>
      </div>
      <div class="en" style="margin-top:14px">${item.en}</div>
      <div id="gChoiceArea"></div>
      <div id="gExplain" style="display:none" class="explain"></div>
    </div>
  `;
  document.getElementById('gShowHint').onclick = ()=>{
    grammarHintShown = true;
    document.getElementById('gHintArea').innerHTML = `<div class="point-badge">${item.point}</div>`;
  };
  const choiceArea = document.getElementById('gChoiceArea');
  const options = shuffle(item.choices);
  options.forEach(opt=>{
    const b = document.createElement('button');
    b.className = 'choice';
    b.textContent = opt;
    b.onclick = ()=>{
      if(grammarAnswered) return;
      grammarAnswered = true;
      const correct = opt === item.answer;
      store.data.grammarScore.total++;
      if(correct){ store.data.grammarScore.correct++; delete store.data.grammarWrong[gi]; }
      else{ store.data.grammarWrong[gi] = true; }
      store.save(); updateStats();
      if(!grammarHintShown){
        document.getElementById('gHintArea').innerHTML = `<div class="point-badge">${item.point}</div>`;
      }
      Array.from(choiceArea.children).forEach(c=>{
        c.disabled = true;
        if(c.textContent === item.answer) c.classList.add('correct');
        else if(c===b) c.classList.add('wrong');
      });
      const ex = document.getElementById('gExplain');
      ex.style.display = 'block';
      ex.textContent = item.explain;
      const nextBtn = document.createElement('button');
      nextBtn.className = 'primary';
      nextBtn.textContent = '次へ';
      nextBtn.style.marginTop = '14px';
      nextBtn.onclick = ()=>{ grammarIdx++; renderGrammar(); };
      choiceArea.appendChild(nextBtn);
    };
    choiceArea.appendChild(b);
  });
}

// ================= KOTEST TAB (weekly pop-quiz fill-in-the-blank) =================
let kotestOrder = [];
let kotestIdx = 0;
let kotestAnswered = false;

function buildKotestOrder(){
  kotestOrder = shuffle(KOTEST.map((_,i)=>i).filter(i => practiceRound==='all' || KOTEST[i].round===practiceRound));
  kotestIdx = 0;
}

function kotestChoices(item){
  const ans = item.answer;
  const isShort = ans.split(' ').length === 1 && ans.length <= 6;
  const sameBucket = [...new Set(KOTEST.map(x=>x.answer))].filter(a=>{
    const aShort = a.split(' ').length === 1 && a.length <= 6;
    return aShort === isShort && a.toLowerCase() !== ans.toLowerCase();
  });
  const decoys = shuffle(sameBucket).slice(0,3);
  return shuffle([ans, ...decoys]);
}

function renderKotest(){
  const area = document.getElementById('kotestArea');
  if(KOTEST.length===0){
    area.innerHTML = `<div class="card empty">まだ問題が登録されていません。</div>`;
    return;
  }
  if(kotestOrder.length===0){
    area.innerHTML = `<div class="card empty">このセットには小テストの問題がありません。</div>`;
    return;
  }
  if(kotestIdx >= kotestOrder.length){
    area.innerHTML = `<div class="card empty" id="kotestDoneCard">小テスト対策は以上です。お疲れ様でした。<div class="btnrow" style="justify-content:center"><button class="primary" id="restartKotest">もう一度</button></div></div>`;
    fireConfetti(document.getElementById('kotestDoneCard'));
    document.getElementById('restartKotest').onclick = ()=>{ buildKotestOrder(); renderKotest(); };
    return;
  }
  const ki = kotestOrder[kotestIdx];
  const item = KOTEST[ki];
  kotestAnswered = false;
  area.innerHTML = `
    <div class="progress">${kotestIdx+1} / ${kotestOrder.length}：空欄に入る語句を選んでください</div>
    <div class="card">
      <div class="en" style="font-size:17px">${item.en}</div>
      <div class="jp">${item.jp || ''}</div>
      <div id="kChoiceArea" style="margin-top:14px"></div>
      <div id="kExplain" style="display:none" class="explain"></div>
    </div>
  `;
  const choiceArea = document.getElementById('kChoiceArea');
  kotestChoices(item).forEach(opt=>{
    const b = document.createElement('button');
    b.className = 'choice';
    b.textContent = opt;
    b.onclick = ()=>{
      if(kotestAnswered) return;
      kotestAnswered = true;
      const correct = opt === item.answer;
      store.data.kotestScore.total++;
      if(correct){ store.data.kotestScore.correct++; delete store.data.kotestWrong[ki]; }
      else{ store.data.kotestWrong[ki] = true; }
      store.save(); updateStats();
      Array.from(choiceArea.children).forEach(c=>{
        c.disabled = true;
        if(c.textContent === item.answer) c.classList.add('correct');
        else if(c===b) c.classList.add('wrong');
      });
      if(item.explain){
        const ex = document.getElementById('kExplain');
        ex.style.display = 'block';
        ex.textContent = item.explain;
      }
      const nextBtn = document.createElement('button');
      nextBtn.className = 'primary';
      nextBtn.textContent = '次へ';
      nextBtn.style.marginTop = '14px';
      nextBtn.onclick = ()=>{ kotestIdx++; renderKotest(); };
      choiceArea.appendChild(nextBtn);
    };
    choiceArea.appendChild(b);
  });
}

// ================= SUMMARY TAB =================
const CHAR_ICON = {
  peter:   {bg:'#8a5a3b', mark:`<polygon points="62,10 65,17 72,18 66,23 68,30 62,26 56,30 58,23 52,18 59,17" fill="#f3e6d8"/>`},
  susan:   {bg:'#a9776a', mark:`<circle cx="63" cy="16" r="5" fill="#f3e6d8"/><path d="M52 18 Q58 12 63 16 Q68 12 74 18" stroke="#f3e6d8" stroke-width="2" fill="none"/>`},
  edmund:  {bg:'#6b6b64', mark:`<rect x="55" y="9" width="15" height="15" rx="3" fill="#f3e6d8"/><rect x="55" y="9" width="15" height="15" rx="3" fill="none" stroke="#c9793f" stroke-width="1.5"/>`},
  lucy:    {bg:'#c9793f', mark:`<circle cx="63" cy="16" r="4" fill="#fff7e6"/><circle cx="55" cy="20" r="3" fill="#fff7e6"/><circle cx="71" cy="20" r="3" fill="#fff7e6"/><circle cx="63" cy="24" r="3" fill="#fff7e6"/>`},
  tumnus_icon: {bg:'#7a5c3e', mark:`<path d="M50 20 Q46 8 54 6" stroke="#f3e6d8" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M76 20 Q80 8 72 6" stroke="#f3e6d8" stroke-width="3" fill="none" stroke-linecap="round"/>`},
  witch_icon: {bg:'#7891a8', mark:`<polygon points="63,6 70,20 56,20" fill="#dbe8f0"/><circle cx="63" cy="6" r="3" fill="#dbe8f0"/>`},
  professor: {bg:'#5c4a3a', mark:`<circle cx="55" cy="14" r="6" fill="none" stroke="#f3e6d8" stroke-width="2"/><circle cx="71" cy="14" r="6" fill="none" stroke="#f3e6d8" stroke-width="2"/><line x1="61" y1="14" x2="65" y2="14" stroke="#f3e6d8" stroke-width="2"/>`},
  macready:  {bg:'#8a6d5a', mark:`<circle cx="64" cy="14" r="5" fill="none" stroke="#f3e6d8" stroke-width="2.5"/><rect x="68" y="12" width="7" height="3.5" fill="#f3e6d8"/>`},
  dwarf_icon: {bg:'#5f6b5a', mark:`<polygon points="63,3 74,22 52,22" fill="#f3e6d8"/><circle cx="63" cy="3" r="2.5" fill="#c9793f"/>`},
  servants:  {bg:'#a89a8a', mark:`<circle cx="52" cy="14" r="4" fill="#f3e6d8"/><circle cx="64" cy="10" r="4" fill="#f3e6d8"/><circle cx="76" cy="14" r="4" fill="#f3e6d8"/>`},
  beaver:    {bg:'#7a5233', mark:`<ellipse cx="64" cy="15" rx="10" ry="5.5" fill="#f3e6d8"/><line x1="56" y1="15" x2="72" y2="15" stroke="#7a5233" stroke-width="1.2"/><line x1="60" y1="12" x2="60" y2="18" stroke="#7a5233" stroke-width="1"/><line x1="68" y1="12" x2="68" y2="18" stroke="#7a5233" stroke-width="1"/>`},
  beaver_mrs:{bg:'#9a6b48', mark:`<line x1="54" y1="8" x2="72" y2="22" stroke="#f3e6d8" stroke-width="2" stroke-linecap="round"/><ellipse cx="54" cy="8" rx="2.5" ry="3.5" fill="none" stroke="#f3e6d8" stroke-width="1.6"/><path d="M70 10 q6 4 2 10" stroke="#f3e6d8" stroke-width="1.6" fill="none"/>`},
  robin:     {bg:'#6f6a5a', mark:`<circle cx="64" cy="15" r="8" fill="#d9572b"/><circle cx="67" cy="12" r="1.6" fill="#2b2b2b"/><polygon points="71,13 76,14 71,16" fill="#e0b040"/>`},
  aslan:     {bg:'#c8952f', mark:`<circle cx="64" cy="15" r="9" fill="none" stroke="#fff3cf" stroke-width="3" stroke-dasharray="3 2"/><circle cx="64" cy="15" r="4" fill="#fff3cf"/>`},
  maugrim:   {bg:'#4f5560', mark:`<rect x="55" y="7" width="18" height="14" rx="2" fill="#f3e6d8"/><line x1="58" y1="11" x2="70" y2="11" stroke="#4f5560" stroke-width="1.4"/><line x1="58" y1="15" x2="68" y2="15" stroke="#4f5560" stroke-width="1.4"/><line x1="58" y1="18.5" x2="65" y2="18.5" stroke="#4f5560" stroke-width="1.4"/>`},
};

function avatarSvg(key, initial){
  const cfg = CHAR_ICON[key] || {bg:'#8a5a3b', mark:''};
  return `<svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg">
    <circle cx="40" cy="40" r="40" fill="${cfg.bg}"/>
    <text x="40" y="52" font-size="28" text-anchor="middle" fill="#fff" font-family="'Hiragino Sans', sans-serif" font-weight="700">${initial}</text>
    ${cfg.mark}
  </svg>`;
}

const BANNER_SVG = {
  wardrobe: `<svg viewBox="0 0 320 130" xmlns="http://www.w3.org/2000/svg">
    <rect width="320" height="130" fill="#f3e6d8"/>
    <rect x="120" y="15" width="90" height="100" rx="4" fill="#8a5a3b"/>
    <rect x="120" y="15" width="90" height="100" rx="4" fill="none" stroke="#5f3d27" stroke-width="2"/>
    <line x1="165" y1="15" x2="165" y2="115" stroke="#5f3d27" stroke-width="2"/>
    <circle cx="155" cy="65" r="2.5" fill="#f3e6d8"/><circle cx="175" cy="65" r="2.5" fill="#f3e6d8"/>
    <path d="M210 15 L245 25 L245 105 L210 115 Z" fill="#2b3a4a"/>
    <circle cx="228" cy="55" r="2" fill="#fff"/><circle cx="220" cy="70" r="1.5" fill="#fff"/><circle cx="235" cy="80" r="1.5" fill="#fff"/>
    <line x1="228" y1="40" x2="228" y2="95" stroke="#dbe8f0" stroke-width="1.5"/>
    <rect x="223" y="35" width="10" height="6" fill="#dbe8f0"/>
    <circle cx="60" cy="30" r="2" fill="#c9d9e4"/><circle cx="80" cy="55" r="1.5" fill="#c9d9e4"/>
    <circle cx="45" cy="75" r="2" fill="#c9d9e4"/><circle cx="270" cy="30" r="2" fill="#c9d9e4"/><circle cx="290" cy="60" r="1.5" fill="#c9d9e4"/>
  </svg>`,
  tumnus: `<svg viewBox="0 0 320 130" xmlns="http://www.w3.org/2000/svg">
    <rect width="320" height="130" fill="#f3e6d8"/>
    <path d="M0 130 C 40 40, 280 40, 320 130 Z" fill="#7a5c3e" opacity="0.22"/>
    <path d="M150 115 q10 -30 0 -40 q10 10 5 25 q10 -20 -2 -35 q12 8 8 30 q8 -10 2 -22 q6 15 -3 42 Z" fill="#c9793f"/>
    <ellipse cx="150" cy="118" rx="26" ry="5" fill="#5f3d27"/>
    <ellipse cx="220" cy="95" rx="35" ry="8" fill="#8a5a3b"/>
    <rect x="215" y="95" width="10" height="18" fill="#5f3d27"/>
    <rect x="205" y="82" width="10" height="10" rx="2" fill="#faf8f4"/>
    <rect x="228" y="82" width="10" height="10" rx="2" fill="#faf8f4"/>
    <path d="M70 90 a25 25 0 0 1 50 0 Z" fill="#a32d2d"/>
    <line x1="95" y1="90" x2="95" y2="120" stroke="#5f3d27" stroke-width="3"/>
  </svg>`,
  sledge: `<svg viewBox="0 0 320 130" xmlns="http://www.w3.org/2000/svg">
    <rect width="320" height="130" fill="#eaf1f6"/>
    <path d="M0 110 Q80 85 160 105 T320 100 V130 H0 Z" fill="#ffffff"/>
    <path d="M110 95 Q130 70 190 80 L200 95 Z" fill="#8a5a3b"/>
    <path d="M100 100 Q150 108 210 100" stroke="#5f3d27" stroke-width="4" fill="none" stroke-linecap="round"/>
    <polygon points="150,60 156,75 144,75" fill="#dbb35a"/>
    <polygon points="140,64 146,75 134,75" fill="#dbb35a"/>
    <polygon points="160,64 166,75 154,75" fill="#dbb35a"/>
    <path d="M60 60 l-10 -15 M60 60 l-2 -18 M60 60 l8 -14" stroke="#7a5c3e" stroke-width="2" fill="none"/>
    <path d="M85 60 l-10 -15 M85 60 l-2 -18 M85 60 l8 -14" stroke="#7a5c3e" stroke-width="2" fill="none"/>
    <circle cx="30" cy="30" r="2" fill="#c9d9e4"/><circle cx="250" cy="25" r="2" fill="#c9d9e4"/>
    <circle cx="280" cy="50" r="1.5" fill="#c9d9e4"/><circle cx="20" cy="60" r="1.5" fill="#c9d9e4"/>
  </svg>`,
  witch: `<svg viewBox="0 0 320 130" xmlns="http://www.w3.org/2000/svg">
    <rect width="320" height="130" fill="#dfe9f0"/>
    <path d="M20 0 L26 22 L32 0 Z" fill="#b9d3e0"/><path d="M60 0 L64 15 L68 0 Z" fill="#b9d3e0"/>
    <path d="M250 0 L256 26 L262 0 Z" fill="#b9d3e0"/><path d="M290 0 L294 14 L298 0 Z" fill="#b9d3e0"/>
    <polygon points="160,35 172,65 148,65" fill="#7891a8"/>
    <polygon points="140,45 150,65 130,65" fill="#7891a8"/>
    <polygon points="180,45 190,65 170,65" fill="#7891a8"/>
    <circle cx="160" cy="35" r="4" fill="#dbe8f0"/>
    <path d="M110 65 Q160 100 210 65 L220 118 Q160 130 100 118 Z" fill="#5c7186"/>
    <line x1="230" y1="70" x2="255" y2="115" stroke="#dbe8f0" stroke-width="3" stroke-linecap="round"/>
    <polygon points="230,63 236,72 224,72" fill="#dbe8f0"/>
  </svg>`,
  hideseek: `<svg viewBox="0 0 320 130" xmlns="http://www.w3.org/2000/svg">
    <rect width="320" height="130" fill="#f3e6d8"/>
    <rect x="30" y="15" width="70" height="100" rx="3" fill="#faf8f4" stroke="#8a5a3b" stroke-width="3"/>
    <circle cx="88" cy="65" r="2.5" fill="#8a5a3b"/>
    <rect x="220" y="30" width="60" height="80" rx="3" fill="#8a5a3b"/>
    <line x1="250" y1="30" x2="250" y2="110" stroke="#5f3d27" stroke-width="2"/>
    <circle cx="150" cy="95" r="10" fill="#c9793f"/><circle cx="180" cy="100" r="8" fill="#a9776a"/>
    <text x="140" y="45" font-size="26" fill="#8a5a3b" font-family="sans-serif" font-weight="700">?</text>
    <text x="185" y="60" font-size="18" fill="#c9793f" font-family="sans-serif" font-weight="700">?</text>
  </svg>`,
  robin: `<svg viewBox="0 0 320 130" xmlns="http://www.w3.org/2000/svg">
    <rect width="320" height="130" fill="#eaf1f6"/>
    <path d="M0 112 Q90 98 170 110 T320 104 V130 H0 Z" fill="#ffffff"/>
    <polygon points="40,108 60,58 80,108" fill="#5f7a63"/><polygon points="46,82 60,40 74,82" fill="#6d8a70"/>
    <polygon points="250,108 272,52 294,108" fill="#5f7a63"/><polygon points="257,80 272,34 287,80" fill="#6d8a70"/>
    <line x1="130" y1="62" x2="215" y2="62" stroke="#7a5c3e" stroke-width="4" stroke-linecap="round"/>
    <ellipse cx="175" cy="48" rx="15" ry="12" fill="#8a6a4a"/><circle cx="175" cy="51" r="8" fill="#d9572b"/>
    <circle cx="186" cy="40" r="7" fill="#8a6a4a"/><circle cx="188" cy="38" r="1.6" fill="#2b2b2b"/>
    <polygon points="193,39 200,40 193,42" fill="#e0b040"/><path d="M160 46 l-10 4 l10 3 Z" fill="#6f5238"/>
    <circle cx="112" cy="104" r="4" fill="#c9793f"/><circle cx="124" cy="106" r="4" fill="#a9776a"/><circle cx="136" cy="104" r="4" fill="#8a5a3b"/><circle cx="148" cy="106" r="4" fill="#6b6b64"/>
    <circle cx="30" cy="25" r="2" fill="#c9d9e4"/><circle cx="230" cy="20" r="2" fill="#c9d9e4"/><circle cx="300" cy="40" r="1.5" fill="#c9d9e4"/>
  </svg>`,
  dam: `<svg viewBox="0 0 320 130" xmlns="http://www.w3.org/2000/svg">
    <rect width="320" height="130" fill="#e6eef3"/>
    <path d="M0 40 L70 40 L120 130 L0 130 Z" fill="#d7e3d9"/><path d="M320 40 L250 40 L200 130 L320 130 Z" fill="#d7e3d9"/>
    <rect x="70" y="52" width="180" height="26" fill="#5f8a7a" opacity="0.55"/>
    <rect x="70" y="78" width="180" height="10" rx="2" fill="#8a5a3b"/>
    <path d="M78 88 v10 M90 88 v14 M102 88 v9 M114 88 v13 M126 88 v10 M138 88 v15 M150 88 v9 M162 88 v13 M174 88 v10 M186 88 v14 M198 88 v9 M210 88 v12 M222 88 v10 M234 88 v13" stroke="#cfe3ef" stroke-width="3" stroke-linecap="round"/>
    <path d="M95 118 q12 -8 24 0 t24 0 t24 0 t24 0 t24 0" stroke="#b9d3e0" stroke-width="4" fill="none"/>
    <path d="M140 78 Q140 44 160 44 Q180 44 180 78 Z" fill="#a8794f"/>
    <path d="M142 66 H178 M144 57 H176 M149 50 H171" stroke="#7a5233" stroke-width="1.5"/>
    <rect x="154" y="66" width="12" height="12" rx="5" fill="#5f3d27"/>
    <path d="M160 44 q-6 -8 0 -14 q6 -6 0 -14" stroke="#b8b8b8" stroke-width="3" fill="none" stroke-linecap="round"/>
  </svg>`,
};

function renderSummary(){
  const area = document.getElementById('summaryArea');
  let html = '';

  html += `<div class="toc">`;
  SUMMARY.chapters.forEach(c=>{ html += `<a href="#sum-ch${c.chapter}">第${c.chapter}章</a>`; });
  html += `<a href="#sum-chars">登場人物</a></div>`;

  html += `<div class="card" id="sum-chars"><div class="subhead">登場人物</div><div class="charGrid">`;
  SUMMARY.characters.forEach(ch=>{
    html += `
      <div class="charCard">
        ${avatarSvg(ch.svg, ch.name_jp[0])}
        <div class="charName">${ch.name_jp}</div>
        <div class="charNameEn">${ch.name_en}</div>
        <div class="charDesc">${ch.desc}</div>
      </div>
    `;
  });
  html += `</div></div>`;

  SUMMARY.chapters.forEach(c=>{
    const gpoints = c.grammar_points || [];
    const vocabFallback = c.keywords || [];
    html += `
      <div class="card" id="sum-ch${c.chapter}">
        ${BANNER_SVG[c.svg] || ''}
        <div class="chapTitle">第${c.chapter}章　${c.title_jp}</div>
        <div class="chapTitleEn">${c.title}</div>
        <div class="summaryText">${c.summary}</div>
        <div class="miniHead">この章の重要文法ポイント</div>
        ${gpoints.map(g=>`<div class="gpointRow"><div class="gpointName">${g.point}</div><div>${g.explain}</div></div>`).join('') || '<div class="progress">なし</div>'}
        <div class="miniHead">この章のキーワード</div>
        ${vocabFallback.map(v=>`<span class="chip">${v.term}: ${v.gloss}</span>`).join('')}
      </div>
    `;
  });

  area.innerHTML = html;
}

// ================= REVIEW TAB =================
function renderReview(){
  const area = document.getElementById('reviewArea');
  const qWrong = Object.keys(store.data.quizWrong).map(Number).filter(i=>QUIZ[i]);
  const uWrong = Object.keys(store.data.underlineWrong).map(Number).filter(i=>UNDERLINE[i]);
  const gWrong = Object.keys(store.data.grammarWrong).map(Number).filter(i=>GRAMMAR[i]);
  const cWrong = Object.keys(store.data.comprehensionWrong).map(Number).filter(i=>COMPREHENSION[i]);
  const kWrong = Object.keys(store.data.kotestWrong).map(Number).filter(i=>KOTEST[i]);

  if(qWrong.length===0 && uWrong.length===0 && gWrong.length===0 && cWrong.length===0 && kWrong.length===0){
    area.innerHTML = `<div class="card empty">苦手問題はありません。素晴らしい！<br>クイズ・下線部訳・文法問題・内容理解・小テスト対策で間違えると、ここに自動で表示されます。</div>`;
    return;
  }

  area.innerHTML = `
    <div class="reviewSection">
      <div class="subhead">小テスト対策の苦手問題（${kWrong.length}件）</div>
      <div id="reviewKotestArea"></div>
    </div>
    <div class="reviewSection">
      <div class="subhead">読解クイズ（日本語訳）の苦手問題（${qWrong.length}件）</div>
      <div id="reviewQuizArea"></div>
    </div>
    <div class="reviewSection">
      <div class="subhead">内容理解の苦手問題（${cWrong.length}件）</div>
      <div id="reviewCompArea"></div>
    </div>
    <div class="reviewSection">
      <div class="subhead">下線部訳の苦手問題（${uWrong.length}件）</div>
      <div id="reviewUnderlineArea"></div>
    </div>
    <div class="reviewSection">
      <div class="subhead">文法問題の苦手問題（${gWrong.length}件）</div>
      <div id="reviewGrammarArea"></div>
    </div>
  `;
  renderReviewKotest(kWrong);
  renderReviewQuiz(qWrong);
  renderReviewComp(cWrong);
  renderReviewUnderline(uWrong);
  renderReviewGrammar(gWrong);
}

function renderReviewKotest(list){
  const area = document.getElementById('reviewKotestArea');
  if(list.length===0){ area.innerHTML = `<div class="card empty" style="padding:16px">なし</div>`; return; }
  const ki = list[0];
  const item = KOTEST[ki];
  let answered = false;
  area.innerHTML = `<div class="card"><div class="en" style="font-size:17px">${item.en}</div><div class="jp">${item.jp || ''}</div><div id="rkChoiceArea" style="margin-top:14px"></div><div id="rkExplain" style="display:none" class="explain"></div></div>`;
  const choiceArea = document.getElementById('rkChoiceArea');
  kotestChoices(item).forEach(opt=>{
    const b = document.createElement('button');
    b.className = 'choice';
    b.textContent = opt;
    b.onclick = ()=>{
      if(answered) return;
      answered = true;
      const correct = opt === item.answer;
      if(correct){ delete store.data.kotestWrong[ki]; }
      store.save(); updateStats();
      Array.from(choiceArea.children).forEach(c=>{
        c.disabled = true;
        if(c.textContent === item.answer) c.classList.add('correct');
        else if(c===b) c.classList.add('wrong');
      });
      if(item.explain){
        const ex = document.getElementById('rkExplain');
        ex.style.display = 'block';
        ex.textContent = item.explain;
      }
      const nextBtn = document.createElement('button');
      nextBtn.className = 'primary';
      nextBtn.textContent = '次へ';
      nextBtn.style.marginTop = '14px';
      nextBtn.onclick = ()=>{ renderReview(); };
      choiceArea.appendChild(nextBtn);
    };
    choiceArea.appendChild(b);
  });
}

function renderReviewQuiz(list){
  const area = document.getElementById('reviewQuizArea');
  if(list.length===0){ area.innerHTML = `<div class="card empty" style="padding:16px">なし</div>`; return; }
  const qi = list[0];
  const item = QUIZ[qi];
  const options = buildChoices(qi);
  let answered = false;
  area.innerHTML = `<div class="card"><div class="en">${item.en}</div><div id="rqChoiceArea"></div></div>`;
  const choiceArea = document.getElementById('rqChoiceArea');
  options.forEach(opt=>{
    const b = document.createElement('button');
    b.className = 'choice';
    b.textContent = opt;
    b.onclick = ()=>{
      if(answered) return;
      answered = true;
      const correct = opt === item.jp;
      if(correct){ delete store.data.quizWrong[qi]; }
      store.save(); updateStats();
      Array.from(choiceArea.children).forEach(c=>{
        c.disabled = true;
        if(c.textContent === item.jp) c.classList.add('correct');
        else if(c===b) c.classList.add('wrong');
      });
      const nextBtn = document.createElement('button');
      nextBtn.className = 'primary';
      nextBtn.textContent = '次へ';
      nextBtn.style.marginTop = '14px';
      nextBtn.onclick = ()=>{ renderReview(); };
      choiceArea.appendChild(nextBtn);
    };
    choiceArea.appendChild(b);
  });
}

function renderReviewComp(list){
  const area = document.getElementById('reviewCompArea');
  if(list.length===0){ area.innerHTML = `<div class="card empty" style="padding:16px">なし</div>`; return; }
  const ci = list[0];
  const item = COMPREHENSION[ci];
  let answered = false;
  area.innerHTML = `<div class="card"><div class="en" style="font-weight:600">${item.q}</div><div id="rcChoiceArea"></div></div>`;
  const choiceArea = document.getElementById('rcChoiceArea');
  const options = shuffle(item.choices);
  options.forEach(opt=>{
    const b = document.createElement('button');
    b.className = 'choice';
    b.textContent = opt;
    b.onclick = ()=>{
      if(answered) return;
      answered = true;
      const correct = opt === item.answer;
      if(correct){ delete store.data.comprehensionWrong[ci]; }
      store.save(); updateStats();
      Array.from(choiceArea.children).forEach(c=>{
        c.disabled = true;
        if(c.textContent === item.answer) c.classList.add('correct');
        else if(c===b) c.classList.add('wrong');
      });
      const ex = document.createElement('div');
      ex.className = 'explain';
      ex.textContent = item.explain;
      choiceArea.appendChild(ex);
      const nextBtn = document.createElement('button');
      nextBtn.className = 'primary';
      nextBtn.textContent = '次へ';
      nextBtn.style.marginTop = '14px';
      nextBtn.onclick = ()=>{ renderReview(); };
      choiceArea.appendChild(nextBtn);
    };
    choiceArea.appendChild(b);
  });
}

function renderReviewUnderline(list){
  const area = document.getElementById('reviewUnderlineArea');
  if(list.length===0){ area.innerHTML = `<div class="card empty" style="padding:16px">なし</div>`; return; }
  const gi = list[0];
  const item = UNDERLINE[gi];
  area.innerHTML = `
    <div class="card">
      ${item.task ? `<div class="point-badge">課題：${item.task}</div>` : ''}
      <div class="en">${item.enHtml}</div>
      <div class="btnrow"><button class="primary" id="rUShowAns">答えを見る</button></div>
      <div class="reveal" id="rURevealArea" style="display:none">
        <div class="jp">${item.jp}</div>
        ${item.note ? `<div class="explain">${item.note.replace(/。\s+(?=\S)/g, '。<br>')}</div>` : ''}
        <div class="btnrow">
          <button class="good" id="rUGood">できた</button>
          <button class="bad" id="rUBad">もう一度復習</button>
        </div>
      </div>
    </div>
  `;
  document.getElementById('rUShowAns').onclick = ()=>{ document.getElementById('rURevealArea').style.display='block'; };
  document.getElementById('rUGood').onclick = ()=>{
    delete store.data.underlineWrong[gi];
    store.data.underlineDone[gi] = true;
    store.save(); updateStats(); renderReview();
  };
  document.getElementById('rUBad').onclick = ()=>{ renderReview(); };
}

function renderReviewGrammar(list){
  const area = document.getElementById('reviewGrammarArea');
  if(list.length===0){ area.innerHTML = `<div class="card empty" style="padding:16px">なし</div>`; return; }
  const gi = list[0];
  const item = GRAMMAR[gi];
  let answered = false;
  area.innerHTML = `
    <div class="card">
      <div id="rgHintArea"><button id="rgShowHint">💡 ヒント（文法ポイント）を見る</button></div>
      <div class="en" style="margin-top:14px">${item.en}</div>
      <div id="rgChoiceArea"></div>
      <div id="rgExplain" style="display:none" class="explain"></div>
    </div>
  `;
  document.getElementById('rgShowHint').onclick = ()=>{
    document.getElementById('rgHintArea').innerHTML = `<div class="point-badge">${item.point}</div>`;
  };
  const choiceArea = document.getElementById('rgChoiceArea');
  const options = shuffle(item.choices);
  options.forEach(opt=>{
    const b = document.createElement('button');
    b.className = 'choice';
    b.textContent = opt;
    b.onclick = ()=>{
      if(answered) return;
      answered = true;
      const correct = opt === item.answer;
      if(correct){ delete store.data.grammarWrong[gi]; }
      store.save(); updateStats();
      document.getElementById('rgHintArea').innerHTML = `<div class="point-badge">${item.point}</div>`;
      Array.from(choiceArea.children).forEach(c=>{
        c.disabled = true;
        if(c.textContent === item.answer) c.classList.add('correct');
        else if(c===b) c.classList.add('wrong');
      });
      const ex = document.getElementById('rgExplain');
      ex.style.display = 'block';
      ex.textContent = item.explain;
      const nextBtn = document.createElement('button');
      nextBtn.className = 'primary';
      nextBtn.textContent = '次へ';
      nextBtn.style.marginTop = '14px';
      nextBtn.onclick = ()=>{ renderReview(); };
      choiceArea.appendChild(nextBtn);
    };
    choiceArea.appendChild(b);
  });
}

// ================= APP SHELL: navigation, home, streak, bottom sheet =================
const PRACTICE_TABS = ['underline','quiz','grammar','kotest'];
let currentNav = 'home';
let currentPractice = 'underline';

function todayKey(d){
  d = d || new Date();
  return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`;
}
function markStudied(){ store.data.days[todayKey()] = true; }
function streakCount(){
  let n = 0; const d = new Date();
  // Today not studied yet doesn't break the streak until the day is over.
  if(!store.data.days[todayKey(d)]) d.setDate(d.getDate()-1);
  while(store.data.days[todayKey(d)]){ n++; d.setDate(d.getDate()-1); }
  return n;
}

function renderStreakChip(){
  const n = streakCount();
  const today = !!store.data.days[todayKey()];
  document.getElementById('streakChip').innerHTML =
    `<span class="flame ${today?'lit':''}">🔥</span><b>${n}</b><span class="streakUnit">日</span>`;
  document.getElementById('streakChip').title = today ? `${n}日連続で学習中` : '今日はまだ学習していません';
}

function showPanel(id){
  document.querySelectorAll('.panel').forEach(p=>p.classList.toggle('active', p.id==='panel-'+id));
}

function goTo(nav, sub){
  hideSheet();
  currentNav = nav;
  document.querySelectorAll('.navItem').forEach(n=>n.classList.toggle('active', n.dataset.nav===nav));
  if(nav !== 'practice'){
    document.getElementById('practiceSeg').style.display = 'none';
    document.getElementById('practiceSetBar').style.display = 'none';
  }
  if(nav==='practice'){
    if(sub){
      currentPractice = sub;
      // Shortcut into a tab without a chosen set: use the newest class round.
      if(!practiceSet){ practiceSet = newestRound(practiceRounds()); practiceRound = practiceSet; saveSets(); rebuildPractice(); }
    }
    showPracticeView();
  } else if(nav==='vocab'){
    showPanel('vocab');
    if(sub && !vocabSet){ enterVocabSet(newestRound(vocabRounds()), sub); return; }
    showVocabSetView();
    if(sub){
      const t = document.querySelector(`#vocabSubtabs .subtab[data-vmode="${sub}"]`);
      if(t) t.click();
    }
  } else {
    showPanel(nav);
  }
  if(nav==='home') renderHome();
  if(nav==='review') renderReview();
  if(nav==='summary') renderSummary();
  window.scrollTo({top:0});
}

function setVocabRound(r){
  const sel = document.getElementById('vocabRound');
  if(sel.value === r) return;
  sel.value = r;
  sel.onchange({target: sel});
  if(sel._prettyRefresh) sel._prettyRefresh();
}

function roundStats(r){
  const idxs = VOCAB.map((_,i)=>i).filter(i => r==='all' ? inAll(i) : VOCAB[i].round===r);
  const mastered = idxs.filter(i => (store.data.learn[i]||0) >= 2).length;
  const learning = idxs.filter(i => (store.data.learn[i]||0) === 1).length;
  const tests = store.data.testHistory.filter(h => h.round===r && !h.retake);
  const chapters = [...new Set(idxs.map(i=>VOCAB[i].chapter))].sort((a,b)=>a-b);
  return {total: idxs.length, mastered, learning, best: tests.length ? Math.max(...tests.map(h=>h.pct)) : null, chapters};
}

function lastExportLabel(){
  let t = null;
  try{ t = Number(localStorage.getItem('narnia-last-export')) || null; }catch(e){}
  if(!t) return '<span class="badTxt">まだバックアップを保存していません</span>';
  const days = Math.floor((Date.now()-t)/86400000);
  const when = new Date(t).toLocaleDateString('ja-JP',{month:'numeric',day:'numeric'});
  return days >= 14 ? `<span class="badTxt">最後の保存：${when}（${days}日前）。そろそろ保存がおすすめです</span>` : `最後の保存：${when}${days ? `（${days}日前）` : '（今日）'}`;
}

function renderHome(){
  const area = document.getElementById('homeArea');
  const h = new Date().getHours();
  const greet = h < 11 ? 'おはようございます' : (h < 18 ? 'こんにちは' : 'こんばんは');
  const n = streakCount();
  const todayDone = !!store.data.days[todayKey()];
  const week = [];
  for(let k=6;k>=0;k--){ const d = new Date(); d.setDate(d.getDate()-k); week.push(d); }
  const wd = ['日','月','火','水','木','金','土'];
  const wrongTotal = Object.keys(store.data.quizWrong).length + Object.keys(store.data.underlineWrong).length + Object.keys(store.data.grammarWrong).length + Object.keys(store.data.comprehensionWrong).length + Object.keys(store.data.kotestWrong).length;
  const rounds = VOCAB_ROUNDS.filter(r => r !== KT_ROUND).reverse();   // newest class first
  const practice = [
    {p:'underline', icon:'✍️', name:'下線部訳', n: UNDERLINE.length},
    {p:'quiz', icon:'📖', name:'読解クイズ', n: QUIZ.length + COMPREHENSION.length},
    {p:'grammar', icon:'🧩', name:'文法問題', n: GRAMMAR.length},
    {p:'kotest', icon:'🎯', name:'小テスト対策', n: KOTEST.length},
  ];
  const recent = store.data.testHistory.slice(-3).reverse();
  area.innerHTML = `
    <div class="card hero">
      <div class="heroTop">
        <div>
          <div class="heroGreet">${greet}</div>
          <div class="heroMsg">${todayDone ? `今日も学習できています。${n}日連続！` : (n ? `${n}日連続で学習中。今日も続けましょう` : '今日から学習をはじめましょう')}</div>
        </div>
        <div class="heroFlame ${todayDone?'lit':''}">🔥<span>${n}</span></div>
      </div>
      <div class="weekRow">${week.map(d=>{
        const on = !!store.data.days[todayKey(d)], isToday = todayKey(d)===todayKey();
        return `<div class="weekDay ${on?'on':''} ${isToday?'today':''}"><span class="wdDot">${on?'✓':''}</span><span class="wdLbl">${wd[d.getDay()]}</span></div>`;
      }).join('')}</div>
      <button class="primary big block" id="homeStart">${VOCAB.length ? '単語の学習をはじめる' : 'まだ単語がありません'}</button>
    </div>

    ${rounds.length ? `<div class="secHead">授業の回</div>` : ''}
    ${rounds.map(r=>{
      const s = roundStats(r);
      const pm = s.total ? s.mastered/s.total*100 : 0, pl = s.total ? s.learning/s.total*100 : 0;
      return `<div class="card roundCard">
        <div class="roundTop">
          <div><div class="roundName">${r}</div><div class="roundSub">第${s.chapters.join('・')}章・単語 ${s.total}語</div></div>
          <div class="roundPct">${s.total ? Math.round(pm) : 0}<small>% 習得</small></div>
        </div>
        <div class="learnBar"><span class="lbMastered" style="width:${pm}%"></span><span class="lbLearning" style="width:${pl}%"></span></div>
        <div class="roundMeta">${s.best!==null ? `テストのベスト ${s.best}%` : 'テストはまだ受けていません'}</div>
        <div class="roundBtns">
          <button data-r="${r}" data-m="learn">🧠 学習</button>
          <button data-r="${r}" data-m="test">📝 テスト</button>
          <button data-r="${r}" data-m="match">⏱ マッチ</button>
          <button data-r="${r}" data-m="card">🃏 カード</button>
        </div>
      </div>`;
    }).join('')}

    <div class="secHead">練習問題</div>
    <div class="tileGrid">
      ${practice.map(x=>`<button class="tile" data-p="${x.p}"><span class="tileIcon">${x.icon}</span><span class="tileName">${x.name}</span><span class="tileSub">${x.n ? x.n+'問' : '準備中'}</span></button>`).join('')}
    </div>

    ${wrongTotal ? `<button class="card reviewCta" id="homeReview"><span class="tileIcon">🔁</span><span><b>苦手問題が ${wrongTotal}件 あります</b><br><small>復習して弱点をなくしましょう</small></span><span class="chev">›</span></button>` : ''}

    <div class="secHead">成績</div>
    <div class="statrow" id="statrow"></div>

    ${recent.length ? `<div class="secHead">最近のテスト</div><div class="card">${recent.map(h=>`<div class="histRow"><span>${new Date(h.ts).toLocaleDateString('ja-JP',{month:'numeric',day:'numeric'})}・${h.round==='all'?'すべての回':h.round}</span><span>${h.correct} / ${h.total}</span><b class="${h.pct>=80?'goodTxt':(h.pct<50?'badTxt':'')}">${h.pct}%</b></div>`).join('')}</div>` : ''}

    <div class="secHead">学習記録のバックアップ</div>
    <div class="card backupCard">
      <div class="progress" style="margin-bottom:8px">学習記録はこの端末のブラウザに保存されています。ツールを更新しても消えませんが、機種変更やブラウザのデータ削除に備えて、ときどきファイルに保存しておくと安心です。</div>
      <div class="backupLast">${lastExportLabel()}</div>
      <div class="btnrow">
        <button class="primary" id="backupSave">💾 バックアップを保存</button>
        <button id="backupLoad">📂 バックアップから復元</button>
        <input type="file" id="backupFile" accept="application/json,.json" style="display:none">
      </div>
    </div>
    <div class="versionNote">バージョン ${APP_VERSION.replace(/\./g,'/')}</div>
  `;
  updateStats();
  document.getElementById('backupSave').onclick = ()=>{
    downloadBackup();
    try{ localStorage.setItem('narnia-last-export', String(Date.now())); }catch(e){}
    renderHome();
  };
  const fileInput = document.getElementById('backupFile');
  document.getElementById('backupLoad').onclick = ()=> fileInput.click();
  fileInput.onchange = ()=>{
    const f = fileInput.files && fileInput.files[0];
    if(!f) return;
    if(!confirm('今の学習記録を、選んだバックアップの内容に置き換えます。よろしいですか？')){ fileInput.value=''; return; }
    restoreBackupFromFile(f, ok=>{
      if(ok){ try{ sessionStorage.setItem('narnia-restored','1'); }catch(e){} location.reload(); }
      else showToast('⚠️', '復元できませんでした', ['このツールで保存したバックアップファイル（.json）を選んでください']);
      fileInput.value = '';
    });
  };
  document.getElementById('homeStart').onclick = ()=>{ if(VOCAB.length) goTo('vocab','learn'); };
  area.querySelectorAll('.roundBtns button').forEach(b=> b.onclick = ()=>{
    goTo('vocab');
    enterVocabSet(b.dataset.r, b.dataset.m);
  });
  area.querySelectorAll('.tile').forEach(b=> b.onclick = ()=> goTo('practice', b.dataset.p));
  const rv = document.getElementById('homeReview');
  if(rv) rv.onclick = ()=> goTo('review');
}

// ---- bottom feedback sheet (Duolingo-style) ----
let sheetTimer = null;
let sheetRaf = 0;
function showSheet(kind, title, bodyHtml, buttons, autoHideMs){
  const el = document.getElementById('sheet');
  clearTimeout(sheetTimer);
  el.className = 'sheet ' + kind;
  el.innerHTML = `<div class="sheetIn">
      <div class="sheetText"><div class="sheetTitle">${kind==='good'?'✓ ':(kind==='bad'?'✕ ':'')}${title}</div>${bodyHtml ? `<div class="sheetBody">${bodyHtml}</div>` : ''}</div>
      <div class="sheetBtns" id="sheetBtns"></div>
    </div>`;
  const row = el.querySelector('#sheetBtns');
  (buttons||[]).forEach(b=>{
    const btn = document.createElement('button');
    if(b.id) btn.id = b.id;
    btn.className = b.primary ? (kind==='good' ? 'good solid' : (kind==='bad' ? 'bad solid' : 'primary solid')) : 'ghost';
    btn.innerHTML = b.label;
    btn.onclick = b.onclick;
    row.appendChild(btn);
  });
  cancelAnimationFrame(sheetRaf);
  sheetRaf = requestAnimationFrame(()=> el.classList.add('show'));
  if(autoHideMs) sheetTimer = setTimeout(hideSheet, autoHideMs);
  const primary = row.querySelector('.solid');
  if(primary) primary.focus();
}
function hideSheet(){
  clearTimeout(sheetTimer);
  cancelAnimationFrame(sheetRaf);
  const el = document.getElementById('sheet');
  if(el) el.classList.remove('show');
}

document.querySelectorAll('.navItem').forEach(n=> n.onclick = ()=> goTo(n.dataset.nav));
document.querySelectorAll('#practiceSeg button').forEach(b=> b.onclick = ()=> goTo('practice', b.dataset.p));
// ================= STUDY SETS (choose a set first, then study inside it) =================
// A set is one class round ("第1回" ...) or "all". The chosen set sticks until
// the user presses "‹ セット一覧", and is remembered on this device.
const ROUND_INFO = __ROUND_INFO_JSON__;
const SETS_KEY = 'narnia-sets';
let vocabSet = null;      // null = showing the set list
let practiceSet = null;
let practiceRound = 'all';

function roundsOf(...lists){
  const seen = [];
  lists.forEach(list => list.forEach(it => { if(it.round && !seen.includes(it.round)) seen.push(it.round); }));
  return seen;
}
function vocabRounds(){ return roundsOf(VOCAB).filter(r => r !== KT_ROUND); }
function practiceRounds(){ return roundsOf(UNDERLINE, QUIZ, COMPREHENSION, GRAMMAR, KOTEST); }
function newestRound(rounds){ return rounds.length ? rounds[rounds.length-1] : 'all'; }

function roundSubtitle(r, items){
  const info = ROUND_INFO[r];
  if(info) return [info.title, info.pages].filter(Boolean).join('・');
  const ch = [...new Set(items.filter(it=>it.round===r).map(it=>it.chapter))].sort((a,b)=>a-b);
  return ch.length ? `第${ch.join('・')}章` : '';
}

function saveSets(){
  try{ localStorage.setItem(SETS_KEY, JSON.stringify({vocab: vocabSet, practice: practiceSet})); }catch(e){}
}
function restoreSets(){
  try{
    const s = JSON.parse(localStorage.getItem(SETS_KEY) || '{}');
    if(s.vocab && (s.vocab==='all' || s.vocab==='star' || (s.vocab===KT_ROUND && KT_NOS.length) || vocabRounds().includes(s.vocab))) vocabSet = s.vocab;
    if(s.practice && (s.practice==='all' || practiceRounds().includes(s.practice))) practiceSet = s.practice;
  }catch(e){}
}

const BACK_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>';
const CHEV_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg>';

function setCardHtml(o){
  // keep "Chapter 6, part 2" / "p.57 l.17〜58" each on one line when the subtitle wraps
  const sub = o.sub ? o.sub.split('・').map(t => `<span class="nw">${t}</span>`).join('・') : '';
  return `<button class="setCard ${o.all?'allSet':''} ${o.cls||''}" data-set="${o.key}">
    <span class="setBadge">${o.badge}</span>
    <span class="setMain">
      <span class="setName">${o.name}</span>
      ${sub ? `<span class="setSub">${sub}</span>` : ''}
      ${o.extra || ''}
    </span>
    <span class="setChev">${CHEV_ICON}</span>
  </button>`;
}

// ---- vocab sets ----
function renderVocabSetList(){
  const area = document.getElementById('vocabSetList');
  if(VOCAB.length===0){ area.innerHTML = `<div class="card empty">まだ単語が登録されていません。</div>`; return; }
  const rounds = vocabRounds().slice().reverse();   // newest class first
  const cardFor = (key)=>{
    const idxs = VOCAB.map((_,i)=>i).filter(i => key==='all' ? inAll(i) : VOCAB[i].round===key);
    const mastered = idxs.filter(i => (store.data.learn[i]||0) >= 2).length;
    const learning = idxs.filter(i => (store.data.learn[i]||0) === 1).length;
    const tests = store.data.testHistory.filter(h => h.round===key && !h.retake && (h.filter||'all')==='all');
    const best = tests.length ? Math.max(...tests.map(h=>h.pct)) : null;
    const pm = idxs.length ? mastered/idxs.length*100 : 0, pl = idxs.length ? learning/idxs.length*100 : 0;
    return setCardHtml({
      key, all: key==='all',
      badge: key==='all' ? '📚' : key===KT_ROUND ? '📝' : key.replace(/^第|回$/g,''),
      name: key==='all' ? 'すべての単語' : key===KT_ROUND ? '今までの小テスト' : key,
      sub: key==='all' ? '全部の回をまとめて総復習' : key===KT_ROUND ? ktSubtitle() : roundSubtitle(key, VOCAB),
      extra: `<span class="setStats"><span>単語 ${idxs.length}語</span><span>習得 ${Math.round(pm)}%</span>${best!==null ? `<span>テスト最高 ${best}%</span>` : ''}</span>
        <span class="learnBar mini"><span class="lbMastered" style="width:${pm}%"></span><span class="lbLearning" style="width:${pl}%"></span></span>`,
    });
  };
  const ns = starCount();
  const starCard = setCardHtml({
    key: 'star', cls: 'starSet', badge: '⭐️', name: '⭐️をつけた単語',
    sub: ns ? '全部の回の⭐️をまとめて復習' : '単語の☆をタップすると、ここに集まります',
    extra: `<span class="setStats"><span>単語 ${ns}語</span></span>`,
  });
  area.innerHTML = `
    <div class="setListHead"><div class="setListTitle">学習するセットを選んでください</div><div class="progress" style="margin:0">選んだセットの単語だけで、カード・学習・テスト・マッチができます</div></div>
    ${starCard}
    ${KT_NOS.length ? cardFor(KT_ROUND) : ''}
    ${rounds.map(cardFor).join('')}
    ${rounds.length ? `<div class="setDivider">まとめて復習</div>` : ''}
    ${cardFor('all')}`;
  area.querySelectorAll('.setCard').forEach(b => b.onclick = ()=> enterVocabSet(b.dataset.set));
}

function showVocabSetView(){
  const inSet = !!vocabSet;
  document.getElementById('vocabSetList').style.display = inSet ? 'none' : '';
  document.getElementById('vocabSetView').style.display = inSet ? '' : 'none';
  document.getElementById('ktNo').style.display = vocabSet===KT_ROUND ? '' : 'none';
  if(!inSet){ renderVocabSetList(); return; }
  if(vocabSet===KT_ROUND){
    document.getElementById('vocabSetName').textContent = '今までの小テスト';
    document.getElementById('vocabSetSub').textContent = `${ktSubtitle()}・${VOCAB.filter(v=>v.round===KT_ROUND).length}語`;
    return;
  }
  if(vocabSet==='star'){
    document.getElementById('vocabSetName').textContent = '⭐️をつけた単語';
    document.getElementById('vocabSetSub').textContent = `全部の回・${starCount()}語`;
    return;
  }
  document.getElementById('vocabSetName').textContent = vocabSet==='all' ? 'すべての単語' : vocabSet;
  const n = VOCAB.filter(v => vocabSet==='all' ? v.round!==KT_ROUND : v.round===vocabSet).length;
  document.getElementById('vocabSetSub').textContent = (vocabSet==='all' ? '全部の回' : roundSubtitle(vocabSet, VOCAB)) + `・${n}語`;
}

function enterVocabSet(key, mode){
  vocabSet = key; saveSets();
  ktNo = 'all'; document.getElementById('ktNo').value = 'all';   // 小テストの回の絞り込みは入るたびに戻す
  hideSheet();
  const sel = document.getElementById('vocabRound');
  sel.value = key==='star' ? 'all' : key;   // the ⭐️ set spans every class
  if(sel.onchange) sel.onchange({target: sel});   // resets learn/test sessions and rebuilds orders
  showVocabSetView();
  const t = document.querySelector(`#vocabSubtabs .subtab[data-vmode="${mode || vocabMode}"]`);
  if(t) t.click(); else renderVocabRoot();
  window.scrollTo({top:0});
}

function exitVocabSet(){
  vocabSet = null; saveSets();
  setExamMode(false);
  hideSheet();
  if(matchTimerHandle){ clearInterval(matchTimerHandle); matchTimerHandle = null; }
  showVocabSetView();
  window.scrollTo({top:0});
}

// ---- practice sets ----
function practiceItemsIn(key){
  const f = it => key==='all' || it.round===key;
  return {u: UNDERLINE.filter(f).length, q: QUIZ.filter(f).length + COMPREHENSION.filter(f).length, g: GRAMMAR.filter(f).length, k: KOTEST.filter(f).length};
}

function renderPracticeSetList(){
  const area = document.getElementById('practiceSetList');
  const all = practiceItemsIn('all');
  if(all.u + all.q + all.g + all.k === 0){ area.innerHTML = `<div class="card empty">まだ問題が登録されていません。</div>`; return; }
  const rounds = practiceRounds().slice().reverse();
  const cardFor = (key)=>{
    const c = practiceItemsIn(key);
    const chip = (label, n) => `<span class="${n?'':'zero'}">${label} ${n}</span>`;
    return setCardHtml({
      key, all: key==='all',
      badge: key==='all' ? '📚' : key.replace(/^第|回$/g,''),
      name: key==='all' ? 'すべての問題' : key,
      sub: key==='all' ? '全部の回をまとめて総復習' : roundSubtitle(key, [].concat(UNDERLINE, QUIZ, COMPREHENSION, GRAMMAR, KOTEST)),
      extra: `<span class="setStats">${chip('下線部訳', c.u)}${chip('読解', c.q)}${chip('文法', c.g)}${chip('小テスト', c.k)}</span>`,
    });
  };
  area.innerHTML = `
    <div class="setListHead"><div class="setListTitle">練習するセットを選んでください</div><div class="progress" style="margin:0">選んだセットの問題だけで、下線部訳・読解クイズ・文法・小テストを練習できます</div></div>
    ${rounds.map(cardFor).join('')}
    ${rounds.length ? `<div class="setDivider">まとめて復習</div>` : ''}
    ${cardFor('all')}`;
  area.querySelectorAll('.setCard').forEach(b => b.onclick = ()=> enterPracticeSet(b.dataset.set));
}

function rebuildPractice(){
  buildUnderlineOrder(); renderUnderline();
  buildQuizOrder(); buildCompOrder(); renderQuizRoot();
  buildGrammarOrder(); renderGrammar();
  buildKotestOrder(); renderKotest();
}

function enterPracticeSet(key, tab){
  practiceSet = key; practiceRound = key; saveSets();
  rebuildPractice();
  goTo('practice', tab);
}

function exitPracticeSet(){
  practiceSet = null; practiceRound = 'all'; saveSets();
  goTo('practice');
}

function showPracticeView(){
  const inSet = !!practiceSet;
  document.getElementById('practiceSetBar').style.display = inSet ? '' : 'none';
  document.getElementById('practiceSeg').style.display = inSet ? '' : 'none';
  if(!inSet){ showPanel('practiceSets'); renderPracticeSetList(); return; }
  document.getElementById('practiceSetName').textContent = practiceSet==='all' ? 'すべての問題' : practiceSet;
  const c = practiceItemsIn(practiceSet);
  document.getElementById('practiceSetSub').textContent = (practiceSet==='all' ? '全部の回' : roundSubtitle(practiceSet, [].concat(UNDERLINE, QUIZ, COMPREHENSION, GRAMMAR, KOTEST))) + `・${c.u+c.q+c.g+c.k}問`;
  document.querySelectorAll('#practiceSeg button').forEach(b=>b.classList.toggle('on', b.dataset.p===currentPractice));
  showPanel(currentPractice);
}

document.getElementById('vocabBack').onclick = exitVocabSet;
document.getElementById('practiceBack').onclick = exitPracticeSet;



// ---- pretty pill dropdowns (replace the native filter <select>s) ----
function prettySelect(sel, icon){
  if(!sel || sel._prettyRefresh) return;
  const wrap = document.createElement('div'); wrap.className = 'psel';
  const btn = document.createElement('button'); btn.type = 'button'; btn.className = 'pselBtn';
  const menu = document.createElement('div'); menu.className = 'pselMenu'; menu.setAttribute('role','listbox');
  sel.parentNode.insertBefore(wrap, sel);
  wrap.append(btn, menu, sel);
  sel.classList.add('pselNative');
  const refresh = ()=>{
    const o = sel.options[sel.selectedIndex];
    btn.innerHTML = `<span class="pselIcon">${icon}</span><span class="pselLbl">${o ? escapeHtml(o.text) : ''}</span><svg class="pselChev" viewBox="0 0 12 12"><path d="M3 4.5l3 3 3-3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
    wrap.style.display = sel.style.display === 'none' ? 'none' : '';
  };
  const outside = (e)=>{ if(!wrap.contains(e.target)) close(); };
  const onKey = (e)=>{ if(e.key === 'Escape'){ close(); btn.focus(); } };
  function close(){
    wrap.classList.remove('open');
    document.removeEventListener('pointerdown', outside, true);
    document.removeEventListener('keydown', onKey);
  }
  btn.onclick = ()=>{
    if(wrap.classList.contains('open')) return close();
    document.querySelectorAll('.psel.open').forEach(w => w._close && w._close());
    menu.innerHTML = [...sel.options].map((o,i)=>`<button type="button" role="option" class="pselOpt ${i===sel.selectedIndex?'on':''}" data-i="${i}">${escapeHtml(o.text)}</button>`).join('');
    menu.querySelectorAll('.pselOpt').forEach(b => b.onclick = ()=>{
      sel.selectedIndex = Number(b.dataset.i);
      close(); refresh();
      if(sel.onchange) sel.onchange({target: sel});
    });
    wrap.classList.add('open');
    wrap.classList.remove('alignRight');
    const r = menu.getBoundingClientRect();
    if(r.right > window.innerWidth - 8) wrap.classList.add('alignRight');
    document.addEventListener('pointerdown', outside, true);
    document.addEventListener('keydown', onKey);
    const on = menu.querySelector('.pselOpt.on'); if(on) on.focus();
  };
  wrap._close = close;
  new MutationObserver(refresh).observe(sel, {childList:true, subtree:true, characterData:true, attributes:true, attributeFilter:['style']});
  sel._prettyRefresh = refresh;
  refresh();
}

// ---- theme colors ----
const THEMES = [{"k": "brown", "label": "ブラウン", "color": "#8a5a3b", "dark": "#66401f"}, {"k": "pink", "label": "ピンク", "color": "#d9577f", "dark": "#ad3a60"}, {"k": "blue", "label": "ブルー", "color": "#3b7dd8", "dark": "#285ea9"}, {"k": "mint", "label": "ミント", "color": "#2f9e7a", "dark": "#1f7658"}, {"k": "purple", "label": "パープル", "color": "#8a5cd1", "dark": "#6a40ab"}, {"k": "orange", "label": "オレンジ", "color": "#e2742a", "dark": "#b3561a"}];
const LION_SVG = "<svg viewBox=\"0 0 64 64\" xmlns=\"http://www.w3.org/2000/svg\" aria-hidden=\"true\"><g fill=\"var(--accent-dark)\"><circle cx=\"53.0\" cy=\"33.0\" r=\"9\"/><circle cx=\"50.2\" cy=\"43.5\" r=\"9\"/><circle cx=\"42.5\" cy=\"51.2\" r=\"9\"/><circle cx=\"32.0\" cy=\"54.0\" r=\"9\"/><circle cx=\"21.5\" cy=\"51.2\" r=\"9\"/><circle cx=\"13.8\" cy=\"43.5\" r=\"9\"/><circle cx=\"11.0\" cy=\"33.0\" r=\"9\"/><circle cx=\"13.8\" cy=\"22.5\" r=\"9\"/><circle cx=\"21.5\" cy=\"14.8\" r=\"9\"/><circle cx=\"32.0\" cy=\"12.0\" r=\"9\"/><circle cx=\"42.5\" cy=\"14.8\" r=\"9\"/><circle cx=\"50.2\" cy=\"22.5\" r=\"9\"/></g><g fill=\"var(--accent)\"><circle cx=\"48.4\" cy=\"37.4\" r=\"7\"/><circle cx=\"44.0\" cy=\"45.0\" r=\"7\"/><circle cx=\"36.4\" cy=\"49.4\" r=\"7\"/><circle cx=\"27.6\" cy=\"49.4\" r=\"7\"/><circle cx=\"20.0\" cy=\"45.0\" r=\"7\"/><circle cx=\"15.6\" cy=\"37.4\" r=\"7\"/><circle cx=\"15.6\" cy=\"28.6\" r=\"7\"/><circle cx=\"20.0\" cy=\"21.0\" r=\"7\"/><circle cx=\"27.6\" cy=\"16.6\" r=\"7\"/><circle cx=\"36.4\" cy=\"16.6\" r=\"7\"/><circle cx=\"44.0\" cy=\"21.0\" r=\"7\"/><circle cx=\"48.4\" cy=\"28.6\" r=\"7\"/><circle cx=\"32\" cy=\"33\" r=\"19\"/></g><circle cx=\"19.5\" cy=\"21.5\" r=\"5.5\" fill=\"#ffd9a3\"/><circle cx=\"19.5\" cy=\"21.5\" r=\"2.8\" fill=\"#f2a877\"/><circle cx=\"44.5\" cy=\"21.5\" r=\"5.5\" fill=\"#ffd9a3\"/><circle cx=\"44.5\" cy=\"21.5\" r=\"2.8\" fill=\"#f2a877\"/><ellipse cx=\"32\" cy=\"35\" rx=\"15.5\" ry=\"14.5\" fill=\"#ffe3b8\"/><ellipse cx=\"25.5\" cy=\"32\" rx=\"2.3\" ry=\"2.9\" fill=\"#3a2718\"/><circle cx=\"26.3\" cy=\"31\" r=\"0.9\" fill=\"#fff\"/><ellipse cx=\"38.5\" cy=\"32\" rx=\"2.3\" ry=\"2.9\" fill=\"#3a2718\"/><circle cx=\"39.3\" cy=\"31\" r=\"0.9\" fill=\"#fff\"/><ellipse cx=\"21.5\" cy=\"38.5\" rx=\"3\" ry=\"2\" fill=\"#ff8fa3\" opacity=\".55\"/><ellipse cx=\"42.5\" cy=\"38.5\" rx=\"3\" ry=\"2\" fill=\"#ff8fa3\" opacity=\".55\"/><ellipse cx=\"32\" cy=\"40.5\" rx=\"6.5\" ry=\"5\" fill=\"#fff4e2\"/><path d=\"M29.2 36.8h5.6c.8 0 1.2.9.7 1.5l-2.8 2.6a1 1 0 0 1-1.4 0l-2.8-2.6c-.5-.6-.1-1.5.7-1.5z\" fill=\"#6b3a26\"/><path d=\"M32 40.6v1.6M32 42.2c-.9 1.6-2.9 1.9-4 .6M32 42.2c.9 1.6 2.9 1.9 4 .6\" fill=\"none\" stroke=\"#6b3a26\" stroke-width=\"1.2\" stroke-linecap=\"round\"/></svg>";
function applyTheme(k){
  const t = THEMES.find(x=>x.k===k) || THEMES[0];
  if(t.k === 'brown') document.documentElement.removeAttribute('data-theme');
  else document.documentElement.setAttribute('data-theme', t.k);
  try{ localStorage.setItem('narnia-theme', t.k); }catch(e){}
  const meta = document.querySelector('meta[name="theme-color"]');
  if(meta) meta.setAttribute('content', t.color);
  const fav = LION_SVG.replace(/var\(--accent-dark\)/g, t.dark).replace(/var\(--accent\)/g, t.color);
  const link = document.getElementById('favicon');
  if(link) link.href = 'data:image/svg+xml,' + encodeURIComponent(fav);
  document.querySelectorAll('.swatch').forEach(b => b.classList.toggle('on', b.dataset.k === t.k));
}
function currentTheme(){ return document.documentElement.getAttribute('data-theme') || 'brown'; }
(function initThemePicker(){
  const pop = document.getElementById('themePop');
  document.getElementById('swatches').innerHTML = THEMES.map(t=>`<button class="swatch" data-k="${t.k}"><i style="background:${t.color}"></i>${t.label}</button>`).join('');
  document.querySelectorAll('.swatch').forEach(b => b.onclick = ()=>{ applyTheme(b.dataset.k); pop.classList.remove('open'); });
  const outside = (e)=>{ if(!pop.parentNode.contains(e.target)){ pop.classList.remove('open'); document.removeEventListener('pointerdown', outside, true); } };
  document.getElementById('themeBtn').onclick = ()=>{
    const open = !pop.classList.contains('open');
    pop.classList.toggle('open', open);
    if(open) document.addEventListener('pointerdown', outside, true);
  };
  applyTheme(currentTheme());
})();

[['ktNo','📝'], ['vocabFilter','✨']]
  .forEach(([id, icon]) => prettySelect(document.getElementById(id), icon));

(async function init(){
  await store.load();
  if(syncStarGroups()) store.save(true);
  showUpdateNotice();
  try{
    if(sessionStorage.getItem('narnia-restored')){
      sessionStorage.removeItem('narnia-restored');
      showToast('✅', 'バックアップから復元しました', ['学習記録をバックアップの内容に戻しました']);
    }
  }catch(e){}
  updateStats();
  restoreSets();
  practiceRound = practiceSet || 'all';
  if(vocabSet){
    const sel = document.getElementById('vocabRound');
    sel.value = vocabSet==='star' ? 'all' : vocabSet;
    if(sel.onchange) sel.onchange({target: sel});
  }
  goTo('home');
  warmUpRanking();
  buildVocabOrder(); renderVocabRoot();
  buildUnderlineOrder(); renderUnderline();
  buildQuizOrder(); buildCompOrder(); renderQuiz();
  buildGrammarOrder(); renderGrammar();
  buildKotestOrder(); renderKotest();
})();

})();
</script>
</body>
</html>
"""

if __name__ == '__main__':
    main()
