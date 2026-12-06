"""Chương trình menu dòng lệnh minigame Shopee. Chạy: python main.py"""
from lac_xu import (
    make_turns,
    add_turn,
    unique_v1,
    unique_v2,
    count_turns,
    benchmark,
    parse_user_id,
)

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def handle_add_turn(turns):
    """Xử lý chức năng 1: ghi thêm một lượt tham gia."""
    text = input("Mã người dùng: ")
    try:
        user_id = add_turn(turns, text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã ghi lượt của {user_id:06d}. Tổng {len(turns)} lượt.")


def handle_list_players(turns):
    """Xử lý chức năng 2: liệt kê tối đa 10 người chơi đầu theo giải pháp được chọn."""
    print("1. Giải pháp 1  2. Giải pháp 2")
    algo_choice = input("Chọn giải pháp: ").strip()
    if algo_choice == "1":
        players = unique_v1(turns)
    elif algo_choice == "2":
        players = unique_v2(turns)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    preview = ", ".join(f"{user_id:06d}" for user_id in players[:10])
    print(f"{len(players)} người chơi: {preview}" if preview else "0 người chơi.")


def handle_count_turns(turns):
    """Xử lý chức năng 3: đếm số lượt lắc của một mã người dùng."""
    text = input("Mã người dùng: ")
    try:
        user_id = parse_user_id(text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    total = count_turns(turns, user_id)
    print(f"{user_id:06d} đã lắc {total} lượt.")


def handle_benchmark():
    """Xử lý chức năng 4: đo và in bảng so sánh thời gian chạy hai giải pháp."""
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for size, ms_v1, ms_v2 in benchmark(SIZES):
        print(f"{size} | {ms_v1:.1f} | {ms_v2:.1f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    turns = make_turns()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            handle_add_turn(turns)
        elif choice == "2":
            handle_list_players(turns)
        elif choice == "3":
            handle_count_turns(turns)
        elif choice == "4":
            handle_benchmark()
        elif choice == "5":
            print("Đã khóa minigame. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
