# ============================================================
# Stock Portfolio Tracker
# Internship Task 2
# ============================================================

# Hardcoded dictionary containing stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 420,
    "GOOGL": 170,
    "AMZN": 190
}


def display_available_stocks():
    """Display the available stocks and their prices."""

    print("\nAvailable stocks:")

    for stock, price in stock_prices.items():
        print(f"  {stock}: ${price:.2f}")


def get_quantity():
    """Ask the user for a valid positive quantity."""

    while True:

        try:
            quantity = int(input("Enter quantity: "))

            if quantity > 0:
                return quantity

            print("Quantity must be greater than 0.")

        except ValueError:
            print("Please enter a valid whole number.")


def save_to_file(portfolio, total_investment):
    """Save the portfolio report into portfolio.txt."""

    with open("portfolio.txt", "w", encoding="utf-8") as file:

        file.write("STOCK PORTFOLIO REPORT\n")
        file.write("======================\n\n")

        for item in portfolio:

            file.write(f"Stock: {item['stock']}\n")
            file.write(f"Price per share: ${item['price']:.2f}\n")
            file.write(f"Quantity: {item['quantity']}\n")
            file.write(f"Investment: ${item['investment']:.2f}\n")
            file.write("----------------------\n")

        file.write(
            f"TOTAL INVESTMENT: ${total_investment:.2f}\n"
        )


def main():

    # List to store the user's portfolio
    portfolio = []

    # Start total investment at zero
    total_investment = 0.0

    print("=" * 45)
    print("          STOCK PORTFOLIO TRACKER")
    print("=" * 45)

    display_available_stocks()

    print("\nEnter the stocks you own.")
    print("Type 'done' when you have finished.\n")


    # Main input loop
    while True:

        stock_name = input("Enter stock symbol: ").strip().upper()


        # Finish entering stocks
        if stock_name == "DONE":
            break


        # Check if the stock exists
        if stock_name not in stock_prices:

            print(
                "Stock not found. "
                "Please choose a stock from the list."
            )

            continue


        # Get quantity from user
        quantity = get_quantity()


        # Get price from dictionary
        price = stock_prices[stock_name]


        # Calculate investment
        investment = price * quantity


        # Store the stock information
        portfolio.append({
            "stock": stock_name,
            "price": price,
            "quantity": quantity,
            "investment": investment
        })


        # Add investment to total
        total_investment += investment


        print(
            f"Added {quantity} share(s) of {stock_name}. "
            f"Value: ${investment:.2f}\n"
        )


    # Check if portfolio is empty
    if not portfolio:

        print("\nNo stocks were added.")
        print("Program finished.")

        return


    # Display portfolio summary
    print("\n" + "=" * 45)
    print("             PORTFOLIO SUMMARY")
    print("=" * 45)


    for item in portfolio:

        print(
            f"{item['stock']:<6} "
            f"Price: ${item['price']:>7.2f}  "
            f"Quantity: {item['quantity']:>4}  "
            f"Value: ${item['investment']:>9.2f}"
        )


    print("-" * 45)

    print(
        f"TOTAL INVESTMENT: ${total_investment:.2f}"
    )

    print("=" * 45)


    # Save the result to a text file
    save_to_file(
        portfolio,
        total_investment
    )


    print("\nPortfolio saved successfully to portfolio.txt")


# start the program
if __name__ == "__main__":
    main()