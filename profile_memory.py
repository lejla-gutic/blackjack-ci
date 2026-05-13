import tracemalloc
from includes.playingcard import PlayingCard

def benchmark():
    cards = []
    for _ in range(200000):
        cards.append(PlayingCard(1, 0))
        cards.append(PlayingCard(13, 2))
        cards.append(PlayingCard(10, 1))
    return cards

tracemalloc.start()

cards = benchmark()

current, peak = tracemalloc.get_traced_memory()

print(f"Current memory usage: {current / 10**6:.2f} MB")
print(f"Peak memory usage: {peak / 10**6:.2f} MB")

snapshot = tracemalloc.take_snapshot()
top_stats = snapshot.statistics("lineno")

print("\n[ Top 10 memory usage ]")
for stat in top_stats[:10]:
    print(stat)

tracemalloc.stop()