# Module 2：詐騙關鍵字辨識

from config.keywords import SCAM_KEYWORDS


def recognize_message(message):
    """比對簡訊文字，回傳命中的詐騙關鍵字。"""
    matched_keywords = []

    for keyword in SCAM_KEYWORDS:
        if keyword in message:
            matched_keywords.append(keyword)

    return matched_keywords


# 獨立測試
if __name__ == "__main__":
    message = input("請輸入測試簡訊：")
    matched = recognize_message(message)

    print("命中的關鍵字：", matched)
    print("命中的關鍵字數量：", len(matched))