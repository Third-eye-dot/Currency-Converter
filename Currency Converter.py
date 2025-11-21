def convert_currency_fixed_rate():
    """
    Currency converter using fixed, hard-coded exchange rates.
    The rates are defined based on USD as the base currency.
    """
    
    # --- Fixed Exchange Rates (USD is the base currency) ---
    # These rates are for demonstration and are NOT real-time.
    RATES = {
        "USD": 1.0,    # 1 USD to USD
        "EUR": 0.92,   # 1 USD equals 0.92 EUR
        "GBP": 0.80,   # 1 USD equals 0.80 GBP
        "JPY": 150.0,  # 1 USD equals 150.0 JPY
        "CAD": 1.36,   # 1 USD equals 1.36 CAD
        "INR": 83.50   # 1 USD equals 83.50 INR
    }
    
    print("--- Simple Fixed-Rate Currency Converter ---")
    print("Available Currencies (Base is USD):", ", ".join(RATES.keys()))
    
    # 1. Get the Amount
    try:
        amount = float(input("\nEnter amount to convert: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    # 2. Get the Currencies
    base_curr = input("Enter base currency (e.g., USD): ").upper()
    target_curr = input("Enter target currency (e.g., EUR): ").upper()
    
    # 3. Validation
    if base_curr not in RATES or target_curr not in RATES:
        print("\nError: One or both currency codes are not available in the fixed rate list.")
        return

    # 4. Conversion Logic
    try:
        # Step A: Convert the base amount to the intermediate (fixed) base (USD)
        # Example: If base_curr is EUR, we calculate USD = amount / (EUR rate)
        amount_in_usd = amount / RATES[base_curr]
        
        # Step B: Convert the USD amount to the target currency
        # Example: USD amount * (EUR rate) = Final EUR amount
        converted_amount = amount_in_usd * RATES[target_curr]
        
        # 5. Output Result
        print(f"\n--- Conversion Result ---")
        print(f"Base Currency: **{base_curr}**")
        print(f"Target Currency: **{target_curr}**")
        print(f"Rate Used ({base_curr} to {target_curr}): **{RATES[target_curr] / RATES[base_curr]:.4f}**")
        print(f"Converted Amount: **{amount:.2f} {base_curr} = {converted_amount:.2f} {target_curr}**")
        print("-------------------------")

    except Exception as e:
        print(f"An unexpected error occurred during calculation: {e}")

if __name__ == "__main__":
    convert_currency_fixed_rate()
