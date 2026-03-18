def input_float(prompt: str) -> float:
    while True:
        s = input(prompt).strip()
        try:
            v = float(s)
            if v < 0:
                print("ราคาไม่ควรติดลบ")
                continue
            return v
        except ValueError:
            print("กรุณากรอกตัวเลข")

def show_menu():
    print("\n=== Smart Menu Analyzer ===")
    print("1) Add item")
    print("2) Show all")
    print("3) Update item price")
    print("4) Delete item")
    print("5) Search by name")
    print("6) Summary")
    print("7) Count price > X")
    print("8) Sort by price")
    print("0) Exit")

def add_item(items):
    # TODO: รับชื่อและราคา แล้ว append ลง items
    name = input("ชื่อเมนู: ").strip()
    if not name:
        print(" ชื่อเมนู ห้ามว่าง")
        return
    price = input_float("ราคา: ")
    items.append({"name": name, "price": price})
    print(" เพิ่มเมนูเรียบร้อย")
    pass

def show_items(items):
    if not items:
        print("ยังไม่มีเมนู")
        return
    print("\n=== รายการเมนู ===")
    for i, item in enumerate(items, start=1):
        print(f"{i:>}) {item['name']} {item['price']:>8.2f} บาท")
        print("********************")
    pass

def update_item(items):
    if not items:
        print("❌ ยังไม่มีเมนู")
        return
    show_items(items)
    idx = int(input_float("ใส่ลำดับเมนูที่จะแก้ไขราคา: "))
    if idx < 1 or idx > len(items):
        print("❌ ลำดับไม่ถูกต้อง")
        return
    # TODO: เลือก index แล้วแก้ราคา
    new_price = input_float("ราคาใหม่: ")
    items[idx-1]["price"] = new_price
    print("✅ แก้ไขราคาเรียบร้อย")

def delete_item(items):
    if not items:
        print("❌ ยังไม่มีเมนู")
        return
    show_items(items)
    idx = int(input_float("ใส่ลำดับเมนูที่จะลบ: "))
    if idx < 1 or idx > len(items):
        print("❌ ลำดับไม่ถูกต้อง")
        return
    # TODO: เลือก index แล้วลบข้อมูล
    items.pop(idx-1)
    print("✅ ลบเมนูเรียบร้อย")

def search_item(items):
    if not items:
        print("❌ ยังไม่มีเมนู")
        return
    name_query = input("ใส่ชื่อเมนูที่ต้องการค้นหา: ").strip().lower()


    # TODO: ค้นหาแบบ partial match (ไม่สนใจพิมพ์เล็ก/ใหญ่)
    found = []
    for item in items:
        if name_query in item["name"].lower():
            found.append(item)
    if not found:
        print("❌ ไม่พบเมนูที่ค้นหา")
        return
    print("\n=== ผลการค้นหา ===")
    for item in found:
        print(f"  {item['name']} {item['price']:>8.2f} บาท")
    pass

def summary(items):
    if not items:
        print("❌ ยังไม่มีเมนู")
        return
    
    prices = ["price"]
    print(f"จำนวนเมนู: {len(items)}")
    print(f"ราคาสูงสุด: {max(prices):.2f}")
    print(f"ราคาต่ำสุด: {min(prices):.2f}")
    print(f"รวมทั้งหมด: {sum(prices):.2f}")
    print(f"เฉลี่ย: {sum(prices)/len(prices):.2f}")
    pass

def count_price_gt_x(items):
    if not items:
        print("❌ ยังไม่มีเมนู")
        return
    x = input_float("ใส่ราคาที่ต้องการเปรียบเทียบ: ")
    count = sum(1 for item in items if item["price"] > x)
    print(f"มี {count} เมนูที่มีราคาสูงกว่า {x}")
    pass

def sort_items(items):
    if not items:
        print("❌ ยังไม่มีเมนู")
        return
    direction = input("ต้องการเรียงจากราคาน้อยไปมาก (A) หรือ มากไปน้อย (D)? ").strip().upper()
    if direction not in ("A", "D"):
        print("❌ กรุณาใส่ A หรือ D")
        return
    # TODO: รับทิศทาง A/D แล้ว sort ตามราคา
    # hint: sorted(items, key=lambda x: x["price"], reverse=...)
    items.sort(key=lambda x: x["price"], reverse=(direction == "D"))
    print("✅ เรียงรายการเรียบร้อย")
    pass

def seed_data(items):
    items.clear()
    items.extend([
        {"name": "Fried Rice", "price": 50.0},
        {"name": "Noodle Soup", "price": 45.0},
        {"name": "Pad Krapao", "price": 55.0},
        {"name": "Iced Tea", "price": 25.0},
    ])

def main():
    items = []
    seed_data(items) 
    while True:
        show_menu()
        choice = input("Choose: ").strip()

        if choice == "1":
            add_item(items)
        elif choice == "2":
            show_items(items)
        elif choice == "3":
            update_item(items)
        elif choice == "4":
            delete_item(items)
        elif choice == "5":
            search_item(items)
        elif choice == "6":
            summary(items)
        elif choice == "7":
            count_price_gt_x(items)
        elif choice == "8":
            sort_items(items)
        elif choice == "0":
            print("Bye")
            break
        else:
            print("เมนูไม่ถูกต้อง")

if __name__ == "__main__":
    main()