import json
import matplotlib.pyplot as plt
import glob
import os
# Get all JSON result files
json_files = glob.glob("cnf_small results\\results_pop*_tour*_mut*.json")  # Adjust pattern if needed

data = []
labels = []

# Read data from each file
for file in json_files:
    with open(file, "r") as f:
        results = json.load(f)
        best_fitness_scores = [entry["best_fitness"] for entry in results]  # Extract fitness values
        data.append(best_fitness_scores)
    filename = os.path.basename(file).replace(".json", "")
    filename = filename.replace("results", "")
    # Use filename (without .json) as label
    labels.append(filename.replace("_", " "))

# Create box plot
plt.figure(figsize=(12, 6))
plt.boxplot(data, labels=labels, patch_artist=True)

# Customize plot
plt.xticks(rotation=45, ha="right")  # Rotate x-axis labels
plt.xlabel("Hyperparameter Configuration")
plt.ylabel("Best Fitness Score")
plt.title("Box Plot of Best Fitness Scores Across 8 Experiments")
plt.grid(axis="y", linestyle="--", alpha=0.7)

# Show plot
plt.tight_layout()
plt.show()