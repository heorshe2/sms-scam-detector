# Module 1：簡訊文字取得與整理

def clean_message(message):
    """移除簡訊中多餘的空白與換行。"""
    return " ".join(message.split())


def get_message():
    """取得使用者輸入的簡訊文字。"""
    message = input("請輸入收到的簡訊：")
    return clean_message(message)


# 獨立測試
if __name__ == "__main__":
    message = get_message()
    print("整理後的簡訊：", message)