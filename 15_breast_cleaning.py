# Separate Features and Target

X = df.drop('target', axis=1)

y = df['target']

# X contains input features
# y contains target/output column
# target = 0 -> Malignant
# target = 1 -> Benign


# Data Transformation using StandardScaler

scaler = StandardScaler()

X = scaler.fit_transform(X)

print("First 5 Rows of Scaled Data:\n")
print(X[:5])

# StandardScaler converts data into standard form
# Mean = 0
# Standard Deviation = 1


# Train Test Split

X_train, X_test, y_train, y_test = train_test_split(
    
    X,
    y,
    test_size=0.2,
    random_state=42
)

# 80% data used for training
# 20% data used for testing


# Logistic Regression Model

lr = LogisticRegression()

lr.fit(X_train, y_train)

pred1 = lr.predict(X_test)

acc1 = accuracy_score(y_test, pred1)

print("\nLogistic Regression Accuracy :", acc1)

# Logistic Regression predicts tumor type


# Naive Bayes Model

nb = GaussianNB()

nb.fit(X_train, y_train)

pred2 = nb.predict(X_test)

acc2 = accuracy_score(y_test, pred2)

print("\nNaive Bayes Accuracy :", acc2)

# GaussianNB creates Naive Bayes classifier


# Compare Accuracy

print("\nModel Comparison")

print("Logistic Regression :", acc1)

print("Naive Bayes :", acc2)

# Higher accuracy means better model


# Accuracy Comparison Graph

models = ['Logistic Regression', 'Naive Bayes']

accuracy = [acc1, acc2]

plt.bar(models, accuracy)

plt.ylabel("Accuracy")

plt.title("Model Comparison")

plt.show()