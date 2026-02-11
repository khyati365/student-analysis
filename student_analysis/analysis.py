import pandas as pd

# Load CSV file
df = pd.read_csv(r"C:\Users\khyat\OneDrive\Desktop\python\student_analysis\students.csv")

print("Dataset:")
print(df)
# Show first few rows
print("\nHead of dataset:")
print(df.head())

# Summary statistics
print("\nSummary:")
print(df.describe())
# Average marks per student
avg_marks = df.groupby("Name")["Marks"].mean()
print("\nAverage marks per student:")
print(avg_marks)

# Average marks per subject
avg_subject = df.groupby("Subject")["Marks"].mean()
print("\nAverage marks per subject:")
print(avg_subject)
# Students scoring above 80
high_scores = df[df["Marks"] > 80]
print("\nStudents scoring above 80:")
print(high_scores)

# Sort by marks
sorted_df = df.sort_values(by="Marks", ascending=False)
print("\nSorted by marks:")
print(sorted_df)
import matplotlib.pyplot as plt

# Bar chart of average marks per student
avg_marks.plot(kind="bar", title="Average Marks per Student")
plt.show()