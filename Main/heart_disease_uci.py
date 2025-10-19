import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ===============================
# 1️⃣ Load Dataset
# ===============================
dataset = pd.read_excel("HousePricePrediction.xlsx")

# Show first 5 rows
print(dataset.head(5))

# Show shape (rows, columns)
print("Dataset Shape:", dataset.shape)

# ===============================
# 2️⃣ Identify Column Types
# ===============================
obj = (dataset.dtypes == 'object')
object_cols = list(obj[obj].index)
print("Categorical variables:", len(object_cols))

int_ = (dataset.dtypes == 'int')
num_cols = list(int_[int_].index)
print("Integer variables:", len(num_cols))

fl = (dataset.dtypes == 'float')
fl_cols = list(fl[fl].index)
print("Float variables:", len(fl_cols))

# ===============================
# 3️⃣ Correlation Heatmap (Numerical Only)
# ===============================
numerical_dataset = dataset.select_dtypes(include=['number'])

plt.figure(figsize=(12, 6))
sns.heatmap(
    numerical_dataset.corr(),
    cmap='BrBG',
    fmt='.2f',
    linewidths=2,
    annot=True
)
plt.title("Correlation Between Numerical Features")
plt.show()

# ===============================
# 4️-Unique Values in Categorical Columns
# ===============================
unique_values = []
for col in object_cols:
    unique_values.append(dataset[col].unique().size)

plt.figure(figsize=(10, 6))
plt.title('No. of Unique Values in Categorical Features')
plt.xticks(rotation=90)
sns.barplot(x=object_cols, y=unique_values)
plt.show()

# ===============================
# 5️- Distribution of Each Categorical Feature
# ===============================
plt.figure(figsize=(18, 36))
plt.suptitle('Categorical Features: Distribution', fontsize=16)
plt.xticks(rotation=90)
index = 1

for col in object_cols:
    y = dataset[col].value_counts()
    plt.subplot(11, 4, index)
    plt.xticks(rotation=90)
    sns.barplot(x=list(y.index), y=y)
    plt.title(col)
    index += 1

plt.tight_layout()
plt.show()

# ===============================
# 6️-Data Cleaning
# ===============================
if 'Id' in dataset.columns:
    dataset.drop(['Id'], axis=1, inplace=True)

# Fill missing SalePrice with mean
if 'SalePrice' in dataset.columns:
    dataset['SalePrice'] = dataset['SalePrice'].fillna(dataset['SalePrice'].mean())

# Drop remaining null rows
new_dataset = dataset.dropna()

# Show remaining null values
print("Missing values after cleaning:\n", new_dataset.isnull().sum())

print("\n Data analysis completed successfully!")
