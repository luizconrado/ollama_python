import sys

import ollama

# NOTE: This script currently does not work, because the model below is not installed.
# To use it, install the model first: ollama pull nomic-embed-text
MODEL = 'nomic-embed-text:latest'

try:
    embeddings = ollama.embeddings(model=MODEL,
                                   prompt="What advantages do I have with this card? You enjoy the same benefits as with "
                                          "our fee-free Mastercard Gold from Advanzia: No annual fee, No foreign "
                                          "transaction fee (usually up to 3% at other banks), No fee for cash withdrawals, "
                                          "The card can be used worldwide at over 36 million acceptance points for "
                                          "cashless payments, Up to 7 weeks interest-free payment period on your "
                                          "purchases, Flexible repayment options, Free travel insurance, Discounts on "
                                          "travel bookings and car rentals, Free 24-hour customer service. Additional "
                                          "benefits may be offered by each partner company individually. For more "
                                          "information, please contact the respective partner directly or visit "
                                          "their website.")
except ollama.ResponseError as e:
    if e.status_code != 404:  # 404 means the model is not installed
        raise
    sys.exit(f"This script cannot run: the model '{MODEL}' is not installed.\n"
             "Install it with: ollama pull nomic-embed-text")

print(embeddings)
