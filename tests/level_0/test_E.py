#!/usr/bin/env python3
"""
Level 0 (練習) - Issue E のテストスクリプト
問題: 施設一覧ページで、口コミのある施設が「評価なし」と表示され、口コミのない施設に星の評価が表示されている
期待: 口コミのある施設には星の評価、口コミのない施設には「評価なし」が表示されること
"""

import sys
from playwright.sync_api import sync_playwright


def test_spot_rating_display():
    """
    spots.htmlの施設一覧で、口コミの数に合った評価の表示になっているかをチェック
    """
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        try:
            # spots.htmlにアクセス
            page.goto('http://localhost:3001/spots.html', wait_until='networkidle')

            if page.locator('.spot-item').count() == 0:
                print("❌ エラー: 施設が1件も読み込まれていません")
                browser.close()
                return False

            # 施設ごとの口コミの数をAPIから取得
            spots = page.evaluate('''async () => {
                const response = await fetch('/api/spots');
                return await response.json();
            }''')
            review_counts = {spot['spot_name']: spot['review_count'] for spot in spots}

            # 画面に表示されている施設名と評価の表示を取得
            displayed = page.evaluate('''() => {
                return Array.from(document.querySelectorAll('.spot-item')).map(item => {
                    const name = item.querySelector('h3 a');
                    const rating = item.querySelector('.spot-rating');
                    return {
                        name: name ? name.textContent.trim() : '',
                        rating: rating ? rating.textContent.trim() : ''
                    };
                });
            }''')

            all_valid = True
            checked_with_reviews = 0
            checked_without_reviews = 0

            for item in displayed:
                if item['name'] not in review_counts:
                    continue

                review_count = review_counts[item['name']]
                shows_no_rating = '評価なし' in item['rating']

                if review_count > 0:
                    checked_with_reviews += 1
                    if shows_no_rating:
                        print(f"  ❌ {item['name']}: 口コミが{review_count}件あるのに「{item['rating']}」と表示されています")
                        all_valid = False
                else:
                    checked_without_reviews += 1
                    if not shows_no_rating:
                        print(f"  ❌ {item['name']}: 口コミが0件なのに「{item['rating']}」と表示されています")
                        all_valid = False

            browser.close()

            print(f"口コミのある施設: {checked_with_reviews}件、口コミのない施設: {checked_without_reviews}件を確認しました")

            if checked_with_reviews == 0:
                print("❌ エラー: 口コミのある施設を確認できませんでした")
                return False

            if all_valid:
                print("✅ 合格: 口コミの数に合った評価が表示されています")
                return True
            else:
                print("❌ 不合格: 評価の表示に問題があります。Issue Eの「どうあるべきか」を確認してください。")
                return False

        except Exception as e:
            print(f"❌ エラー: テスト実行中にエラーが発生しました: {e}")
            browser.close()
            return False


def main():
    print("=" * 60)
    print("Level 0 (練習) - Issue E: 施設一覧の評価の表示チェック")
    print("=" * 60)
    print("※ このテストを実行する前に、ポート3001でアプリケーションが起動している必要があります")
    print("=" * 60)

    result = test_spot_rating_display()

    print("=" * 60)
    if result:
        print("🎉 テスト合格！")
        sys.exit(0)
    else:
        print("💔 テスト不合格")
        sys.exit(1)


if __name__ == "__main__":
    main()
