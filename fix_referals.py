# fix_referrals.py - запустите один раз отдельно
import json

with open("bot_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

users = data.get("users", {})
count = 0

for user_id, user_data in users.items():
    if user_data.get("referrer_id") and not user_data.get("referral_completed", False):
        user_data["referral_completed"] = True
        count += 1

# Пересчёт рефералов
for user_id in users:
    users[user_id]["referrals"] = 0

for user_id, user_data in users.items():
    ref_id = user_data.get("referrer_id")
    if ref_id and user_data.get("referral_completed", False):
        if ref_id in users:
            users[ref_id]["referrals"] += 1

data["users"] = users
with open("bot_data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"✅ Исправлено: {count} пользователей")