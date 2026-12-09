import time
import sys

NAME = "Tayyaba"


def type_print(text, delay=0.04):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()


class Love:
    def __init__(self, name):
        self.name = name
        self.happiness = float("inf")

    def birthday(self):
        return f"Happy Birthday, {self.name}! 🎂"


def main():
    type_print("Initializing love.exe ...")
    time.sleep(0.8)
    type_print("Loading Tayyaba's birthday module ...")
    time.sleep(0.8)

    for i in range(0, 101, 10):
        bar = "█" * (i // 10) + "░" * (10 - i // 10)
        sys.stdout.write(f"\r[{bar}] {i}%")
        sys.stdout.flush()
        time.sleep(0.25)
    print("\n")

    love = Love(NAME)

    type_print("if today == tayyaba.birthday:", 0.05)
    type_print("    celebrate(everything=True)", 0.05)
    print()
    time.sleep(1)

    type_print("🎉🎉🎉  " + love.birthday() + "  🎉🎉🎉", 0.08)
    print()
    time.sleep(0.8)

    lines = [
        "while True:\n    i_love(tayyaba)          # yeh loop kabhi khatam nahi hoga",
        "try:\n    life_gets_hard()\nexcept:\n    i_will_be_there()        # hamesha tumhare saath",
        "bugs_in_my_life = 0          # jab se tum aayi ho",
        "def tayyaba():\n    return smile + happiness + dua   # meri puri duniya",
        "assert tayyaba.smile == True  # hamesha, har haal mein",
    ]
    for block in lines:
        type_print(">>> " + block.replace("\n", "\n    "), 0.03)
        print()
        time.sleep(0.8)

    print("💖" * 12)
    type_print(f"{NAME}, tum meri zindagi ki sab se khoobsurat feature ho.", 0.05)
    type_print("Allah tumhein hamesha khush, healthy aur kamyab rakhe. Ameen 🤲", 0.05)
    type_print("Sal-girah bohat bohat mubarak ho meri jaan! ❤️", 0.07)
    print("💖" * 12)

    print()
    type_print("return love  # Process finished with exit code 0 (aur dil mein sirf tum)", 0.04)


if __name__ == "__main__":
    main()
