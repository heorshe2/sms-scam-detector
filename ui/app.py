# 詐騙簡訊偵測系統 - GUI

import tkinter as tk
from tkinter import messagebox

from modules.detection import clean_message
from modules.recognition import recognize_message
from modules.alert import generate_alert


# 貼上剪貼簿內容
def paste_sms(event=None):
    try:
        clipboard_text = root.clipboard_get()

        # 如果有選取文字，先刪除選取的部分
        if input_text.tag_ranges("sel"):
            input_text.delete("sel.first", "sel.last")

        # 將剪貼簿文字插入輸入框
        input_text.insert(tk.INSERT, clipboard_text)
        input_text.focus_set()

    except tk.TclError:
        messagebox.showwarning(
            "貼上失敗",
            "剪貼簿沒有可貼上的文字，或目前無法讀取剪貼簿。"
        )

    return "break"


# 複製文字
def copy_sms(event=None):
    if input_text.tag_ranges("sel"):
        selected_text = input_text.get("sel.first", "sel.last")
        root.clipboard_clear()
        root.clipboard_append(selected_text)

    return "break"


# 剪下文字
def cut_sms(event=None):
    if input_text.tag_ranges("sel"):
        copy_sms()
        input_text.delete("sel.first", "sel.last")

    return "break"


# 全選文字
def select_all(event=None):
    input_text.tag_add("sel", "1.0", "end-1c")
    input_text.focus_set()

    return "break"


# 顯示滑鼠右鍵選單
def show_context_menu(event):
    input_text.focus_set()

    try:
        context_menu.tk_popup(event.x_root, event.y_root)
    finally:
        context_menu.grab_release()

    return "break"


# 偵測簡訊
def detect_sms():
    raw_message = input_text.get("1.0", "end-1c")
    message = clean_message(raw_message)

    # 檢查空白輸入
    if not message:
        messagebox.showwarning("提醒", "請輸入簡訊內容。")
        return

    # 辨識關鍵字
    try:
        matched_keywords = recognize_message(message)
    except Exception as error:
        messagebox.showerror("關鍵字讀取錯誤", str(error))
        return

    # 判定風險
    result = generate_alert(matched_keywords)

    # 設定風險顏色
    colors = {
        "高風險": "#DC2626",
        "中風險": "#D97706",
        "低風險": "#16A34A"
    }

    # 更新風險等級
    risk_label.config(
        text=result["risk"],
        fg=colors[result["risk"]]
    )

    # 更新命中數量
    count_label.config(
        text=f"命中數量：{result['count']} 個"
    )

    # 更新命中關鍵字
    keywords = "、".join(result["matched_keywords"])

    keywords_label.config(
        text=f"命中關鍵字：{keywords or '無'}"
    )

    # 更新警示訊息
    alert_label.config(
        text=result["message"],
        fg=colors[result["risk"]]
    )


# 清除簡訊與偵測結果
def clear_sms():
    input_text.delete("1.0", tk.END)

    risk_label.config(
        text="尚未偵測",
        fg="gray"
    )

    count_label.config(
        text="命中數量：—"
    )

    keywords_label.config(
        text="命中關鍵字：—"
    )

    alert_label.config(
        text="",
        fg="black"
    )

    input_text.focus_set()


# 建立主視窗
root = tk.Tk()
root.title("SMS Scam Detector")
root.geometry("650x600")
root.minsize(650, 600)


# 標題
tk.Label(
    root,
    text="詐騙簡訊偵測系統",
    font=("Arial", 24, "bold")
).pack(pady=(20, 5))

tk.Label(
    root,
    text="SMS Scam Detector",
    font=("Arial", 12)
).pack(pady=(0, 15))


# 簡訊輸入區
tk.Label(
    root,
    text="請輸入收到的簡訊：",
    font=("Arial", 14)
).pack(anchor="w", padx=30)

input_text = tk.Text(
    root,
    height=6,
    font=("Arial", 14),
    wrap="word",
    undo=True
)

input_text.pack(
    fill="x",
    padx=30,
    pady=10
)


# 綁定剪貼簿貼上事件
input_text.bind("<<Paste>>", paste_sms)
input_text.bind("<Control-v>", paste_sms)
input_text.bind("<Control-c>", copy_sms)
input_text.bind("<Control-x>", cut_sms)
input_text.bind("<Control-a>", select_all)

# 判斷是否為 macOS
if root.tk.call("tk", "windowingsystem") == "aqua":
    input_text.bind("<Command-v>", paste_sms)
    input_text.bind("<Command-c>", copy_sms)
    input_text.bind("<Command-x>", cut_sms)
    input_text.bind("<Command-a>", select_all)


# 建立滑鼠右鍵選單
context_menu = tk.Menu(root, tearoff=0)

context_menu.add_command(
    label="剪下",
    command=cut_sms
)

context_menu.add_command(
    label="複製",
    command=copy_sms
)

context_menu.add_command(
    label="貼上",
    command=paste_sms
)

context_menu.add_separator()

context_menu.add_command(
    label="全選",
    command=select_all
)

input_text.bind("<Button-3>", show_context_menu)

# 支援 macOS 右鍵與 Control + 點擊
if root.tk.call("tk", "windowingsystem") == "aqua":
    input_text.bind("<Button-2>", show_context_menu)
    input_text.bind("<Control-Button-1>", show_context_menu)


# 操作提示
tk.Label(
    root,
    text="可使用 Command + V、Ctrl + V 或貼上簡訊按鈕",
    font=("Arial", 11),
    fg="gray"
).pack(pady=(0, 5))


# 按鈕區
button_frame = tk.Frame(root)
button_frame.pack(pady=10)


# 貼上簡訊按鈕
tk.Button(
    button_frame,
    text="貼上簡訊",
    font=("Arial", 14),
    width=10,
    command=paste_sms
).pack(side="left", padx=5)


# 偵測簡訊按鈕
tk.Button(
    button_frame,
    text="偵測簡訊",
    font=("Arial", 14),
    width=10,
    command=detect_sms
).pack(side="left", padx=5)


# 清除內容按鈕
tk.Button(
    button_frame,
    text="清除內容",
    font=("Arial", 14),
    width=10,
    command=clear_sms
).pack(side="left", padx=5)


# 結果顯示區
tk.Label(
    root,
    text="偵測結果",
    font=("Arial", 16, "bold")
).pack(pady=(15, 5))


# 風險等級
risk_label = tk.Label(
    root,
    text="尚未偵測",
    font=("Arial", 28, "bold"),
    fg="gray"
)

risk_label.pack(pady=5)


# 命中數量
count_label = tk.Label(
    root,
    text="命中數量：—",
    font=("Arial", 14)
)

count_label.pack(pady=5)


# 命中關鍵字
keywords_label = tk.Label(
    root,
    text="命中關鍵字：—",
    font=("Arial", 14),
    wraplength=570
)

keywords_label.pack(pady=5)


# 警示訊息
alert_label = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    wraplength=570,
    justify="center"
)

alert_label.pack(pady=10)


# 自動將游標移至輸入框
root.after(100, input_text.focus_set)


# 啟動視窗
root.mainloop()