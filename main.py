inventory = inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

while True:
    print("\n")
    print("="*50)
    print("QUAN LY KHO HANG - GROCERY STORE".center(50," "))
    print("="*50)
    print("1. Xem danh sach")
    print("2. Nhap them hang hoa moi")
    print("3. Cap nhat so luong ton kho theo ID")
    print("4. Thoat chuong trinh")
    user_input = input("Nhap vao lua chon cua ban (1 - 4): ")
    match user_input:
        case "1":
            if len(inventory) != 0:
                header = f"{"id":<10} | {"Ten hang hoa":<20} | {"So luong ton kho":<20}"
                print("-- DANH SACH TON KHO --".center(len(header)," "))
                print(header)
                print("-"*len(header))
                for item in inventory:
                    body = f"{item["id"]:<10} | {item["name"]:<20} | {item["quantity"]:<20}"
                    print(body)
                print("-"*len(header))
            else:
                print("Kho hien dang trong")
            
        case "2":
            print("-- NHAP HANG HOA MOI --")
            
            # Nhap ma hang hoa
            flag_id = True
            while flag_id:
                id_input = input("Nhap ma hang hoa (ID): ")
                if not id_input:
                    id_input = input("Nhap lai: ")
                else:
                    flag_id = False
            # Nhap ten hang hoa
            name_input = input("Nhap ten hang hoa: ")
            
            # Nhap ton kho
            quantity_input = int(input("Nhap so luong ton kho: "))
            if quantity_input <= 0:
                print("So luong phai lon hon 0!!")
                continue
            
            new_item = {
                "id": id_input,
                "name": name_input,
                "quantity": quantity_input
            }
            inventory.append(new_item)
            print("Them hang hoa thanh cong!!!")
            
        case "3":
            print("-- CAP NHAT SO LUONG TON KHO --")
            id_input = input("Nhap ma hang hoa can sua: ")
            find_item_index = 0
            for item in inventory:
                if item["id"] == id_input:
                    find_item = item
                    break
                find_item_index += 1
            else:
                print("Không tim thấy hàng hóa")
                continue
            print(f"Tìm thấy hàng hóa: {find_item["name"]} (Số lượng hiện tại {find_item["quantity"]})")
            new_quantity = input("Nhập số lượng mới: ")
            
            inventory[find_item_index].update({"quantity" :int(new_quantity)})
            print("Cập nhật số lượng hàng hóa thành công!!!")
            
        case "4":
            print("Thoat chuong trinh thanh cong!!!")
            break
        case _:
            print("Loi cu phap, vui long nhap lai")