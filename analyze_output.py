import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load the ranked candidates CSV
df = pd.read_csv("ranked_candidates.csv")

# (Safety check) show available columns
print("Columns in dataset:", df.columns)

# Step 2: Inspect first few rows
print("\nPreview of ranked candidates:")
print(df.head())

# Step 3: Ensure correct column exists
if 'score' not in df.columns:
    raise KeyError("Column 'score' not found in dataset. Check CSV file.")

# Step 4: Show summary statistics
print("\nScore statistics:")
print(df['score'].describe())

# Step 5: Display top 10 candidates
top_candidates = df.sort_values(by="score", ascending=False).head(10)

print("\nTop 10 candidates:")
print(top_candidates)

# Step 6: Plot histogram of scores
plt.figure(figsize=(8, 5))
plt.hist(df['score'], bins=10, edgecolor='black')
plt.title("Candidate Score Distribution")
plt.xlabel("Score")
plt.ylabel("Number of Candidates")
plt.show()

# Step 7: Save top candidates
top_candidates.to_csv("top_candidates.csv", index=False)
print("\nTop candidates saved as top_candidates.csv")