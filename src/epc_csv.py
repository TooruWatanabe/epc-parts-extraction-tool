import re
import sys
import pandas as pd
from pathlib import Path
from playwright.sync_api import sync_playwright

URL = "https://example-parts-catalog.com/epc/"
EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PART_NO_PATTERN = r"\d-\d{5}-\d{3}-\d"


def app_dir():
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).parent


BASE_DIR = app_dir()
CSV_FILE = BASE_DIR / "parts_list.csv"
OUTPUT_FILE = BASE_DIR / "parts_list_result.csv"


def login(page, user, password):
    page.goto(URL)
    page.wait_for_timeout(3000)
    page.get_by_placeholder("ユーザー名").fill(user)
    page.get_by_placeholder("パスワード").fill(password)
    page.get_by_placeholder("パスワード").press("Enter")
    page.wait_for_timeout(5000)


def search_vin(page, vin):
    page.get_by_placeholder("車台番号を入力").fill("")
    page.get_by_placeholder("車台番号を入力").fill(vin)
    page.wait_for_timeout(1000)
    page.locator('button[title="車台番号検索を実行する"]').click()
    page.wait_for_timeout(8000)


def close_search_result_panel(page):
    close_btn = page.locator('button[title="閉じる"]')
    if close_btn.count() > 0:
        close_btn.nth(0).click()
        page.wait_for_timeout(1000)
        print("  -> 検索結果なし画面を閉じました")


def search_fig_and_get_part_no(page, fig):
    fig_box = page.get_by_placeholder("FIG、FIGKEY、部品名称または番号")
    fig_box.fill("")
    fig_box.fill(fig)
    page.wait_for_timeout(1000)

    page.locator('button[title="検索を実行する"]').click()
    page.wait_for_timeout(5000)

    selected_rows = page.locator(".ag-row-selected")

    if selected_rows.count() == 0:
        print("  -> 選択行なし")
        close_search_result_panel(page)
        return ""

    selected_text = selected_rows.nth(0).inner_text()
    match = re.search(PART_NO_PATTERN, selected_text)

    if match:
        return match.group()

    print("  -> 品番パターン未検出")
    return ""


def main():
    print("EPC CSV PART_NO抽出ツール")
    print("--------------------------")

    user = input("ユーザー名を入力してください: ")
    password = input("パスワードを入力してください: ")

    if not CSV_FILE.exists():
        print(f"CSVが見つかりません: {CSV_FILE}")
        input("Enterで終了")
        return

    df = pd.read_csv(CSV_FILE, dtype=str).fillna("")

    if "PART_NO" not in df.columns:
        df["PART_NO"] = ""
    if "STATUS" not in df.columns:
        df["STATUS"] = ""

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=EDGE_PATH, headless=False)
        page = browser.new_page()

        login(page, user, password)

        current_vin = ""

        for idx, row in df.iterrows():
            vin = row["VIN"].strip()
            fig = row["FIG"].strip()

            print(f"処理中: VIN={vin} FIG={fig}")

            try:
                if vin != current_vin:
                    search_vin(page, vin)
                    current_vin = vin

                part_no = search_fig_and_get_part_no(page, fig)

                if part_no:
                    df.at[idx, "PART_NO"] = part_no
                    df.at[idx, "STATUS"] = "OK"
                    print(f"  -> PART_NO={part_no}")
                else:
                    df.at[idx, "PART_NO"] = ""
                    df.at[idx, "STATUS"] = "NOT_FOUND"

            except Exception as e:
                print(f"エラー: VIN={vin} FIG={fig}")
                print(e)
                df.at[idx, "PART_NO"] = ""
                df.at[idx, "STATUS"] = "ERROR"

                try:
                    close_search_result_panel(page)
                except Exception:
                    pass

        browser.close()

    df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")

    print("")
    print("完了")
    print(f"保存先: {OUTPUT_FILE}")
    input("Enterで終了")


if __name__ == "__main__":
    main()