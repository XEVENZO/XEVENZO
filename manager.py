# XEVENZO - Manager AI - v3 Brain + Orders
# Owner: ചിറ്റൂ - നീ ഒന്നും ചെയ്യേണ്ട
# Plan: Daily 3 Product - 1 Trending + 2 Essential

import time

print("🛒 XEVENZO Manager AUTO ON - BRAIN v3")
print("Mode: TEST MODE - 18 വരെ")
print("Payment: 【entity-Razorpay¦canonical_name=Razorpay】 LOCKED - GAP")

PRODUCTS = [
    {"name":"Product 1","cat":"Trending","price":999,"rating":4.5,"reviews":520,"emoji":"⌚"},
    {"name":"Product 2","cat":"Essential","price":799,"rating":4.2,"reviews":600,"emoji":"🎧"},
    {"name":"Product 3","cat":"Essential","price":599,"rating":4.0,"reviews":550,"emoji":"💡"},
    {"name":"Product 4","cat":"Trending","price":899,"rating":3.8,"reviews":200,"emoji":"👜"},
]

def manager_choose():
    good = [p for p in PRODUCTS if p["rating"] >= 4.0 and p["reviews"] >= 500]
    trending = [p for p in good if p["cat"]=="Trending"][:1]
    essential = [p for p in good if p["cat"]=="Essential"][:2]
    return trending + essential

def worker2_price_check(p):
    if p["price"] <= 0:
        return "❌ വില തെറ്റ്"
    if p["price"] > 2000:
        return "⚠️ വില കൂടുതൽ"
    return f"✅ വില OK - ₹{p['price']}"

def worker3_message(p):
    return f"Hi! {p['emoji']} {p['name']} - ₹{p['price']} - ⭐{p['rating']} - Order ചെയ്യട്ടെ? - XEVENZO"

# --- WORKER 4,5,6 - പുതിയ ബുദ്ധി ---
ORDERS = []
order_no = 1

def worker4_new_order(product):
    global order_no
    oid = f"XVZ-{order_no:03d}"
    # Duplicate Check - ഒരേ Product-ന് ഒരേ സമയം 2 Order വേണ്ട
    for o in ORDERS:
        if o["product"]==product["name"] and o["status"]=="Packed":
            return f"⚠️ Duplicate - {o['id']} ഇപ്പോൾ Packed-ൽ ഉണ്ട്"
    ORDERS.append({"id":oid,"product":product["name"],"price":product["price"],"status":"Packed"})
    order_no += 1
    return f"✅ New Order - {oid} - {product['name']}"

def worker5_payment_check(order):
    # 18 വരെ LOCKED - അതുകൊണ്ട് TEST എന്ന് പറയും
    return f"💰 {order['id']} - Payment: TEST MODE - Razorpay LOCKED till 18 - GAP Ready"

def worker6_tracking(order):
    return f"📦 {order['id']} - Tracking: {order['status']} -> Shipped -> Delivered"

count = 1
while True:
    print(f"\n--- Manager Check #{count} ---")
    print("🧑‍💼 Manager: Daily 3 തിരഞ്ഞെടുക്കുന്നു...")
    today = manager_choose()
    for p in today:
        print(f"📦 {p['emoji']} {p['name']} | {p['cat']} | ₹{p['price']} | ⭐{p['rating']}")
        print(f"   Worker 2: {worker2_price_check(p)}")
        print(f"   Worker 3: {worker3_message(p)}")
    # Worker 4,5,6 - TEST Order ഒരെണ്ണം ഉണ്ടാക്കി നോക്കും
    if today:
        print(f"   Worker 4: {worker4_new_order(today[0])}")
        if ORDERS:
            last = ORDERS[-1]
            print(f"   Worker 5: {worker5_payment_check(last)}")
            print(f"   Worker 6: {worker6_tracking(last)}")
    print("📦 Rule: Daily 3 - 1 Trending + 2 Essential")
    print("💰 【entity-Razorpay¦canonical_name=Razorpay】: LOCKED - 18 ആയാൽ Auto ON")
    print("🔄 Manager Brain v3 Working...")
    count += 1
    time.sleep(60)
