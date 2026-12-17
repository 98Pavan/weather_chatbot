from db import init_db, save_chat, get_history

init_db()

save_chat("Do I need an umbrella in Mumbai?", "No, it is dry.")
save_chat("What about Delhi?", "Check the weather first.")

for row in get_history():
    print(row)