# Machine Learning Lab - Practice Codes

## Problem 01: Write a Python Program to Create and Write a .csv File using csv and Pandas Module

```python
import csv
import pandas as pd

rows = [["ID", "Name", "Marks"], [1, "Rahim", 78], [2, "Karim", 85], [3, "Sumi", 92]]

# (a) Using the csv module
with open("students_csv.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)

# (b) Using pandas
df = pd.DataFrame(rows[1:], columns=rows[0])
df.to_csv("students_pd.csv", index=False)

print("--- File written by csv module ---")
print(open("students_csv.csv").read())
print("--- File read back by pandas ---")
print(pd.read_csv("students_pd.csv"))
```

## Problem 02: Write a Python Program to Compute (i) Central Tendency Measures: Mean, Median, Mode (ii) Measure of Dispersion: Variance, Standard Deviation

```python
import statistics as st

data = [4, 8, 6, 5, 3, 8, 9, 5, 8]
print("Data               :", data)
print("Mean               :", round(st.mean(data), 3))
print("Median             :", st.median(data))
print("Mode               :", st.mode(data))
print("Population variance:", round(st.pvariance(data), 3))
print("Sample variance    :", round(st.variance(data), 3))
print("Population std dev :", round(st.pstdev(data), 3))
print("Sample std dev     :", round(st.stdev(data), 3))
```

## Problem 03: Study of Python Basic Libraries such as Statistics, Math, Numpy and Scipy

```python
import statistics, math
import numpy as np
from scipy import stats, linalg

x = [2, 4, 4, 4, 5, 5, 7, 9]
print("statistics.mean  :", statistics.mean(x))
print("statistics.stdev :", round(statistics.stdev(x), 3))
print("math.sqrt(16)    :", math.sqrt(16), "| factorial(5):", math.factorial(5), "| pi:", round(math.pi, 4))

a = np.array([[1, 2], [3, 4]])
print("numpy sum, mean  :", a.sum(), a.mean())
print("numpy a @ a      :\n", a @ a)
print("scipy det(a)     :", round(linalg.det(a), 2))
print("scipy z-scores   :", stats.zscore(x).round(2))
t, p = stats.ttest_1samp(x, 4)
print("t-test (mu=4)    : t = %.3f, p = %.3f" % (t, p))
```

## Problem 04: Study of Python Libraries for ML application such as Pandas and Matplotlib

```python
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.DataFrame({"Month": ["Jan", "Feb", "Mar", "Apr"],
                   "Sales": [120, 150, 90, 180],
                   "Profit": [20, 35, 10, 50]})
print(df)
print("\nColumn means:\n", df[["Sales", "Profit"]].mean())

fig, ax = plt.subplots(1, 2, figsize=(9, 3.5))
ax[0].plot(df["Month"], df["Sales"], marker="o")
ax[0].set_title("Line: Monthly Sales")
ax[1].bar(df["Month"], df["Profit"], color="seagreen")
ax[1].set_title("Bar: Monthly Profit")
plt.tight_layout()
plt.savefig("fig04.png", dpi=150)
print("\nFigure saved as fig04.png")
```

## Problem 05: Exploring and Inspecting Datasets Using Pandas

```python
import pandas as pd

df = pd.DataFrame({
    "Name": ["Ana", "Bob", "Cara", "Dev", "Eli", "Fay", "Gus", "Hana"],
    "Age":  [21, 22, 20, 23, 22, 21, 24, 20],
    "Dept": ["CSE", "EEE", "CSE", "BBA", "CSE", "EEE", "BBA", "CSE"],
    "CGPA": [3.60, 3.25, 3.80, 2.90, 3.45, 3.10, 3.00, 3.95]})

print(df.head(3))
print("\nShape:", df.shape)
print()
df.info()
print("\n", df.describe().round(2))
print("\n", df["Dept"].value_counts())
```

## Problem 06: Missing Data Management and Dataset Cleaning

```python
import pandas as pd
import numpy as np

df = pd.DataFrame({"Name": ["A", "B", "C", "D", "D"],
                   "Age":  [22, np.nan, 24, 21, 21],
                   "City": ["Dhaka", "Mymensingh", None, "Dhaka", "Dhaka"],
                   "CGPA": [3.5, 3.2, np.nan, 3.8, 3.8]})
print("Original data:\n", df)
print("\nMissing values per column:\n", df.isnull().sum())

df = df.drop_duplicates()                              # remove duplicate rows
df["Age"] = df["Age"].fillna(df["Age"].mean())         # numeric -> mean
df["CGPA"] = df["CGPA"].fillna(df["CGPA"].median())    # numeric -> median
df["City"] = df["City"].fillna(df["City"].mode()[0])   # categorical -> mode

print("\nCleaned data:\n", df)
print("\nTotal missing values after cleaning:", df.isnull().sum().sum())
```

## Problem 07: Text Feature Engineering for SMS Spam Detection

```python
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

sms = pd.DataFrame({
    "text": ["WIN a FREE prize now! Call 0800123456",
             "Are we meeting at 5 pm today?",
             "URGENT! Claim your $1000 reward",
             "Ok see you at class tomorrow"],
    "label": ["spam", "ham", "spam", "ham"]})

# Hand-crafted features
sms["length"] = sms["text"].str.len()
sms["digits"] = sms["text"].str.count(r"\d")
sms["upper_words"] = sms["text"].apply(lambda t: sum(w.isupper() for w in t.split()))
sms["has_exclaim"] = sms["text"].str.contains("!").astype(int)
print(sms.drop(columns="text"))

# Bag-of-words and TF-IDF
cv = CountVectorizer(stop_words="english")
X = cv.fit_transform(sms["text"].str.lower())
print("\nVocabulary:", list(cv.get_feature_names_out()))
print("Count matrix:\n", X.toarray())
tfidf = TfidfVectorizer(stop_words="english").fit_transform(sms["text"])
print("TF-IDF matrix shape:", tfidf.shape)
```

## Problem 08: Correlation-Based Feature Selection

```python
import pandas as pd

df = pd.DataFrame({"hours":      [2, 4, 6, 8, 10, 12],
                   "attendance": [60, 65, 72, 80, 88, 95],
                   "sleep":      [8, 5, 7, 6, 8, 6],
                   "hours_min":  [120, 240, 360, 480, 600, 720],   # duplicate of hours
                   "score":      [45, 52, 60, 70, 78, 90]})
corr = df.corr()
target_corr = corr["score"].drop("score")
print("Correlation with target:\n", target_corr.round(3))

# Keep features with |r| > 0.3, then drop redundant ones (|r| >= 0.95 with a kept feature)
ranked = target_corr.abs()[target_corr.abs() > 0.3].sort_values(ascending=False).index
final = []
for f in ranked:
    if all(abs(corr.loc[f, g]) < 0.95 for g in final):
        final.append(f)
print("\nSelected features:", final)
```

## Problem 09: Discovering the Most Relevant Features Using Chi-Square Feature Selection

```python
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.feature_selection import SelectKBest, chi2

X, y = load_iris(return_X_y=True, as_frame=True)
sel = SelectKBest(chi2, k=2).fit(X, y)
res = pd.DataFrame({"feature": X.columns, "chi2": sel.scores_.round(2),
                    "p_value": sel.pvalues_.round(6)})
print(res.sort_values("chi2", ascending=False).to_string(index=False))
print("\nTop-2 features:", list(X.columns[sel.get_support()]))
```

## Problem 10: Uncovering Hidden Feature–Target Relationships Using Mutual Information

```python
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.feature_selection import mutual_info_classif

X, y = load_iris(return_X_y=True, as_frame=True)
mi = mutual_info_classif(X, y, random_state=0)
print(pd.Series(mi, index=X.columns).round(3).sort_values(ascending=False))
```

## Problem 11: Feature Scaling with Min-Max Normalization — Transforming Data to a Common Range

```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

df = pd.DataFrame({"age": [20, 25, 30, 40, 60], "salary": [20000, 35000, 50000, 80000, 120000]})
scaled = pd.DataFrame(MinMaxScaler().fit_transform(df), columns=df.columns)
print("Original:\n", df)
print("\nScaled to [0, 1]:\n", scaled.round(3))

# Manual check for age = 30:  (30 - 20) / (60 - 20)
print("\nManual check, age 30 ->", (30 - 20) / (60 - 20))
```

## Problem 12: Train–Test Data Splitting for Reliable Machine Learning Evaluation

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
import numpy as np

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

print("Full data  :", X.shape)
print("Train set  :", X_train.shape, "| Test set:", X_test.shape)
print("Train class counts:", np.bincount(y_train))
print("Test class counts :", np.bincount(y_test))
```

## Problem 13: Impact of Train–Test Split Ratios on Machine Learning Performance

```python
import pandas as pd
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier

X, y = load_wine(return_X_y=True)
rows = []
for ts in [0.1, 0.2, 0.3, 0.4, 0.5, 0.7]:
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=ts, random_state=42, stratify=y)
    model = make_pipeline(StandardScaler(), KNeighborsClassifier()).fit(Xtr, ytr)
    rows.append([f"{int((1-ts)*100)}:{int(ts*100)}", len(Xtr), len(Xte),
                 round(model.score(Xtr, ytr), 3), round(model.score(Xte, yte), 3)])
print(pd.DataFrame(rows, columns=["Train:Test", "n_train", "n_test",
                                  "Train acc", "Test acc"]).to_string(index=False))
```

## Problem 14: Simple Linear Regression: Predict Salary from Experience

```python
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error

exp = np.array([1, 2, 3, 4, 5, 6, 7, 8]).reshape(-1, 1)          # years of experience
sal = np.array([30, 35, 41, 46, 52, 57, 63, 68])                 # salary (thousand BDT)

model = LinearRegression().fit(exp, sal)
pred = model.predict(exp)
print("Slope (m)     : %.3f" % model.coef_[0])
print("Intercept (c) : %.3f" % model.intercept_)
print("R^2 score     : %.4f" % r2_score(sal, pred))
print("MSE           : %.4f" % mean_squared_error(sal, pred))
print("Predicted salary for 10 years: %.1f thousand" % model.predict([[10]])[0])
```

## Problem 15: Linear Regression: Predict House Price

```python
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

area = np.array([800, 950, 1100, 1250, 1400, 1600, 1750, 1900, 2100, 2300]).reshape(-1, 1)
price = np.array([40, 46, 55, 61, 70, 78, 86, 93, 104, 113])     # price in lakh BDT

Xtr, Xte, ytr, yte = train_test_split(area, price, test_size=0.3, random_state=1)
model = LinearRegression().fit(Xtr, ytr)
pred = model.predict(Xte)

print("Price = %.4f * area + %.3f" % (model.coef_[0], model.intercept_))
print("Test R^2 : %.4f" % r2_score(yte, pred))
print("Test MAE : %.3f lakh" % mean_absolute_error(yte, pred))
print("Predicted price of a 1800 sq.ft house: %.1f lakh" % model.predict([[1800]])[0])
```

## Problem 16: Multiple Regression: Predict Student Exam Score

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

df = pd.DataFrame({"study_hours": [2, 3, 4, 5, 6, 7, 8, 9, 10, 4],
                   "attendance": [60, 65, 70, 72, 80, 85, 88, 92, 95, 90],
                   "prev_score": [50, 55, 52, 60, 62, 70, 68, 75, 80, 58],
                   "exam_score": [48, 55, 59, 64, 71, 78, 82, 88, 94, 66]})
X, y = df.drop(columns="exam_score"), df["exam_score"]
model = LinearRegression().fit(X, y)

print("Intercept:", round(model.intercept_, 3))
for name, c in zip(X.columns, model.coef_):
    print(f"Coefficient of {name:12s}: {c:.3f}")
print("R^2:", round(r2_score(y, model.predict(X)), 4))
new = pd.DataFrame([[7, 85, 65]], columns=X.columns)
print("Predicted score (7 h, 85%, prev 65):", round(model.predict(new)[0], 1))
```

## Problem 17: Binary Classification: Pass/Fail Prediction

```python
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

hours = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 2.5, 5.5]).reshape(-1, 1)
passed = np.array([0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 1])          # 0 = Fail, 1 = Pass

clf = LogisticRegression().fit(hours, passed)
pred = clf.predict(hours)
print("Accuracy        :", accuracy_score(passed, pred))
print("Confusion matrix:\n", confusion_matrix(passed, pred))
for h in [3, 4.5, 8]:
    p = clf.predict_proba([[h]])[0, 1]
    print(f"Study {h} h -> P(pass) = {p:.2f} -> {'Pass' if p >= 0.5 else 'Fail'}")
```

## Problem 18: Logistic Regression: Predict Heart Disease

```python
import numpy as np, pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Illustrative synthetic patient data (replace with UCI 'heart.csv' for real use)
rng = np.random.default_rng(42)
n = 300
df = pd.DataFrame({"age": rng.integers(30, 75, n),
                   "chol": rng.normal(240, 40, n).round(),
                   "trestbps": rng.normal(130, 18, n).round(),
                   "thalach": rng.normal(150, 20, n).round()})
z = (0.06 * (df.age - 52) + 0.012 * (df.chol - 240)
     + 0.02 * (df.trestbps - 130) - 0.03 * (df.thalach - 150))
df["target"] = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)

X, y = df.drop(columns="target"), df["target"]
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
sc = StandardScaler().fit(Xtr)
clf = LogisticRegression().fit(sc.transform(Xtr), ytr)
pred = clf.predict(sc.transform(Xte))

print("Accuracy:", round(accuracy_score(yte, pred), 3))
print("Confusion matrix:\n", confusion_matrix(yte, pred))
print(classification_report(yte, pred, target_names=["No disease", "Disease"]))
new = pd.DataFrame([[62, 280, 150, 120]], columns=X.columns)
print("New patient risk probability: %.2f" % clf.predict_proba(sc.transform(new))[0, 1])
```

## Problem 19: Naïve Bayes: Email Spam Detection

```python
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

train = ["win a free prize now", "claim your free reward today", "urgent offer win cash now",
         "free entry cash prize", "limited offer click to win", "congratulations you won free gift",
         "meeting is at ten tomorrow", "please send the project report", "lunch with the team today",
         "can we discuss the assignment", "see you in class tomorrow", "the report is attached"]
labels = [1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0]                    # 1 = spam, 0 = ham
test = ["free cash prize waiting", "send me the report tomorrow", "win a free gift now", "class meeting today"]
y_test = [1, 0, 1, 0]

cv = CountVectorizer()
model = MultinomialNB().fit(cv.fit_transform(train), labels)
pred = model.predict(cv.transform(test))
proba = model.predict_proba(cv.transform(test))[:, 1]

for t, p, pr in zip(test, pred, proba):
    print(f"{t!r:34} -> {'SPAM' if p else 'HAM '}  (P(spam) = {pr:.2f})")
print("Accuracy:", accuracy_score(y_test, pred))
```

## Problem 20: Complete ML Pipeline: Student Performance Prediction. Compare performance of Logistic Regression, KNN, Decision Tree, Random Forest and SVM

```python
import numpy as np, pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, f1_score

# 1. Data (synthetic student records)
rng = np.random.default_rng(7)
n = 300
df = pd.DataFrame({"study_hours": rng.uniform(0, 10, n).round(1),
                   "attendance": rng.uniform(50, 100, n).round(),
                   "prev_gpa": rng.uniform(2.0, 4.0, n).round(2),
                   "assignments": rng.integers(0, 11, n)})
z = (0.45 * df.study_hours + 0.05 * df.attendance + 1.2 * df.prev_gpa + 0.2 * df.assignments - 11.5
     + rng.normal(0, 1.0, n))
df["pass"] = (z > 0).astype(int)

# 2. Split
X, y = df.drop(columns="pass"), df["pass"]
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# 3. Models (scaling inside the pipeline)
models = {"Logistic Regression": LogisticRegression(),
          "KNN": KNeighborsClassifier(),
          "Decision Tree": DecisionTreeClassifier(random_state=42),
          "Random Forest": RandomForestClassifier(random_state=42),
          "SVM": SVC()}
rows = []
for name, m in models.items():
    pipe = make_pipeline(StandardScaler(), m)
    cv = cross_val_score(pipe, Xtr, ytr, cv=5).mean()
    pipe.fit(Xtr, ytr)
    p = pipe.predict(Xte)
    rows.append([name, round(cv, 3), round(accuracy_score(yte, p), 3), round(f1_score(yte, p), 3)])
res = pd.DataFrame(rows, columns=["Model", "CV acc", "Test acc", "Test F1"])
print(res.sort_values("Test acc", ascending=False).to_string(index=False))
```