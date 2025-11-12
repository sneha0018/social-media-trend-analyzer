# 🌐 Social Media Trend Analyzer

### 🔍 Analyze trending words, hashtags, and patterns — powered by Python & DSA.

---

## 🧠 Overview

The **Social Media Trend Analyzer** is a Python-based project that simulates how social media platforms detect trending topics.  
It processes a collection of short text messages (like tweets or posts) to find:

⚠️ **Note:**  
This project is a **simulation** of a social media trend analyzer.  
It does **not** connect to real platforms like Twitter, Instagram, or Reddit.  
Instead, it processes **sample messages** from a local file (`messages.txt`) to demonstrate how real-world trend detection systems work using **Data Structures and Algorithms** in Python.

- 🏆 **Top Trending Words**
- 🏷️ **Top Hashtags**
- 💡 **Smart Word Suggestions** (based on a given prefix)

This project demonstrates how **Data Structures and Algorithms (DSA)** can be applied to **text analytics**, using real-world concepts like **hashing, searching, and sorting** — all implemented in **pure Python**.

---

## Features

-->Reads and analyzes posts from a text file (`messages.txt`)  
-->Counts and ranks word & hashtag frequencies  
-->Suggests words starting with a chosen prefix (e.g., “cr” → “cricket”, “crypto”)  
-->Simple, readable terminal output  
-->No external libraries — only Python built-ins (`re`, `collections`)

---

## Project Structure

---

## How It Works

1. **Input:**  
   The program reads each line from `messages.txt` — every line represents a social media post.

2. **Processing:**

   - Extracts hashtags (`#crypto`, `#cricket`) using regular expressions.
   - Converts messages to lowercase for uniform counting.
   - Removes hashtags from the message text.
   - Splits text into individual words.
   - Updates frequency counts for both words and hashtags.

3. **Analysis:**

   - Finds top 5 most frequent words and hashtags.
   - Suggests top words starting with a given prefix.

4. **Output:**  
   Displays the trending words, hashtags, and suggestions in a clean format.

---

## Example

🖼️ **Example Terminal Output:**

![Trend Analysis Output](examples/output_screenshot.png)

_Terminal view showing the analyzer detecting top trending words, hashtags, and prefix-based suggestions._

**Input (messages.txt):**

**Output (terminal):**

---

## DSA Concepts Used

| Concept                          | Description                                                        |
| -------------------------------- | ------------------------------------------------------------------ |
| **Dictionary (Hash Table)**      | Used for fast counting of words and hashtags (`O(1)` access time). |
| **List**                         | Stores and iterates through messages efficiently.                  |
| **Tuple**                        | Returns (word, count) pairs in sorted format.                      |
| **Frequency Counting Algorithm** | Increments count each time a word/hashtag appears.                 |
| **String Matching (Regex)**      | Finds hashtags and words using `re.findall()`.                     |
| **Sorting Algorithm**            | `Counter.most_common()` sorts items by frequency (`O(n log n)`).   |
| **Prefix Search**                | Suggests words using `startswith()` logic.                         |

---

## How to Run

### Prerequisites

- Python 3.8 or above installed on your system.

### Steps

1. Clone this repository or download it as a ZIP.
2. Open the project folder in your terminal.
3. Run the script:
   ```bash
   python stream_sim.py
   ```

---

### README highlights:

✅ Professional and visually appealing (emojis + clear formatting)  
✅ Shows DSA + Python + analysis connection  
✅ Works great for GitHub **and** for a **college project submission**  
✅ Sounds real-world, even though it’s a simulation

---
