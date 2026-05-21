bingo_number = 79
max_choice = 5

for choice in range(1, max_choice + 1):
    choice_number = int(input(f"Lượt đoán {choice} - Nhập số của bạn: "))

    if choice_number == bingo_number:
        print("Chúc mừng! bạn đã đoán chính xác mã số may mắn!")
        break
    else:
        if choice_number > bingo_number:
            print("Gợi ý: số của bạn lớn hơn mã số may mắn!")
        else:
            print("Gợi ý: số của bạn nhỏ hơn mã số may mắn!")

print("--- TRÒ CHƠI KẾT THÚC ---")

