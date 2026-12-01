#!/usr/bin/env python3
"""
Level 0 (練習) - Issue C のテストスクリプト
問題: 施設一覧ページで「3号館」のボタンを押すと施設が1件も表示されない
期待: 「3号館」のボタンを押すと、3号館にある施設だけが表示されること
"""

import sys
from playwright.sync_api import sync_playwright


def get_visible_spot_areas(page):
    """
    表示されている施設の「場所」（.spot-area の文字）を一覧で返す
    """
    return page.evaluate('''() => {
        const items = document.querySelectorAll('.spot-item');
        return Array.from(items).filter(item => {
            const style = window.getComputedStyle(item);
            return style.display !== 'none';
        }).map(item => {
            const area = item.querySelector('.spot-area');
            return area ? area.textContent.trim() : '';
        });
    }''')


def test_area_filter_bldg3():
    """
    spots.htmlの棟フィルターで、押したボタンの棟の施設だけが表示されるかをチェック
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

            # 「2号館」は、3号館の施設が混ざっていないことを確かめるために押す
            test_sequence = [
                "3号館",
                "2号館"
            ]

            all_valid = True

            for button_text in test_sequence:
                button = page.locator('.area-btn', has_text=button_text)
                if button.count() == 0:
                    print(f"❌ エラー: 「{button_text}」のボタンが見つかりません")
                    browser.close()
                    return False

                button.click()
                page.wait_for_timeout(500)  # クリック後の処理を待つ

                visible_areas = get_visible_spot_areas(page)

                print(f"\n「{button_text}」クリック後:")
                print(f"  表示されている施設: {len(visible_areas)}件")

                if len(visible_areas) == 0:
                    print(f"  ❌ 施設が1件も表示されていません")
                    all_valid = False
                    continue

                wrong_areas = [area for area in visible_areas if button_text not in area]
                if wrong_areas:
                    print(f"  ❌ {button_text}ではない施設が表示されています")
                    for area in wrong_areas:
                        print(f"    - {area}")
                    all_valid = False
                else:
                    print(f"  ✅ すべて{button_text}の施設です")

            browser.close()

            if all_valid:
                print("\n✅ 合格: 棟フィルターで、押したボタンの棟の施設だけが表示されています")
                return True
            else:
                print("\n❌ 不合格: 棟フィルターの表示に問題があります。Issue Cの「どうあるべきか」を確認してください。")
                return False

        except Exception as e:
            print(f"❌ エラー: テスト実行中にエラーが発生しました: {e}")
            browser.close()
            return False


def main():
    print("=" * 60)
    print("Level 0 (練習) - Issue C: 棟フィルターの表示チェック")
    print("=" * 60)
    print("※ このテストを実行する前に、ポート3001でアプリケーションが起動している必要があります")
    print("=" * 60)

    result = test_area_filter_bldg3()

    print("=" * 60)
    if result:
        print("🎉 テスト合格！")
        sys.exit(0)
    else:
        print("💔 テスト不合格")
        sys.exit(1)


if __name__ == "__main__":
    main()
