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
施設一覧ページで、評価の表示が逆になっています。口コミのある施設（図書室など）に「評価なし」と表示され、口コミのない施設（駐輪場など）に「☆☆☆☆☆ 0.0 (0件)」と表示されています。

## どうあるべきか (To be):
 - 口コミのある施設には星と平均評価と口コミの件数が表示されるべきです。
 - 口コミのない施設には「評価なし」と表示されるべきです。

## 再現する手順 (Steps to reproduce the problem):
 1. Docker でアプリを起動し、ブラウザで `/spots.html` にアクセスする
 2. 施設の一覧で、施設名の下にある評価の表示を確認する
 3. 図書室に「評価なし」と表示されていることを確認
 4. 駐輪場に「☆☆☆☆☆ 0.0 (0件)」と表示されていることを確認

## その他の情報 (Other information):
**該当コード箇所:**
`frontend/spots.js` 109行目付近（`loadSpotsFromDatabase` 関数）

```javascript
// 星評価の表示を作成
const fullStars = Math.floor(spot.avg_rating);
// ...
const ratingText = spot.review_count === 0 ? `${starsHtml} ${spot.avg_rating.toFixed(1)} (${spot.review_count}件)` : '評価なし';
// ↑ 口コミが0件のときに、星の評価を表示している
```

**ヒント:**
- `条件 ? A : B` は、条件が正しいときに A、正しくないときに B を使う書き方です
- `spot.review_count` は、その施設の口コミの件数です。星の評価を表示するのは、口コミが1件以上あるときです
- 画面の右側の「人気ランキング」は別の処理です。この問題では直しません
- これは練習用の問題です。点数には入りません

**現在の画面:**
<img src="./images/E_1.png" />

**正しいデザイン:**
<img src="./images/E_2.png" />

---

## プルリクエスト (Pull Request):

修正が完了したら、プルリクエストを作成してください。

**必須ラベル:**
- `level_0/E`

**PRタイトル例:**
```
[Level 0-E] 問題の簡単な説明
```
