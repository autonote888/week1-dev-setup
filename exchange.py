# Program to convert Indonesian Rupiah (IDR) to Korean Won (KRW)
def main():
    try:
        rupiah = float(input("Amount in IDR: "))
        rate = float(input("Exchange rate (KRW per 1 IDR): "))
    except ValueError:
        print("Please enter valid numbers.")
        return

    if rupiah < 0 or rate <= 0:
        print("The amount must be non-negative and the exchange rate must be positive.")
        return

    won = rupiah * rate
    print(f"{rupiah:,.2f} IDR = {won:,.2f} KRW")
    print(f"Exchange rate used: 1 IDR = {rate} KRW")

if __name__ == "__main__":
    main()
