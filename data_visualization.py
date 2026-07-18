import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("titanic.csv")

# 1. Survival Count
plt.figure(figsize=(6,4))
data["Survived"].value_counts().plot(kind="bar")
plt.title("Survival Count")
plt.xlabel("Survived")
plt.ylabel("Count")
plt.show()

# 2. Gender Distribution
plt.figure(figsize=(6,4))
data["Sex"].value_counts().plot(kind="bar")
plt.title("Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.show()

# 3. Passenger Class Distribution
plt.figure(figsize=(6,4))
data["Pclass"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Passenger Class Distribution")
plt.ylabel("")
plt.show()

# 4. Age Distribution
plt.figure(figsize=(6,4))
plt.hist(data["Age"].dropna(), bins=20)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()

# 5. Fare Distribution
plt.figure(figsize=(6,4))
plt.boxplot(data["Fare"])
plt.title("Fare Distribution")
plt.ylabel("Fare")
plt.show()