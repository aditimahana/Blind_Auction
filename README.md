# Blind Auction Program 🔨

A Python project completed as part of **Day 9 of Angela Yu's 100 Days of Code: The Complete Python Pro Bootcamp**.

## 📌 Overview

The Blind Auction Program is a command-line application that simulates a secret bidding process.

Multiple participants can enter their names and bid amounts without seeing the bids submitted by previous participants. Once all bidders have submitted their offers, the program compares the bids and announces the highest bidder as the winner.

The project uses Python dictionaries to store bidding information, loops to manage multiple participants, and functions to organise the bidding and winner-selection processes.

## ⚙️ How It Works

The program follows five main steps:

1. **Display Welcome Screen:** Presents the auction logo and introduces the program.
2. **Collect Bids:** Asks each participant to enter their name and bid amount.
3. **Store Information:** Saves each bidder's name and corresponding bid in a dictionary.
4. **Continue Bidding:** Asks whether additional participants want to submit bids. The screen is cleared between participants to maintain confidentiality.
5. **Determine the Winner:** Compares all submitted bids and announces the participant with the highest offer.

## 🏆 Winner Selection

The program uses a dictionary to store the bidding records, with each participant's name serving as a key and their bid amount as the corresponding value.

The highest bid is identified by comparing the values in the dictionary.

An alternative implementation uses Python's built-in `max()` function:

```python
winner = max(bids, key=bids.get)
biggest_value = max(bids.values())

print(f"The winner is {winner} with ${biggest_value}")
```

This allows the program to identify both the winning bidder and their corresponding bid without manually comparing every value.

## 💻 Skills & Concepts Learned

- **Dictionaries:** Storing and managing bidder names and bid amounts as key-value pairs.
- **While Loops:** Repeating the bidding process until all participants have submitted their bids.
- **Functions:** Creating reusable functions to organise program logic.
- **For Loops:** Iterating through bidding records to identify the highest bidder.
- **Conditional Statements:** Controlling the bidding process using `if`, `elif` and `else`.
- **Dictionary Methods:** Using `.values()` and `.get()` to retrieve dictionary information.
- **Built-in Functions:** Using `max()` to identify the highest bid.
- **Boolean Logic:** Using Boolean variables to control when the auction should end.
- **String Formatting:** Displaying personalised messages using f-strings.
- **Problem-Solving:** Designing a program that collects, stores and compares multiple user inputs.

## 🖥️ Program Features

- Multiple participants can submit bids.
- Bidder information is stored in a dictionary.
- Bids remain hidden from subsequent participants through screen clearing.
- The bidding process continues until the organiser ends the auction.
- The highest bidder is automatically identified.
- The winner and their bid amount are displayed.

## 🚀 Running the Program

1. Ensure Python is installed on your computer.
2. Clone or download this repository.
3. Open the project in your preferred Python IDE.
4. Run the main program.
5. Follow the prompts to enter bids.
6. End the bidding process to reveal the winner.

## 🌱 Future Improvements

Potential improvements to make the program more robust include:

- **Input Validation:** Preventing invalid or negative bid amounts.
- **Tie Handling:** Identifying and handling situations where multiple participants submit the same highest bid.
- **Improved Privacy:** Using a proper interface instead of relying on terminal screen clearing.
- **Bid History:** Displaying a summary of all submitted bids after the auction ends.
- **Graphical User Interface:** Developing a more interactive auction experience.
- **Data Persistence:** Saving auction records for future reference.

## 📚 Learning Source

**Angela Yu's 100 Days of Code: The Complete Python Pro Bootcamp — Day 9.**

This project was completed as part of my Python programming journey, applying fundamental programming concepts to build a functional command-line application.
