delivery_note = ""

sender_phone = ""
receiver_phone = ""

while True:

    print("\n+=======================================================+")
    print("|     HỆ THỐNG QUẢN LÝ NỘI DUNG ĐƠN HÀNG GRAB EXPRESS  |")
    print("+=======================================================+")
    print("| 1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê     |")
    print("| 2. Chuẩn hóa mã đơn hàng                             |")
    print("| 3. Ẩn số điện thoại khách hàng                       |")
    print("| 4. Tìm kiếm và thay thế từ khóa trong ghi chú        |")
    print("| 5. Thoát chương trình                                |")
    print("+=======================================================+")

    choice = input("Mời bạn chọn chức năng (1-5): ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue

    if choice == 1:

        print("\n===== NHẬP THÔNG TIN ĐƠN HÀNG =====")

        sender_name = input("Nhập tên người gửi: ")

        if not sender_name.strip():
            print("Tên người gửi không được bỏ trống")
            continue

        sender_phone = input("Nhập số điện thoại người gửi: ")

        if not sender_phone.strip():
            print("Số điện thoại người gửi không được bỏ trống")
            continue

        if not sender_phone.isdigit():
            print("Số điện thoại không hợp lệ")
            continue

        if len(sender_phone) != 10:
            print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
            continue

        pickup_address = input("Nhập địa chỉ lấy hàng: ")

        if not pickup_address.strip():
            print("Địa chỉ lấy hàng không được bỏ trống")
            continue

        receiver_name = input("Nhập tên người nhận: ")

        if not receiver_name.strip():
            print("Tên người nhận không được bỏ trống")
            continue

        receiver_phone = input("Nhập số điện thoại người nhận: ")

        if not receiver_phone.strip():
            print("Số điện thoại người nhận không được bỏ trống")
            continue

        if not receiver_phone.isdigit():
            print("Số điện thoại không hợp lệ")
            continue

        if len(receiver_phone) != 10:
            print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
            continue

        delivery_address = input("Nhập địa chỉ giao hàng: ")

        if not delivery_address.strip():
            print("Địa chỉ giao hàng không được bỏ trống")
            continue

        delivery_note = input("Nhập ghi chú giao hàng: ")

        if not delivery_note.strip():
            print("Ghi chú giao hàng không được bỏ trống")
            continue

        cleaned_sender_name = sender_name.strip().title()

        cleaned_receiver_name = receiver_name.strip().title()

        cleaned_pickup_address = " ".join(
            pickup_address.split()
        )

        cleaned_delivery_address = " ".join(
            delivery_address.split()
        )

        cleaned_note = delivery_note.strip()

        note_length = len(cleaned_note)

        word_count = len(cleaned_note.split())

        print("\n===== BÁO CÁO THỐNG KÊ =====")

        print("Tên người gửi:", cleaned_sender_name)

        print("Tên người nhận:", cleaned_receiver_name)

        print("Địa chỉ lấy hàng:", cleaned_pickup_address)

        print("Địa chỉ giao hàng:", cleaned_delivery_address)

        print("Ghi chú giao hàng:", cleaned_note)

        print("Độ dài ghi chú:", note_length)

        print("Số lượng từ trong ghi chú:", word_count)

        print("Ghi chú chữ thường:")
        print(cleaned_note.lower())

        print("Ghi chú chữ hoa:")
        print(cleaned_note.upper())

    elif choice == 2:

        print("\n===== CHUẨN HÓA MÃ ĐƠN HÀNG =====")

        order_code = input("Nhập mã đơn hàng: ")

        if not order_code.strip():
            print("Mã đơn hàng không được bỏ trống")
            continue

        normalized_code = order_code.strip()

        normalized_code = normalized_code.upper()

        normalized_code = " ".join(
            normalized_code.split()
        )

        normalized_code = normalized_code.replace(
            " ",
            "-"
        )

        if not normalized_code.startswith("GRAB-"):
            normalized_code = "GRAB-" + normalized_code

        print("Mã đơn hàng ban đầu:", order_code)

        print("Mã đơn hàng sau chuẩn hóa:", normalized_code)

    elif choice == 3:

        print("\n===== ẨN SỐ ĐIỆN THOẠI =====")

        if not sender_phone or not receiver_phone:
            print("Chưa có dữ liệu số điện thoại")
            continue

        hidden_sender_phone = (
            sender_phone[:3]
            + "*****"
            + sender_phone[-2:]
        )

        hidden_receiver_phone = (
            receiver_phone[:3]
            + "*****"
            + receiver_phone[-2:]
        )

        print("SĐT người gửi:", hidden_sender_phone)

        print("SĐT người nhận:", hidden_receiver_phone)

    elif choice == 4:

        print("\n===== TÌM KIẾM VÀ THAY THẾ =====")

        if not delivery_note.strip():
            print("Chưa có ghi chú giao hàng để tìm kiếm")
            continue

        find_keyword = input("Nhập từ khóa cần tìm: ")

        replace_keyword = input("Nhập từ khóa thay thế: ")

        count = delivery_note.count(find_keyword)

        if count > 0:

            new_note = delivery_note.replace(
                find_keyword,
                replace_keyword
            )

            print("Số lần xuất hiện của từ khóa:", count)

            print("Ghi chú giao hàng sau khi thay thế:")
            print(new_note)

            delivery_note = new_note

        else:
            print("Không tìm thấy từ khóa trong ghi chú")

    elif choice == 5:

        print("Thoát chương trình")
        break