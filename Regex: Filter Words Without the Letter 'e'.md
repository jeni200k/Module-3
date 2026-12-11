# Regex in Python: Filter Words Without the Letter 'e'

## 🎯 Aim
To write a Python program that filters out and returns all elements from a list **that do not contain the letter `'e'`**, using **regular expressions (regex)**.

## 🧠 Algorithm
1. Import the `re` module.
2. Initialize an empty list `l1` to store results.
3. Define a list of words:  
   `items = ['goal', 'new', 'user', 'sit', 'eat', 'dinner']`
4. Iterate through each word in the list:
   - Use `re.search(r"e", i)` to check if the word contains `'e'`.
   - If **not**, append the word to `l1`.
5. Print the final filtered list.

## 🧾 Program
<img width="1000" height="450" alt="regex_filter_without_e" src="https://github.com/user-attachments/assets/6e67c723-7bca-46b4-977a-92f8aa0618d6" />

## Output
<img width="1392" height="957" alt="Screenshot 2026-12-11 201103" src="https://github.com/user-attachments/assets/87ce337d-5e41-4f16-9bc0-d5f21c24dd2e" />

## Result
Thus, the program uses a regular expression to filter and display the words that do not contain the letter 'e'.
