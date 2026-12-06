import random
import pandas as pd
import numpy as np

STARTING_CASH = 10000
TOTAL_DAYS = 15

GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"

stocks = {
    "Available Stock": ["RamyeonCorp", "HussHuss", "How's Life Inc.", "GTA World", "Exam Panic Co", "Sweater_dec3 Corp"],
    "Price": [1500, 800, 2400, 5000, 9999, 6570],
    "Volatility": [0.14, 0.08, 0.10, 0.02, 0.07, 0.04]
}

news_events = [
    ("RamyeonCorp", "Review: Nepali students are still searching for a ramyeon that tastes like Current.", 0.15),
    ("RamyeonCorp", "Ramyeon is now breakfast, lunch and dinner.", -0.20),

    ("HussHuss", "Update: ITTEGPEM now officially means 'In this town, everyone goes partying except me'.", -0.15),
    ("HussHuss", "Huss Huss, Huss Huss Huss!", 0.25),

    ("How's Life Inc.", "Robert Pattinson has taken every job. Students protest in the streets: 'Give our jobs back!'", -0.30),
    ("How's Life Inc.", "Winter hits hard for international students in Korea.", -0.15),
    ("How's Life Inc.", "Free pizza day at the university, everyone suddenly says life is great.", 0.20),

    ("GTA World", "Girlfriends worldwide are furious: their boyfriends don't do even the 'bare minimum' while Jason does everything for Lucia.", 0.30),
    ("GTA World", "Memers run out of content after GTA VI launch, they're too busy playing to post.", 0.20),

    ("Exam Panic Co", "Smart Computing got too hard, students want to change majors.", -0.30),
    ("Exam Panic Co", "Exam day gets closer and students realize they have no clue what the semester was about.", -0.25),
    ("Exam Panic Co", "Exam postponed, students finally get some sleep.", 0.25),

    ("Sweater_dec3 Corp", "Sweater_dec3 Corp takes a huge loss: nobody gave anybody a sweater this December.", -0.25),
    ("Sweater_dec3 Corp", "X is exploding with people boycotting sweater day because it makes them feel extra lonely.", -0.20),
    ("Sweater_dec3 Corp", "Someone finally gifts a sweater, stock feels warm again.", 0.30),
]


def show_title():
    print()
    print()
    print("-" * 80)
    print("                                  STOCK EXCHANGE")
    print()
    print()
    print("Welcome to the Stock Exchange, where you'll learn about stock in a funnier way..")
    print()
    print("The rules here are simplyyy easyyy!")
    print()
    rules = [
        f"You start with {STARTING_CASH:,} Won.",
        "Each day, 3 news headlines appear. They tell you what MIGHT happen to the stocks.",
        "Buy low and sell high. Read the news, then choose wisely.",
        "After you finish your day, prices change and you see what really happened.",
        f"The game lasts {TOTAL_DAYS} days. At the end, your net worth decides your rank."]
    for position, rule in enumerate(rules, start=1):
        print(f"{position}. {rule}")
    print()


def color_change(change):
    arrow = "▲" if change > 0 else "▼" if change < 0 else "-"
    text = f"{arrow} {change:+.1%}".ljust(10)   # pad first, color second
    if change > 0:
        return GREEN + text + RESET
    if change < 0:
        return RED + text + RESET
    return text


def risk_label(volatility):
    if volatility >= 0.10:
        return "High"
    if volatility >= 0.06:
        return "Medium"
    return "Low"


def pick_news(count=3):
    return random.sample(news_events, count)


def show_news(events):
    print("TODAY'S HEADLINES:")
    for stock, headline, effect in events:
        if effect > 0:
            tag = GREEN + "(good news)" + RESET
        else:
            tag = RED + "(bad news)" + RESET
        print(f"  [{stock}] {headline} {tag}")
    print()


def apply_news(df, events):
    for stock, headline, effect in events:
        new_price = df.loc[stock, "Price"] * (1 + effect)
        df.loc[stock, "Price"] = max(1, round(new_price))


def update_prices(df):
    changes = np.random.normal(0, df["Volatility"])
    df["Price"] = (df["Price"] * (1 + changes)).clip(lower=1).round().astype(int)


def show_market(df, cash, day, history):
    print("-" * 70)
    print(f"Day {day}/{TOTAL_DAYS}    Cash: {cash:,} Won")
    print()
    print(f"{'Stock':<20}{'Price':>8}  {'Today':<10}  {'Risk':<8}{'Owned':>5}")
    for name, row in df.iterrows():
        prices = history[name]
        change = prices[-1] / prices[-2] - 1 if len(prices) > 1 else 0
        print(f"{name:<20}{int(row['Price']):>8,}  {color_change(change)}  "
              f"{risk_label(row['Volatility']):<8}{int(row['Owned']):>5}")
    print()


def show_recap(df, history, events):
    print("DAY RECAP")
    for stock, headline, effect in events:
        prices = history[stock]
        change = prices[-1] / prices[-2] - 1
        owned = int(df.loc[stock, "Owned"])
        note = f"  (you own {owned})" if owned > 0 else ""
        print(f"  {stock}: {color_change(change)} {prices[-2]:,} -> {prices[-1]:,}{note}")
        print(f"     because: {headline}")
    print()


def ask_stock(df):
    for number, name in enumerate(df.index, start=1):
        print(f"{number}) {name}")
    choice = input("Pick a stock by number: ").strip()
    try:
        number = int(choice)
    except ValueError:
        print("Please type a number.")
        return None
    if number < 1 or number > len(df.index):
        print("That stock doesn't exist.")
        return None
    return df.index[number - 1]


def ask_amount():
    amount = input("How many shares? ").strip()
    try:
        return int(amount)
    except ValueError:
        print("Please type a whole number.")
        return 0


def buy(df, cash, stock_name, amount):
    if stock_name not in df.index:
        print("That stock doesn't exist.")
        return cash

    if amount <= 0:
        print("Amount must be a positive number.")
        return cash

    price = int(df.loc[stock_name, "Price"])
    cost = price * amount

    if cost > cash:
        print("You are out of moneyy, thus can't buy this stock.")
        return cash

    df.loc[stock_name, "Owned"] += amount
    cash = cash - cost
    print(f"Bought {amount} of {stock_name}!")
    return cash


def sell(df, cash, stock_name, amount):
    if stock_name not in df.index:
        print("That stock doesn't exist.")
        return cash

    if amount <= 0:
        print("Amount must be a positive number.")
        return cash

    owned = int(df.loc[stock_name, "Owned"])
    if amount > owned:
        print(f"You only own {owned} of {stock_name}.")
        return cash

    price = int(df.loc[stock_name, "Price"])
    df.loc[stock_name, "Owned"] -= amount
    cash = cash + price * amount
    print(f"Sold {amount} of {stock_name}!")
    return cash


def play_day(df, cash, day, history, events):
    """Lets the player do things today. Returns (cash, wants_to_quit)."""
    while True:
        print("1) Buy   2) Sell   3) Skip to next day   4) Quit")
        choice = input("What do you want to do? ").strip()

        if choice == "1":
            stock_name = ask_stock(df)
            if stock_name is not None:
                cash = buy(df, cash, stock_name, ask_amount())
            print()
            show_news(events)
            show_market(df, cash, day, history)

        elif choice == "2":
            stock_name = ask_stock(df)
            if stock_name is not None:
                cash = sell(df, cash, stock_name, ask_amount())
            print()
            show_news(events)
            show_market(df, cash, day, history)

        elif choice == "3":
            return cash, False

        elif choice == "4":
            return cash, True

        else:
            print("Please type 1, 2, 3 or 4.")


def show_result(df, cash):
    shares_value = int((df["Price"] * df["Owned"]).sum())
    net_worth = cash + shares_value
    profit = net_worth - STARTING_CASH
    ratio = net_worth / STARTING_CASH

    if ratio >= 3:
        rank = "Meme Lord"
    elif ratio >= 1.5:
        rank = "Stock Wizard"
    elif ratio >= 1:
        rank = "Okay Investor"
    elif ratio >= 0.5:
        rank = "Rookie"
    else:
        rank = "Broke Banana"

    print()
    print("=" * 60)
    print("GAME OVER")
    print(f"Cash: {cash:,} Won")
    print(f"Value of your shares: {shares_value:,} Won")
    print(f"Net worth: {net_worth:,} Won ({profit:+,} Won)")
    print(f"Your rank: {rank}")
    print("=" * 60)


def main():
    df = pd.DataFrame(stocks)
    df = df.set_index("Available Stock")
    df["Owned"] = 0

    history = {name: [int(price)] for name, price in df["Price"].items()}

    cash = STARTING_CASH
    day = 1

    show_title()

    while day <= TOTAL_DAYS:
        events = pick_news()
        show_news(events)
        show_market(df, cash, day, history)
        cash, wants_to_quit = play_day(df, cash, day, history, events)
        if wants_to_quit:
            break

        apply_news(df, events)
        update_prices(df)
        for name in df.index:
            history[name].append(int(df.loc[name, "Price"]))

        show_recap(df, history, events)
        day += 1

    show_result(df, cash)
    print("Have a nice day, Tataaa")


main()