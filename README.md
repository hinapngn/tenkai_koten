# 展開でえらぶ古典

「復讐」「身分や立場を超えた恋」など、好きな物語の展開から、青空文庫で読める古典を選ぶWebページ。

https://tenkai-koten.vercel.app

![展開でえらぶ古典](public/og.png)

## できること

- 日替わりで1冊を紹介する
- 43の展開から本を選ぶ。結末が分かる展開は分けて表示する
- 73冊を題名、著者名、読む時間で絞り込む
- 気になる本を「読みたい」に入れる（ブラウザに保存）

## 作り

- HTML、CSS、JavaScriptだけの1ページ。フレームワークは使っていない
- 絵はすべてSVG。Pythonで座標を書いて組み立てている（`src/art*.py`）
- 本のデータ、あらすじ、引用文は別々のファイルに分け、`src/build.py` で1つのHTMLにまとめる
- 引用文は、青空文庫の本文と一字ずつ照合している

## ファイル

| 場所 | 中身 |
|---|---|
| `public/` | 公開しているページ |
| `src/page.html` | 画面と処理 |
| `src/books*.txt`、`old.html` | 本のデータ |
| `src/lines.txt`、`quotes.txt` | あらすじ、引用文 |
| `art/` | 最初に描いた絵のSVG |

## 組み立て

```sh
cd src
python3 build.py && python3 site.py
```
