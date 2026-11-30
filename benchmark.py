import time
import random
import tracemalloc

from algorithms import (
    brute_force_max_cashback,
    dp_max_cashback,
    categories,
    amounts,
    cards
)

def generate_random_dataset(num_categories, num_cards):
    categories = [f"Category_{i}" for i in range(num_categories)]
    amounts = {cat: random.randint(100, 800) for cat in categories}
    cards = {}
    for i in range(num_cards):
        card_name = f"Card{i+1}"
        rates = {cat: round(random.uniform(0.01, 0.06), 3) for cat in categories}
        limit = random.randint(1000, 4000)
        cards[card_name] = {"rates": rates, "limit": limit}
    return categories, amounts, cards

def benchmark(categories, amounts, cards):
    tracemalloc.start()
    start = time.time()
    bf_cashback, bf_assignment = brute_force_max_cashback(categories, amounts, cards)
    bf_time = time.time() - start
    bf_mem = tracemalloc.get_traced_memory()[1]
    
    tracemalloc.reset_peak()
    start = time.time()
    dp_cashback, dp_assignment = dp_max_cashback(categories, amounts, cards)
    dp_time = time.time() - start
    dp_mem = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    
    correctness = abs(bf_cashback - dp_cashback) < 1e-4
    print(f"\nCategories: {len(categories)} | Cards: {len(cards)}")
    print(f"Brute-force => Time: {bf_time:.4f}s | Memory: {bf_mem/1024:.2f} KB | Cashback: ${bf_cashback:.2f}")
    print(f"DP          => Time: {dp_time:.4f}s | Memory: {dp_mem/1024:.2f} KB | Cashback: ${dp_cashback:.2f}")
    print(f"Correctness: {'PASS' if correctness else 'FAIL'}")

# Run tests
random.seed(42)  # For reproducibility
print("\n--- Dataset A (Small) ---")
cats, amts, crds = generate_random_dataset(3, 2)
benchmark(cats, amts, crds)

print("\n--- Dataset B (Medium - Your Case) ---")
benchmark(categories, amounts, cards)

print("\n--- Dataset C (Large) ---")
cats, amts, crds = generate_random_dataset(8, 5)
benchmark(cats, amts, crds)
