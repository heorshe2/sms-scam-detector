# Module 3：風險判定與警示

def assess_risk(matched_keywords):
    """根據命中的關鍵字數量判定風險等級。"""
    count = len(matched_keywords)

    if count >= 3:
        return "高風險"
    elif count >= 1:
        return "中風險"
    else:
        return "低風險"


def generate_alert(matched_keywords):
    """根據風險等級產生警示訊息。"""
    risk = assess_risk(matched_keywords)

    if risk == "高風險":
        message = "此簡訊可能涉及詐騙，請勿點擊連結或提供個人資料。"
    elif risk == "中風險":
        message = "此簡訊包含可疑用語，請提高警覺並確認來源。"
    else:
        message = "未發現可疑關鍵字，但仍須留意簡訊來源。"

    return {
        "risk": risk,
        "message": message,
        "matched_keywords": matched_keywords,
        "count": len(matched_keywords)
    }


# 獨立測試
if __name__ == "__main__":
    test_keywords = ["帳號異常", "重新驗證", "立即處理"]
    result = generate_alert(test_keywords)

    print("風險等級：", result["risk"])
    print("警示訊息：", result["message"])
    print("命中關鍵字：", result["matched_keywords"])
    print("命中數量：", result["count"])