



# 🧠 Quiz Game – Python Mini Project

A simple, fun, and interactive **Multiple-Choice Quiz Game** written in **one Python file**.
The quiz shuffles questions, supports **timed and non-timed modes**, calculates scores, and even stores a **high score** in a JSON file.

Perfect for:

* Mini-project submissions
* Beginners learning Python
* Console-based games
* Practice quizzes

---

## 🚀 Features

### ✔️ Multiple-Choice Questions

* 15 sample MCQs included
* Questions and answers are easily editable
* Options shuffle every time you play

### ✔️ Timed & Non-Timed Mode

* Choose whether to take the quiz with a timer
* Enter any number of seconds for total quiz duration

### ✔️ High Score Tracking

* Stores highest score and player name in `highscore.json`
* Automatically updates if the user beats the high score

### ✔️ Random Question Selection

* You can choose how many questions to answer (1–15)
* Questions are picked randomly for each round

### ✔️ Clean UI & Replay Option

* Simple command-line interface
* Option to play again without restarting the program

---

## 📂 Project Structure

```
quiz_game.py
highscore.json   (auto-generated after running the program)
README.md
```

---

## 🛠️ Requirements

This project needs **Python 3.6+**
No external libraries required — everything uses built-in modules.

---

## ▶️ How to Run

1. Download or copy the file `quiz_game.py`
2. Open a terminal or command prompt
3. Run:

```bash
python quiz_game.py
```

The game will start immediately.

---

## 🎮 How to Play

1. Choose whether you want a **timed quiz**
2. Enter total quiz time (if timed mode)
3. Choose how many questions you want
4. Answer using the option letters **A, B, C, D**
5. Your score and percentage will be displayed at the end
6. If you beat the high score, you will be prompted to enter your name

---

## 📝 Customization

### 🔧 Add / Edit Questions

Inside `quiz_game.py`, locate the `QUESTIONS` list:

```python
QUESTIONS = [
    {
        "q": "Your question here",
        "options": ["A", "B", "C", "D"],
        "answer": 0  # index of correct option
    },
]
```

### 🕒 Change Default Question Count

The default number of questions is **10**.
You can modify this line:

```python
default_count = min(10, len(QUESTIONS))
```

---

## 🏆 High Score Storage

High score is automatically saved in:

```
highscore.json
```

Structure:

```json
{
    "name": "PlayerName",
    "score": 9
}
```

---

## 📸 Sample Output

```
Welcome to the Quiz Game!
Current High Score: 7 by Alice

Do you want a timed quiz? (y/n): n
How many questions? (1-15) [default 10]:

Starting quiz... Good luck!

Question 1/10
Which planet is known as the Red Planet?
  A. Venus
  B. Saturn
  C. Mars
  D. Jupiter
Your answer: C
Correct! ✅
```

---

## 💡 Future Enhancements

Here are some optional improvements:

* Add categories (Science, GK, Programming)
* Per-question timer
* GUI version using Tkinter or PyQt
* Exporting results to CSV
* Online leaderboard (with backend)

If you want, I can help you add any of these features.

---

## 📜 License

This project is open for personal or academic use.
Feel free to modify and extend it!

---


