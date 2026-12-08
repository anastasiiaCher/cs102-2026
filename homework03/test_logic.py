import random

from life import GameOfLife

random.seed(1234)
life = GameOfLife((5, 5))
print("Текущее поколение:")
for row in life.curr_generation:
    print(row)

life.step()
print("\nСледующее поколение (должно совпасть с примером в задании):")
for row in life.curr_generation:
    print(row)
