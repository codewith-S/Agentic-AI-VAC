import pandas as pd
from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv("User_Data.csv")

# ✅ Step 1: Show full data
print("\n--- Full Dataset ---")
print(df)

# Features and target
X = df[['Age']]
y = df['EstimatedSalary']

# Train model
model = LinearRegression()
model.fit(X, y)

# ✅ Step 2: Take input from user
age = int(input("\nEnter age to predict salary: "))

# ✅ Step 3: Predict
input_data = pd.DataFrame([[age]], columns=['Age'])
predicted_salary = model.predict(input_data)

# ✅ Step 4: Show result
print(f"\nPredicted Salary for age {age}: {predicted_salary[0]:.2f}")