from time import time, sleep
from ai import call_gpt

# ── Global high score ──────────────────────────────────────────
best_wpm = 0
best_accuracy = 0.0

# ── Helper functions ───────────────────────────────────────────

def get_paragraph(difficulty, topic):
    prompts = {
        "1": f"give me a very simple short sentence about {topic}, around 20 characters, only common easy words, no symbols",
        "2": f"give me a short paragraph about {topic}, around 40 characters, no symbols, just letters and spaces",
        "3": f"give me a longer paragraph about {topic}, around 70 characters, use slightly complex words, no symbols"
    }
    return call_gpt(prompts[difficulty]).strip()

def countdown():
    print("\nGet ready...\n")
    for i in [3, 2, 1]:
        print(f"   {i}...")
        sleep(1)
    print("   🟢 GO!\n")

def mistake_detail(original, usertest):
    original_words  = original.split()
    usertest_words  = usertest.split()
    result = ""
    errors = 0

    for i in range(len(original_words)):
        try:
            if original_words[i] == usertest_words[i]:
                result += f"✅{original_words[i]} "
            else:
                result += f"❌{original_words[i]} "
                errors += 1
        except:
            result += f"❌{original_words[i]} "
            errors += 1
    return result.strip(), errors

def speed_calc(time_s, time_e, userinput):
    elapsed = time_e - time_s
    minutes = elapsed / 60
    words   = len(userinput) / 5
    return round(words / minutes)

def accuracy_calc(original, errors):
    total = len(original.split())
    if total == 0:
        return 0.0
    return round(((total - errors) / total) * 100, 2)

def get_rank(wpm):
    if wpm < 20:  return "🐢 Beginner"
    elif wpm < 40: return "🚶 Okay"
    elif wpm < 60: return "🏃 Good"
    elif wpm < 80: return "⚡ Fast"
    else:          return "🔥 Pro"

def print_banner():
    print("\n" + "="*52)
    print("        !!!! TYPING SPEED TEST !!!!")
    print("="*52)

def run_round(paragraph):
    print_banner()
    print("\n📄 Type this:\n")
    print(f"   {paragraph}\n")
    print("="*52 + "\n")
    countdown()

    time_1 = time()
    user_typing = input("✍️  Type: ")
    time_2 = time()

    detail, errors  = mistake_detail(paragraph, user_typing)
    accuracy        = accuracy_calc(paragraph, errors)
    wpm             = speed_calc(time_1, time_2, user_typing)

    print("\n--- Word Breakdown ---")
    print(detail)
    print(f"\n🚀 Speed   : {wpm} WPM  {get_rank(wpm)}")
    print(f"❌ Errors  : {errors}")
    print(f"🎯 Accuracy: {accuracy}%")

    return wpm, accuracy

def show_summary(results):
    print("\n" + "="*52)
    print("            📊 ROUND SUMMARY")
    print("="*52)
    total_wpm = 0
    total_acc = 0.0
    for i, (wpm, acc) in enumerate(results, 1):
        print(f"  Round {i}: {wpm} WPM  |  {acc}% Accuracy  {get_rank(wpm)}")
        total_wpm += wpm
        total_acc += acc
    avg_wpm = round(total_wpm / len(results))
    avg_acc = round(total_acc / len(results), 2)
    print(f"\n  Average : {avg_wpm} WPM  |  {avg_acc}% Accuracy")
    print("="*52)
    return avg_wpm, avg_acc

# ── Main ───────────────────────────────────────────────────────

def main():
    global best_wpm, best_accuracy

    print_banner()

    # Topic
    print("\n🎯 Choose a topic to type about:")
    print("   1. Sports")
    print("   2. Science")
    print("   3. Movies")
    print("   4. Animals")
    print("   5. Surprise me!")
    topic_map = {
        "1": "sports",
        "2": "science",
        "3": "movies",
        "4": "animals",
        "5": "anything random and fun"
    }
    topic_choice = input("\nEnter 1–5: ").strip()
    topic = topic_map.get(topic_choice, "anything random and fun")

    # Difficulty
    print("\n⚙️  Choose difficulty:")
    print("   1. Easy   (~20 chars)")
    print("   2. Medium (~40 chars)")
    print("   3. Hard   (~70 chars)")
    difficulty = input("\nEnter 1–3: ").strip()
    if difficulty not in ["1", "2", "3"]:
        difficulty = "2"

    # Rounds
    print("\n🔁 How many rounds? (1–5): ", end="")
    try:
        num_rounds = int(input().strip())
        num_rounds = max(1, min(5, num_rounds))
    except:
        num_rounds = 1

    paragraph = get_paragraph(difficulty, topic)
    results   = []

    for round_num in range(1, num_rounds + 1):
        print(f"\n{'='*52}")
        print(f"  ROUND {round_num} of {num_rounds}")

        # After round 1, offer retry on same paragraph or new one
        if round_num > 1:
            retry = input("\n🔄 Retry same paragraph? (y/n): ").strip().lower()
            if retry not in ['y', 'yes']:
                paragraph = get_paragraph(difficulty, topic)

        wpm, accuracy = run_round(paragraph)
        results.append((wpm, accuracy))

        # High score check
        if wpm > best_wpm:
            best_wpm = wpm
            print(f"\n🏆 New Personal Best WPM: {best_wpm}!")
        if accuracy > best_accuracy:
            best_accuracy = accuracy
            print(f"🏆 New Personal Best Accuracy: {best_accuracy}%!")

    # Summary if more than 1 round
    if num_rounds > 1:
        avg_wpm, avg_acc = show_summary(results)

    print(f"\n🥇 All-time Best: {best_wpm} WPM | {best_accuracy}% Accuracy")
    print("\nThanks for playing! 🥳\n")

# ── Entry point loop ───────────────────────────────────────────

while True:
    progress = input("\nDo you want to start the typing test? (yes/y or no/n): ").strip().lower()

    if progress in ['yes', 'y']:
        main()
        again = input("\nPlay again? (yes/y or no/n): ").strip().lower()
        if again not in ['yes', 'y']:
            print("See you next time! 👋")
            break

    elif progress in ['no', 'n']:
        print("Thanks! Feel free to try again 🥳")
        break

    else:
        print("Please enter a valid choice.")