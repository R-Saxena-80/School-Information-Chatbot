# simple_school_chatbot_with_categories.py
# Simple School Info Chatbot for IDLE

import tkinter as tk

root = tk.Tk()
root.title("School Information Chatbot")
root.geometry("520x640")
root.config(bg="#E8F4FF")

# Chat display area
chat_window = tk.Text(root, bg="white", width=60, height=22, font=("Arial", 11))
chat_window.pack(pady=10)
chat_window.insert(tk.END, "🤖 School Bot: Hello! I’m your School Info Assistant.\nAsk me anything or click a category below.\n\n")

# Input entry
entry = tk.Entry(root, width=40, font=("Arial", 12))
entry.pack(pady=8)

# Simple response logic (kept inline and easy)
def send_message():
    user_msg = entry.get().strip()
    if user_msg == "":
        return
    chat_window.insert(tk.END, f"🧑 You: {user_msg}\n")
    msg = user_msg.lower()

    # very simple keyword-based responses
    if "hello" in msg or "hi" in msg:
        response = "Hello! How can I help you?"
    elif "holiday" in msg:
        response = "Next holiday: Diwali on 29 October."
    elif "exam" in msg:
        response = "Mid-term exams: 15–25 November."
    elif "admission" in msg:
        response = "Admissions: March. Contact office for form."
    elif "fee" in msg:
        response = "Fees: ₹2500/month (1–10), ₹3000/month (11–12)."
    elif "time" in msg or "timing" in msg:
        response = "Timings: 8:00 AM – 2:00 PM, Monday to Saturday."
    elif "principal" in msg:
        response = "Principal: Mrs. Anjali Sharma."
    elif "stream" in msg:
        response = "Streams: Science, Commerce, Humanities."
    elif "branch" in msg:
        response = "Branches: Green Valley, Downtown, Hill View."
    elif "bye" in msg:
        response = "Goodbye! Have a nice day!"
    else:
        response = "Sorry, I don't have that information yet. Try a category button."

    chat_window.insert(tk.END, f"🤖 Bot: {response}\n\n")
    entry.delete(0, tk.END)
    chat_window.yview(tk.END)

# Press Enter to send
def enter_key(event):
    send_message()

root.bind('<Return>', enter_key)

# Buttons row for quick categories (homepage)
btn_frame = tk.Frame(root, bg="#E8F4FF")
btn_frame.pack(pady=6)

# Helper to insert category text into chat (keeps it very simple)
def insert_category(title, text):
    chat_window.insert(tk.END, f"📂 {title}:\n{text}\n\n")
    chat_window.yview(tk.END)

# Category buttons (each uses a lambda calling insert_category)
tk.Button(btn_frame, text="🏫 Holidays & Events", width=18,
          command=lambda: insert_category("Holidays & Events",
            "• Diwali – 29 Oct\n• Annual Day – 10 Dec\n• Sports Day – 20 Jan")).grid(row=0, column=0, padx=6, pady=4)

tk.Button(btn_frame, text="🧾 Exam Calendar", width=18,
          command=lambda: insert_category("Exam Calendar",
            "• Mid-term: 15–25 Nov\n• Final: 10–25 Mar")).grid(row=0, column=1, padx=6, pady=4)

tk.Button(btn_frame, text="🎓 Admission Enquiry", width=18,
          command=lambda: insert_category("Admission Enquiry",
            "Admissions open in March. Visit school office for form and documents.")).grid(row=1, column=0, padx=6, pady=4)

tk.Button(btn_frame, text="💰 Fees Structure", width=18,
          command=lambda: insert_category("Fees Structure",
            "Class 1–10: ₹2500/month\nClass 11–12: ₹3000/month")).grid(row=1, column=1, padx=6, pady=4)

tk.Button(btn_frame, text="⏰ Timings & Classes", width=18,
          command=lambda: insert_category("Timings & Classes",
            "Timing: 8:00 AM – 2:00 PM\nClasses: Nursery to 12")).grid(row=2, column=0, padx=6, pady=4)

tk.Button(btn_frame, text="🔀 Streams & Branches", width=18,
          command=lambda: insert_category("Streams & Branches",
            "Streams: Science, Commerce, Humanities\nBranches: Green Valley, Downtown, Hill View")).grid(row=2, column=1, padx=6, pady=4)

# Send button
send_button = tk.Button(root, text="Send", bg="#2196F3", fg="white", font=("Arial", 12), width=12, command=send_message)
send_button.pack(pady=8)

# Small note for viva
chat_window.insert(tk.END, "💡 Tip: Use category buttons to quickly demonstrate features in viva.\n\n")

root.mainloop()# simple_school_chatbot_with_categories.py
# Simple School Info Chatbot for IDLE

import tkinter as tk

root = tk.Tk()
root.title("School Information Chatbot")
root.geometry("520x640")
root.config(bg="#E8F4FF")

# Chat display area
chat_window = tk.Text(root, bg="white", width=60, height=22, font=("Arial", 11))
chat_window.pack(pady=10)
chat_window.insert(tk.END, "🤖 School Bot: Hello! I’m your School Info Assistant.\nAsk me anything or click a category below.\n\n")

# Input entry
entry = tk.Entry(root, width=40, font=("Arial", 12))
entry.pack(pady=8)

# Simple response logic (kept inline and easy)
def send_message():
    user_msg = entry.get().strip()
    if user_msg == "":
        return
    chat_window.insert(tk.END, f"🧑 You: {user_msg}\n")
    msg = user_msg.lower()

    # very simple keyword-based responses
    if "hello" in msg or "hi" in msg:
        response = "Hello! How can I help you?"
    elif "holiday" in msg:
        response = "Next holiday: Diwali on 29 October."
    elif "exam" in msg:
        response = "Mid-term exams: 15–25 November."
    elif "admission" in msg:
        response = "Admissions: March. Contact office for form."
    elif "fee" in msg:
        response = "Fees: ₹2500/month (1–10), ₹3000/month (11–12)."
    elif "time" in msg or "timing" in msg:
        response = "Timings: 8:00 AM – 2:00 PM, Monday to Saturday."
    elif "principal" in msg:
        response = "Principal: Mrs. Anjali Sharma."
    elif "stream" in msg:
        response = "Streams: Science, Commerce, Humanities."
    elif "branch" in msg:
        response = "Branches: Green Valley, Downtown, Hill View."
    elif "bye" in msg:
        response = "Goodbye! Have a nice day!"
    else:
        response = "Sorry, I don't have that information yet. Try a category button."

    chat_window.insert(tk.END, f"🤖 Bot: {response}\n\n")
    entry.delete(0, tk.END)
    chat_window.yview(tk.END)

# Press Enter to send
def enter_key(event):
    send_message()

root.bind('<Return>', enter_key)

# Buttons row for quick categories (homepage)
btn_frame = tk.Frame(root, bg="#E8F4FF")
btn_frame.pack(pady=6)

# Helper to insert category text into chat (keeps it very simple)
def insert_category(title, text):
    chat_window.insert(tk.END, f"📂 {title}:\n{text}\n\n")
    chat_window.yview(tk.END)

# Category buttons (each uses a lambda calling insert_category)
tk.Button(btn_frame, text="🏫 Holidays & Events", width=18,
          command=lambda: insert_category("Holidays & Events",
            "• Diwali – 29 Oct\n• Annual Day – 10 Dec\n• Sports Day – 20 Jan")).grid(row=0, column=0, padx=6, pady=4)

tk.Button(btn_frame, text="🧾 Exam Calendar", width=18,
          command=lambda: insert_category("Exam Calendar",
            "• Mid-term: 15–25 Nov\n• Final: 10–25 Mar")).grid(row=0, column=1, padx=6, pady=4)

tk.Button(btn_frame, text="🎓 Admission Enquiry", width=18,
          command=lambda: insert_category("Admission Enquiry",
            "Admissions open in March. Visit school office for form and documents.")).grid(row=1, column=0, padx=6, pady=4)

tk.Button(btn_frame, text="💰 Fees Structure", width=18,
          command=lambda: insert_category("Fees Structure",
            "Class 1–10: ₹2500/month\nClass 11–12: ₹3000/month")).grid(row=1, column=1, padx=6, pady=4)

tk.Button(btn_frame, text="⏰ Timings & Classes", width=18,
          command=lambda: insert_category("Timings & Classes",
            "Timing: 8:00 AM – 2:00 PM\nClasses: Nursery to 12")).grid(row=2, column=0, padx=6, pady=4)

tk.Button(btn_frame, text="🔀 Streams & Branches", width=18,
          command=lambda: insert_category("Streams & Branches",
            "Streams: Science, Commerce, Humanities\nBranches: Green Valley, Downtown, Hill View")).grid(row=2, column=1, padx=6, pady=4)

# Send button
send_button = tk.Button(root, text="Send", bg="#2196F3", fg="white", font=("Arial", 12), width=12, command=send_message)
send_button.pack(pady=8)

root.mainloop()
