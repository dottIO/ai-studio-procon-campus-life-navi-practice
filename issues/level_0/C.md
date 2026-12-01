<!--
**姿勢 Attitude**
- より**具体的**に、明示する。Explain the issue **concretely**.
- **否定的**な言葉を使わなくても説明はできる。Explain the issue without **negative** sentence.
- 情報に**URL**があるならば書く。Write **URL** which indicates the information.
- 説明するよりも、**図示する**。**Image** is better than text.
 -->

## 画面・API (Page or API):
/spots.html

## 問題の簡単な説明 (Explain the problem):
施設一覧ページの「棟から探す」で「3号館」ボタンをクリックすると、施設が1件も表示されません。3号館にある施設（図書室、ラーニングコモンズ）は、「2号館」ボタンをクリックしたときに表示されます。

## どうあるべきか (To be):
 - 「3号館」ボタンをクリックしたら、3号館にある施設（図書室、ラーニングコモンズ）だけが表示されるべきです。
 - 「2号館」ボタンをクリックしたら、2号館にある施設だけが表示されるべきです。

## 再現する手順 (Steps to reproduce the problem):
 1. Docker でアプリを起動し、ブラウザで `/spots.html` にアクセスする
 2. 「棟から探す」セクションで「3号館」ボタンをクリックする
 3. 施設が1件も表示されないことを確認
 4. 次に「2号館」ボタンをクリックする
 5. 場所が「3号館 2階」の図書室と、「3号館 1階」のラーニングコモンズが表示されていることを確認

## その他の情報 (Other information):
**該当コード箇所:**
`frontend/spots.js` 93行目付近（`loadSpotsFromDatabase` 関数）

```javascript
// 棟を判定（HTMLのボタンと一致するように）
let area = 'other';
if (spot.address.includes('1号館')) {
    area = 'bldg1';
} else if (spot.address.includes('2号館')) {
    area = 'bldg2';
} else if (spot.address.includes('3号館')) {
    area = 'bldg2'; // 3号館なのに、2号館のコードになっている
} else if (spot.address.includes('4号館') || spot.spot_name.includes('スタジオ')) {
    area = 'bldg4';
}
```

**ヒント:**
- 施設の場所（`spot.address`）の文字から、棟のコード（`bldg1`、`bldg2` など）を決めています
- ボタンをクリックすると、そのボタンの棟のコードと同じコードを持つ施設だけが表示されます。ボタンのコードは `frontend/spots.html` の `filterByArea('bldg3', this)` で確認できます
- これは練習用の問題です。点数には入りません

**現在の画面:**
<img src="./images/C_1.png" />

**正しいデザイン:**
<img src="./images/C_2.png" />

---

## プルリクエスト (Pull Request):

修正が完了したら、プルリクエストを作成してください。

**必須ラベル:**
- `level_0/C`

**PRタイトル例:**
```
[Level 0-C] 問題の簡単な説明
```
