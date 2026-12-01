amount = float(input("Enter amount in USD: "))

# Exchange rates
usd_to_eur = 0.92
usd_to_gbp = 0.79

# convert currencies
euros = amount * usd_to_eur
pounds = amount * usd_to_gbp

# Display results
print(f"Amount in USD: ${amount:,.2f}")
print(f"Amount in EUR: €{euros:,.2f}")
print(f"Amount in GBP: £{pounds:,.2f}")
