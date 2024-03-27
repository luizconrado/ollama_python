import ollama

embeddings = ollama.embeddings(model='nomic-embed-text:latest',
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

print(embeddings)
