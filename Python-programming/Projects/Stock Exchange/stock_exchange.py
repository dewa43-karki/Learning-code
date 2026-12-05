import random
import pandas as pd
import numpy as np

STARTING_CASH = 10000
TOTAL_DAYS = 15

stocks = {
    "Available Stock": ["RamyeonCorp", "HussHuss", "'How's life going on?'", "GTA World", "Exam Panic Co", "Sweater_dec3 Corp"],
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

    ("GTA World", "Girlfriends worldwide are furious: their boyfriends do the 'bare minimum' while Jason does everything for Lucia.", 0.30),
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
    print("-" * 95)
    print(f"                                            STOCK EXCHANGE                            ")
    print()
    print()
    print("Welcome to the Stock Exchange, where you'll learn about stock in a funnier way..")
    print()
    print("The rules here are simplyyy easyyy!")
    print()
    rules = [
        f"You start with {STARTING_CASH:,} Won.",
        "Each day, a news headline hits the market and changes the stock prices.",
        "Buy low and sell high. Watch the news and choose wisely.",
        f"The game lasts {TOTAL_DAYS} days. At the end, your net worth decides your rank."]
    for position, rule in enumerate(rules, start=1):
        print(f"{position}. {rule}")
    print()


def show_market(df, cash, day):
    print("-" * 60)
    print(f"Day {day}/{TOTAL_DAYS}")
    print(f"Cash: {cash:,} Won")
    print()
    print(df)
    print()


def update_prices(df):
    changes = np.random.normal(0, df["Volatility"])
    df["Price"] = (df["Price"] * (1 + changes)).clip(lower=1).round().astype(int)


def pick_news(df):
    stock = random.choice(list(df.index))
    headline, effect = random.choice(news_events)
    new_price = df.loc[stock, "Price"] * (1 + effect)
    df.loc[stock, "Price"] = max(1, round(new_price))
    print(f"NEWS: {headline.format(stock=stock)} ({effect:+.0%})")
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

    price = df.loc[stock_name, "Price"]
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

    owned = df.loc[stock_name, "Owned"]
    if amount > owned:
        print(f"You only own {owned} of {stock_name}.")
        return cash

    price = df.loc[stock_name, "Price"]
    df.loc[stock_name, "Owned"] -= amount
    cash = cash + price * amount
    print(f"Sold {amount} of {stock_name}!")
    return cash


def play_day(df, cash, day):
    """Lets the player do things today. Returns (cash, wants_to_quit)."""
    while True:
        print("1) Buy   2) Sell   3) Skip to next day   4) Quit")
        choice = input("What do you want to do? ").strip()

        if choice == "1":
            stock_name = ask_stock(df)
            if stock_name is not None:
                cash = buy(df, cash, stock_name, ask_amount())
            print()
            show_market(df, cash, day)

        elif choice == "2":
            stock_name = ask_stock(df)
            if stock_name is not None:
                cash = sell(df, cash, stock_name, ask_amount())
            print()
            show_market(df, cash, day)

        elif choice == "3":
            return cash, False

        elif choice == "4":
            return cash, True

        else:
            print("Please type 1, 2, 3 or 4.")


def show_result(df, cash):
    net_worth = cash + (df["Price"] * df["Owned"]).sum()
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
    print(f"Value of your shares: {(df['Price'] * df['Owned']).sum():,} Won")
    print(f"Net worth: {net_worth:,} Won ({profit:+,} Won)")
    print(f"Your rank: {rank}")
    print("=" * 60)


def main():
    df = pd.DataFrame(stocks)
    df = df.set_index("Available Stock")
    df["Owned"] = 0

    cash = STARTING_CASH
    day = 1

    show_title()

    while day <= TOTAL_DAYS:
        pick_news(df)
        show_market(df, cash, day)
        cash, wants_to_quit = play_day(df, cash, day)
        if wants_to_quit:
            break
        update_prices(df)
        day += 1

    show_result(df, cash)
    print("Have a nice day, Tataaa")


main()