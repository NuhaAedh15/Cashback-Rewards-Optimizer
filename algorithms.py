from itertools import product
import time

categories = ["Groceries", "Dining", "Gas", "Travel", "Online Shopping", "Other"]
amounts = {
    "Groceries": 600,
    "Dining": 400,
    "Gas": 200,
    "Travel": 300,
    "Online Shopping": 500,
    "Other": 800
}

cards = {
    "Card1": {"rates": {"Groceries": 0.06, "Dining": 0.02, "Gas": 0.03, "Travel": 0.015, "Online Shopping": 0.03, "Other": 0.015}, "limit": 1500},
    "Card2": {"rates": {"Groceries": 0.05, "Dining": 0.03, "Gas": 0.02, "Travel": 0.05, "Online Shopping": 0.02, "Other": 0.015}, "limit": 700},
    "Card3": {"rates": {"Groceries": 0.02, "Dining": 0.05, "Gas": 0.04, "Travel": 0.02, "Online Shopping": 0.05, "Other": 0.01}, "limit": 2500},
    "Card4": {"rates": {"Groceries": 0.015, "Dining": 0.02, "Gas": 0.02, "Travel": 0.04, "Online Shopping": 0.02, "Other": 0.02}, "limit": 3500}
}

# Brute-Force Algorithm (Optimal)
def brute_force_max_cashback(categories, amounts, cards):
    card_names = list(cards.keys())
    max_cashback = 0
    best_assignment = None

    for assignment in product(card_names, repeat=len(categories)):
        card_spending = {card: 0 for card in card_names}
        valid = True
        total_cashback = 0

        for idx, cat in enumerate(categories):
            card = assignment[idx]
            amount = amounts[cat]
            if card_spending[card] + amount > cards[card]["limit"]:
                valid = False
                break
            card_spending[card] += amount
            total_cashback += amount * cards[card]["rates"][cat]

        if valid and total_cashback > max_cashback:
            max_cashback = total_cashback
            best_assignment = assignment

    assignment_dict = {cat: best_assignment[i] for i, cat in enumerate(categories)} if best_assignment else {}
    return max_cashback, assignment_dict

# Dynamic Programming (Corrected Backtracking)
def dp_max_cashback(categories, amounts, cards):
    card_names = list(cards.keys())
    n = len(categories)
    
    # DP table: dp[i][state] = max cashback for first i categories with "state" spending
    dp = [{} for _ in range(n + 1)]
    dp[0][tuple(0 for _ in card_names)] = 0  # Base case

    for i in range(n):
        cat = categories[i]
        amount = amounts[cat]
        for state in list(dp[i].keys()):  # Iterate over existing states
            current_cashback = dp[i][state]
            # Try assigning this category to each card
            for card_idx, card in enumerate(card_names):
                new_state = list(state)
                new_state[card_idx] += amount
                # Check card limit
                if new_state[card_idx] > cards[card]["limit"]:
                    continue
                new_state_tuple = tuple(new_state)
                new_cashback = current_cashback + amount * cards[card]["rates"][cat]
                # Update DP table
                if new_state_tuple not in dp[i+1] or new_cashback > dp[i+1][new_state_tuple]:
                    dp[i+1][new_state_tuple] = new_cashback

    if not dp[n]:
        return 0, {}
    # Find the state with maximum cashback
    max_state = max(dp[n], key=lambda k: dp[n][k])
    max_cashback = dp[n][max_state]
    # Backtrack to find assignments
    assignment = {}
    current_state = max_state
    for i in reversed(range(n)):
        cat = categories[i]
        amount = amounts[cat]
        # Find which card was used for this category
        for card_idx, card in enumerate(card_names):
            prev_state = list(current_state)
            prev_state[card_idx] -= amount
            if prev_state[card_idx] < 0:
                continue
            prev_state_tuple = tuple(prev_state)
            if prev_state_tuple in dp[i]:
                expected_cashback = dp[i][prev_state_tuple] + amount * cards[card]["rates"][cat]
                if expected_cashback == dp[i+1][current_state]:
                    assignment[cat] = card
                    current_state = prev_state_tuple
                    break
    return max_cashback, assignment

def print_results(title, cashback, assignment, time_taken):
    print(f"\n{'-'*40}")
    print(f" {title}")
    print(f"{'-'*40}")
    print("{:<20} | {:<10} | {:<10}".format("Category", "Card Used", "Cashback"))
    print("-"*45)
    for cat in categories:
        card = assignment.get(cat, "N/A")
        rate = cards[card]["rates"][cat] if card != "N/A" else 0
        cb = amounts[cat] * rate
        print("{:<20} | {:<10} | ${:<8.2f}".format(cat, card, cb))
    print("-"*45)
    print(f" Time: {time_taken:.4f}s |  Total Cashback: ${cashback:.2f}")
    print("-"*40)

# Run Algorithms
if __name__ == "__main__":
    start = time.time()
    bf_cashback, bf_assignment = brute_force_max_cashback(categories, amounts, cards)
    bf_time = time.time() - start

    start = time.time()
    dp_cashback, dp_assignment = dp_max_cashback(categories, amounts, cards)
    dp_time = time.time() - start

    print_results("Brute-Force Result", bf_cashback, bf_assignment, bf_time)
    print_results("Dynamic Programming Result", dp_cashback, dp_assignment, dp_time)

