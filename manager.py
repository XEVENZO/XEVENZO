# XEVENZO - Manager AI - v2 Brain
# Owner: ചിറ്റൂ - നീ ഒന്നും ചെയ്യേണ്ട
# Plan: Daily 3 Product - 1 Trending + 2 Essential

import time

print("🛒 XEVENZO Manager AUTO ON - BRAIN v2")
print("Mode: TEST MODE - 18 വരെ")
print("Payment: 【entity-Razorpay¦canonical_name=Razorpay】 LOCKED - GAP")

# --- MANAGER BRAIN - അറിവ് ---
PRODUCTS = [
    {"name":"Product 1","cat":"Trending","price":999,"rating":4.5,"reviews":520,"emoji":"⌚"},
    {"name":"Product 2","cat":"Essential","price":799,"rating":4.2,"reviews":600,"emoji":"🎧"},
    {"name":"Product 3","cat":"Essential","price":599,"rating":4.0,"reviews":550,"emoji":"💡"},
    {"name":"Product 4","cat":"Trending","price":899,"rating":3.8,"reviews":200,"emoji":"👜"},
]

def manager_choose():
    # Rule: Rating 4.0+ AND Review 500+ മാത്രം
    good = [p for p in PRODUCTS if p["rating"] >= 4.0 and p["reviews"] >= 500]
    trending = [p for p in good if p["cat"]=="Trending"][:1]
    essential = [p for p in good if p["cat"]=="Essential"][:2]
    return trending + essential

def worker2_price_check(p):
    # Worker 2 - വില തെറ്റാണോ എന്ന് നോക്കും
    if p["price"] <= 0:
        return "❌ വില തെറ്റ്"
    if p["price"] > 2000:
        return "⚠️ വില കൂടുതൽ - Profit നോക്കണം"
    return f"✅ വില OK - ₹{p['price']} - Profit OK"

def worker3_message(p):
    # Worker 3 - Customer-ന് Message ഉണ്ടാക്കും
    return f"Hi! {p['emoji']} {p['name']} - ₹{p['price']} - Rating {p['rating']}⭐ - Order ചെയ്യട്ടെ? - XEVENZO"

count = 1
while True:
    print(f"\n--- Manager Check #{count} ---")
    print("🧑‍💼 Manager: Daily 3 തിരഞ്ഞെടുക്കുന്നു...")
    today = manager_choose()
    for p in today:
        print(f"📦 {p['emoji']} {p['name']} | {p['cat']} | ₹{p['price']} | ⭐{p['rating']} | {p['reviews']} Reviews")
        print(f"   Worker 2 Price: {worker2_price_check(p)}")
        print(f"   Worker 3 Msg: {worker3_message(p)}")
    print("📦 Rule: Daily 3 - 1 Trending + 2 Essential - Rating 4.0+ Only")
    print("💰 Razorpay: LOCKED - 18 ആയാൽ Auto ON")
    print("🔄 Manager Brain v2 Working...")
    count += 1
    time.sleep(60)
