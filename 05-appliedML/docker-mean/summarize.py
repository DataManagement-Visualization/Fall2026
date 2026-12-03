import csv
from statistics import mean

with open("scores.csv", newline="", encoding="utf-8") as source:
    scores = [float(row["mean_cv_accuracy"]) for row in csv.DictReader(source)]

print(f"Mean validation accuracy ({len(scores)} candidates): {mean(scores):.1%}")
