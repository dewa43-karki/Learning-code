# Meme Stock Exchange

A terminal-based stock market game written in Python. Buy and sell fake meme
stocks, react to funny news headlines, and try to grow your 10,000 Won into a
fortune. It's built to help you understand, in a fun way, how stock prices rise
and fall and why risk matters. All money in the game is fake.

## How to Play

- You start with **10,000 Won** and play for **15 days**.
- A news headline hits the market every day and moves prices.
  Green means a stock went up, red means it went down.
- Each day you can **buy**, **sell**, **skip to the next day**, or **quit**.
- Each stock has a **risk level** (Low, Medium, High). Riskier stocks swing more.
- After day 15, your net worth decides your rank.

## Ranks

| Net worth vs. starting cash | Rank          |
|-----------------------------|---------------|
| 3x or more                  | Meme Lord     |
| 1.5x or more                | Stock Wizard  |
| 1x or more                  | Okay Investor |
| 0.5x or more                | Rookie        |
| Below 0.5x                  | Broke Banana  |

## Requirements

- Python 3.8 or newer
- `pandas`
- `numpy`

```bash
pip install pandas numpy
```

## Run It

```bash
python meme_stock_exchange.py
```

Use a terminal that supports colors (VS Code terminal, Windows Terminal, macOS
Terminal).

## Example

```
Day 3/15    Cash: 8,500 Won

Stock                       Price  Today       Risk   Owned
RamyeonCorp                  1,620  ^ +8.0%    High       1
GTA World                    4,900  v -2.0%    Low        0
```

## Built With

- Python
- pandas
- numpy
