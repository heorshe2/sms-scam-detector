# 詐騙簡訊偵測系統 - 主程式

from modules.detection import get_message
from modules.recognition import recognize_message
from modules.alert import generate_alert


def main():
    print("=" * 40)
    print("       詐騙簡訊偵測系統")
    print("=" * 40)

    # Module 1：取得並整理簡訊
    message = get_message()

    if not message:
        print("請勿輸入空白簡訊。")
        return

    # Module 2：辨識詐騙關鍵字
    matched_keywords = recognize_message(message)

    # Module 3：產生風險判定與警示
    result = generate_alert(matched_keywords)

    # 顯示偵測結果
    print("\n" + "=" * 40)
    print("偵測結果")
    print("=" * 40)

    print("簡訊內容：", message)
    print("風險等級：", result["risk"])
    print("命中數量：", result["count"])

    if result["matched_keywords"]:
        print("命中關鍵字：", "、".join(result["matched_keywords"]))
    else:
        print("命中關鍵字：無")

    print("警示訊息：", result["message"])
    print("=" * 40)


if __name__ == "__main__":
    main()