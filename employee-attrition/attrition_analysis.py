# Employee Attrition Analysis - sample script
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score

df = pd.read_csv('employee_attrition_sample.csv')
print('Shape:', df.shape)
# Simple encoding
le = LabelEncoder()
for col in ['BusinessTravel','Department','EducationField','Gender','JobRole','OverTime','Attrition']:
    df[col] = le.fit_transform(df[col].astype(str))

X = df.drop(['EmployeeID','Attrition'], axis=1)
y = df['Attrition']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.4, random_state=42)
clf = RandomForestClassifier(random_state=42, n_estimators=50)
clf.fit(X_train, y_train)
preds = clf.predict(X_test)
print('Accuracy:', accuracy_score(y_test, preds))
print('\nClassification Report:\n', classification_report(y_test, preds))
