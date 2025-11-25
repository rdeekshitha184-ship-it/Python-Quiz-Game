#!/usr/bin/env python3
"""
Quiz Game (single-file)
- Multiple-choice quiz (15 sample questions)
- Optional timed mode (total quiz time in seconds)
- Saves high score to highscore.json
"""

import json
import os
import random
import time
from typing import List, Dict

HIGH_SCORE_FILE = "highscore.json"

# --- QUESTIONS: edit or extend this list ---
QUESTIONS: List[Dict] = [
    {"q": "What is the capital of France?",
     "options": ["Paris", "Madrid", "Berlin", "Rome"], "answer": 0},
    {"q": "Which planet is known as the Red Planet?",
     "options": ["Venus", "Mars", "Jupiter", "Saturn"], "answer": 1},
    {"q": "What language do we use to style web pages?",
     "options": ["Python", "HTML", "CSS", "Java"], "answer": 2},
    {"q": "Who wrote 'Romeo and Juliet'?",
     "options": ["Charles Dickens", "Mark Twain", "William Shakespeare", "Jane Austen"], "answer": 2},
    {"q": "What is 7 * 8?",
     "options": ["54", "56", "48", "63"], "answer": 1},
    {"q": "Which gas do plants absorb from the atmosphere?",
     "options": ["Oxygen", "Nitrogen", "Carbon Dioxide", "Hydrogen"], "answer": 2},
    {"q": "Which element has chemical symbol 'O'?",
     "options": ["Gold", "Oxygen", "Osmium", "Iron"], "answer": 1},
    {"q": "What's the largest ocean on Earth?",
     "options": ["Atlantic", "Indian", "Arctic", "Pacific"], "answer": 3},
    {"q": "Which year did the first man land on the moon (Apollo 11)?",
     "options": ["1965", "1969", "1972", "1959"], "answer": 1},
    {"q": "What is the square root of 81?",
     "options": ["7", "8", "9", "10"], "answer": 2},
    {"q": "Which device converts digital signals to analog for transmission over phone lines?",
     "options": ["Router", "Modem", "Switch", "Hub"], "answer": 1},
    {"q": "Which animal is known as the 'King of the Jungle'?",
     "options": ["Elephant", "Tiger", "Lion", "Gorilla"], "answer": 2},
    {"q": "What is the chemical formula for water?",
     "options": ["CO2", "H2O", "O2", "NaCl"], "answer": 1},
    {"q": "Which programming language is this quiz written in?",
     "options": ["Java", "C++", "Python", "Ruby"], "answer": 2},
    {"q": "Which organ pumps blood around the body?",
     "options": ["Lungs", "Liver", "Heart", "Kidney"], "answer": 2},
]
# --- end QUESTIONS ---


def load_high_score():
    if not os.path.exists(HIGH_SCORE_FILE):
        return {"name": None, "score": 0}
    try:
        with open(HIGH_SCORE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {"name": None, "score": 0}


def save_high_score(name: str, score: int):
    data = {"name": name, "score": score}
    with open(HIGH_SCORE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f)


def ask_yes_no(prompt: str) -> bool:
    while True:
        ans = input(prompt + " (y/n): ").strip().lower()
        if ans in ("y", "yes"):
            return True
        if ans in ("n", "no"):
            return False
        print("Please enter y or n.")


def run_quiz(questions: List[Dict], timed_seconds: int = None):
    random.shuffle(questions)
    total = len(questions)
    score = 0
    start_time = time.time()
    for idx, q in enumerate(questions, start=1):
        # Check timer before showing question
        if timed_seconds is not None:
            elapsed = time.time() - start_time
            remaining = int(timed_seconds - elapsed)
            if remaining <= 0:
                print("\nTime's up! The quiz ended.")
                break
            print(f"\nQuestion {idx}/{total}   (Time left: {remaining} seconds)")
        else:
            print(f"\nQuestion {idx}/{total}")

        print(q["q"])
        opts = q["options"]
        # Shuffle options but keep correct answer mapping
        paired = list(enumerate(opts))
        # We'll show options as A,B,C,D after shuffling
        labels = ["A", "B", "C", "D", "E", "F"]
        random.shuffle(paired)
        # find where the correct answer moved
        correct_label = None
        for i, (orig_index, text) in enumerate(paired):
            label = labels[i]
            print(f"  {label}. {text}")
            if orig_index == q["answer"]:
                correct_label = label

        # accept user input
        while True:
            ans = input("Your answer (letter): ").strip().upper()
            if ans == "":
                print("Enter a letter for your choice.")
                continue
            if ans not in labels[:len(paired)]:
                print("Invalid choice letter, try again.")
                continue
            break

        # Check timer after answer (for timed mode)
        if timed_seconds is not None:
            elapsed = time.time() - start_time
            if elapsed > timed_seconds:
                print("\nTime's up — your answer was not counted.")
                break

        if ans == correct_label:
            print("Correct! ✅")
            score += 1
        else:
            # show correct text
            correct_text = None
            for orig_index, text in paired:
                if orig_index == q["answer"]:
                    correct_text = text
                    break
            print(f"Wrong ❌  Correct answer: {correct_label}. {correct_text}")

    # Summary
    print("\n--- Quiz Finished ---")
    print(f"Score: {score} / {total}")
    pct = (score / total) * 100 if total else 0
    print(f"Percentage: {pct:.1f}%")
    return score


def main():
    print("Welcome to the Quiz Game!")
    print("You can take a quick MCQ quiz. High score is saved between runs.\n")

    high = load_high_score()
    if high.get("name"):
        print(f"Current High Score: {high['score']} by {high['name']}")
    else:
        print("No high score yet. Be the first!\n")

    while True:
        try:
            timed = ask_yes_no("Do you want a timed quiz? (total time for whole quiz)")
            timed_seconds = None
            if timed:
                while True:
                    entry = input("Enter total time in seconds (e.g. 60): ").strip()
                    if not entry.isdigit() or int(entry) <= 0:
                        print("Please enter a positive integer for seconds.")
                        continue
                    timed_seconds = int(entry)
                    break

            # Choose how many questions
            default_count = min(10, len(QUESTIONS))
            while True:
                entry = input(f"How many questions? (1-{len(QUESTIONS)}) [default {default_count}]: ").strip()
                if entry == "":
                    num_q = default_count
                    break
                if not entry.isdigit():
                    print("Please enter a number.")
                    continue
                num_q = int(entry)
                if 1 <= num_q <= len(QUESTIONS):
                    break
                print("Number out of range.")
            # pick a random subset
            chosen = random.sample(QUESTIONS, k=num_q)

            print("\nStarting quiz... Good luck!")
            score = run_quiz(chosen, timed_seconds)

            # Save high score if beaten
            if score > high.get("score", 0):
                print("\n🎉 New High Score!")
                name = input("Enter your name for the high score table: ").strip() or "Anonymous"
                save_high_score(name, score)
                high = {"name": name, "score": score}
            else:
                print(f"\nHigh score remains {high.get('score', 0)} by {high.get('name')}")

            if not ask_yes_no("\nPlay again?"):
                print("Thanks for playing — goodbye!")
                break

        except KeyboardInterrupt:
            print("\nInterrupted. Exiting quiz. Bye!")
            break


if __name__ == "__main__":
    main()
