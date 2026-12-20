
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Step 1: Create DataFrame of 20 students

data = {
    "Student": [
        "Rahul", "Amit", "Priya", "Neha", "Rohan",
        "Sneha", "Karan", "Pooja", "Vikas", "Anjali",
        "Arjun", "Simran", "Ravi", "Meena", "Akash",
        "Nisha", "Varun", "Komal", "Sahil", "Riya"
    ],

    "Maths": [
        85, 72, 90, 65, 88, 95, 55, 76, 82, 78,
        89, 67, 74, 92, 81, 59, 86, 70, 93, 80
    ],

    "Physics": [
        80, 75, 88, 60, 85, 92, 58, 79, 84, 82,
        91, 69, 77, 89, 83, 62, 87, 73, 95, 78
    ],

    "Chemistry": [
        78, 70, 85, 68, 90, 94, 52, 75, 80, 85,
        87, 65, 72, 91, 79, 60, 88, 71, 92, 82
    ],

    "English": [
        88, 80, 92, 72, 85, 90, 60, 82, 86, 80,
        93, 75, 78, 95, 84, 65, 89, 77, 91, 83
    ],

    "Computer": [
        95, 85, 98, 70, 92, 96, 65, 88, 90, 87,
        97, 72, 81, 94, 89, 68, 93, 79, 96, 85
    ]
}

df = pd.DataFrame(data)

print("----- Student DataFrame -----")
print(df)


# Step 2: Calculate subject averages

subjects = [
    "Maths", "Physics", "Chemistry",
    "English", "Computer"
]

subject_avg = df[subjects].mean()

print("\n----- Subject Average Marks -----")
print(subject_avg)


# Step 3: Calculate total scores

df["Total"] = df[subjects].sum(axis=1)

# Maximum marks = 500
df["Percentage"] = (df["Total"] / 500) * 100

print("\n----- Total and Percentage -----")
print(df[["Student", "Total", "Percentage"]])


# Step 4: Assign grade categories

def calculate_grade(percentage):

    if percentage >= 90:
        return "A"

    elif percentage >= 80:
        return "B"

    elif percentage >= 70:
        return "C"

    elif percentage >= 60:
        return "D"

    else:
        return "F"


df["Grade"] = df["Percentage"].apply(calculate_grade)

print("\n----- Final Student Results -----")
print(df[["Student", "Total", "Percentage", "Grade"]])


# Step 5: Grade distribution

grade_count = df["Grade"].value_counts().sort_index()

print("\n----- Grade Distribution -----")
print(grade_count)


# Step 6: Bar Chart - Average Marks per Subject

plt.figure(figsize=(10, 6))

bars = plt.bar(
    subject_avg.index,
    subject_avg.values,
    color=["blue", "green", "orange", "red", "purple"],
    edgecolor="black",
    label="Average Marks"
)

# Add value labels
for bar in bars:

    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 0.5,
        f"{height:.2f}",
        ha="center"
    )

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.ylim(0, 110)
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.savefig("bar_chart.png", dpi=300)

plt.show()


# Step 7: Pie Chart - Grade Distribution

plt.figure(figsize=(8, 8))

explode = [0.1 if grade == grade_count.idxmax()
           else 0 for grade in grade_count.index]

plt.pie(
    grade_count.values,
    labels=grade_count.index,
    autopct="%1.1f%%",
    explode=explode,
    shadow=True,
    startangle=90
)

plt.title("Percentage Grade Distribution")

plt.legend(
    grade_count.index,
    title="Grades",
    loc="best"
)

plt.tight_layout()

plt.savefig("pie_chart.png", dpi=300)

plt.show()


# Step 8: Histogram - Overall Percentage Distribution

plt.figure(figsize=(10, 6))

plt.hist(
    df["Percentage"],
    bins=8,
    color="skyblue",
    edgecolor="black",
    label="Students"
)

plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")

plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.savefig("histogram.png", dpi=300)

plt.show()


# Step 9: Display final statistics

print("\n----- Overall Statistics -----")

print("Total Students:", len(df))

print("Class Average Percentage:",
      df["Percentage"].mean())

print("Highest Percentage:",
      df["Percentage"].max())

print("Lowest Percentage:",
      df["Percentage"].min())

print("\nAll three charts saved successfully!")
