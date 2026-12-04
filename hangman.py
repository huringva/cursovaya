import random

# ---------- Загрузка словаря с категориями ----------
# Формат файла words.txt: "категория:слово" — по одной записи на строку
try:
    with open("words.txt", "r", encoding="utf-8") as f:
        word_bank = []                          # список кортежей (категория, слово)
        for line in f:
            line = line.strip()
            if not line or ":" not in line:     # пропускаем пустые/битые строки
                continue
            category, word = line.split(":", 1) # делим по ПЕРВОМУ двоеточию
            category = category.strip()
            word = word.strip().lower()
            if category and word:
                word_bank.append((category, word))
except FileNotFoundError:
    print("Ошибка: файл words.txt не найден!")
    exit()

if not word_bank:
    print("Ошибка: словарь пуст или имеет неверный формат!")
    exit()

# ---------- Картинки виселицы (7 этапов) ----------
pics = [
    "  +---+\n  |   |\n      |\n      |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n      |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n  |   |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|   |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n      |\n=========",
]

# ---------- Выбор уровня сложности ----------
print("=== ВИСЕЛИЦА ===")
print("Уровни сложности:")
print("  1 — Лёгкий  (10 попыток)")
print("  2 — Средний (7 попыток)")
print("  3 — Сложный (5 попыток)")

while True:
    choice = input("Выберите уровень (1/2/3): ").strip()
    if choice == "1":
        max_errors = 10
        break
    elif choice == "2":
        max_errors = 7
        break
    elif choice == "3":
        max_errors = 5
        break
    else:
        print("Введите 1, 2 или 3!")

# ---------- Основной игровой цикл ----------
play_again = "да"

while play_again == "да":
    category, word = random.choice(word_bank)   # случайная пара (категория, слово)
    guessed = []
    mask = ["*"] * len(word)
    errors = 0
    hint_used = False                            # флаг: подсказка уже использована

    print("\nПодсказка: можно вводить одну букву или слово целиком.")
    print("Угадаете слово целиком — победа. Ошибётесь — 1 штрафная ошибка.")

    while "*" in mask and errors < max_errors:
        stage = int(errors / max_errors * (len(pics) - 1))
        print("\n" + pics[stage])
        print("\nСлово:  " + " ".join(mask))
        print("Ошибки: " + str(errors) + "/" + str(max_errors))
        if guessed:
            print("Буквы:  " + ", ".join(sorted(guessed)))
        if hint_used:
            print("Категория (подсказка): " + category)

        # Подсказка доступна, если ошибок больше половины и ещё не использована
        hint_available = (errors > max_errors / 2) and not hint_used

        # Формируем приглашение с учётом доступности подсказки
        if hint_available:
            prompt = '\nВведите букву, слово или "подсказка": '
        else:
            prompt = "\nВведите букву или слово: "
        guess = input(prompt).lower().strip()

        # 1. Пустой ввод
        if not guess:
            print("Введите букву или слово!")
            continue

        # 2. Попытка вызвать подсказку (категория слова)
        if guess in ("подсказка", "?"):
            if hint_used:
                print("Подсказка уже была использована в этой партии.")
            elif not hint_available:
                print(f"Подсказка станет доступна, когда ошибок будет больше "
                      f"{max_errors / 2:.1f}.")
            else:
                hint_used = True
                print(f"🔍 Подсказка: категория — «{category}»")
            continue

        # 3. Не буквы (цифры, знаки и т.п.)
        if not guess.isalpha():
            print("Можно вводить только буквы!")
            continue

        # 4. Попытка угадать слово целиком
        if len(guess) > 1:
            if guess == word:
                mask = list(word)               # открываем слово → цикл завершится
                print("🎉 Вы угадали слово целиком!")
            else:
                errors += 1
                print("Неверное слово! Штраф: 1 ошибка.")
            continue

        # 5. Одиночная буква
        letter = guess
        if letter in guessed:
            print("Эта буква уже была.")
            continue
        guessed.append(letter)

        if letter in word:
            for i in range(len(word)):
                if word[i] == letter:
                    mask[i] = letter
            print("Есть такая буква!")
        else:
            errors += 1
            print("Такой буквы нет!")

    # ---------- Итог партии ----------
    print()
    if "*" not in mask:
        print("ПОБЕДА! Слово:", word)
    else:
        print(pics[-1])
        print("ПРОИГРЫШ! Загаданное слово:", word)
    print("Категория: " + category)            

    play_again = input("\nСыграть ещё? (да/нет): ").lower().strip()

print("Спасибо за игру!")