import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

print("All libraries imported successfully!")

# ============================================
# STEP 1: CREATE DATASET
# ============================================
emails = [
    ("Win a free iPhone now! Click here to claim your prize!", "spam"),
    ("Congratulations! You have been selected for a $1000 gift card!", "spam"),
    ("URGENT: Your account will be suspended. Verify now!", "spam"),
    ("Make money fast! Work from home earn $5000 daily!", "spam"),
    ("Free Viagra! Buy now get 80% discount limited offer!", "spam"),
    ("You won the lottery! Send your bank details to claim!", "spam"),
    ("Click here for free weight loss pills guaranteed results!", "spam"),
    ("Hot singles in your area want to meet you tonight!", "spam"),
    ("Cheap loans approved instantly no credit check required!", "spam"),
    ("Buy cheap meds online no prescription needed!", "spam"),
    ("Double your income working just 2 hours a day!", "spam"),
    ("Exclusive deal only for you! Limited time free offer!", "spam"),
    ("Your PayPal account is suspended verify immediately!", "spam"),
    ("Win big jackpot lottery results claim prize money now!", "spam"),
    ("FREE investment tips make thousands overnight guaranteed!", "spam"),
    ("Hey, are we still meeting for lunch tomorrow?", "ham"),
    ("Please find attached the report for this quarter.", "ham"),
    ("Can you review the code changes I pushed yesterday?", "ham"),
    ("The team meeting has been rescheduled to 3pm Friday.", "ham"),
    ("Happy birthday! Hope you have a wonderful day!", "ham"),
    ("I will be working from home today, ping me on Slack.", "ham"),
    ("Thanks for sending over the project files.", "ham"),
    ("Let me know if you need any help with the assignment.", "ham"),
    ("The new Python update has some great features.", "ham"),
    ("Can we schedule a call to discuss the project timeline?", "ham"),
    ("Please submit your timesheet by end of day today.", "ham"),
    ("Your package has been shipped and will arrive Friday.", "ham"),
    ("Great work on the presentation, the client loved it!", "ham"),
    ("I have attached the invoice for your reference.", "ham"),
    ("Looking forward to seeing you at the conference!", "ham"),
]

df = pd.DataFrame(emails, columns=["text", "label"])
df["label_num"] = df["label"].map({"spam": 1, "ham": 0})

print(f"Dataset size: {len(df)} emails")
print(f"Spam: {len(df[df.label=='spam'])} | Ham: {len(df[df.label=='ham'])}")
print(df.head(10))

# ============================================
# STEP 2: TRAIN THE MODEL
# ============================================
X_train, X_test, y_train, y_test = train_test_split(
    df["text"], df["label_num"], test_size=0.25, random_state=42
)

vectorizer = TfidfVectorizer(stop_words='english', lowercase=True)
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

model = MultinomialNB()
model.fit(X_train_tfidf, y_train)

print(f"\nTraining samples: {len(X_train)}")
print(f"Testing samples:  {len(X_test)}")
print("Model trained successfully!")

# ============================================
# STEP 3: EVALUATE THE MODEL
# ============================================
y_pred = model.predict(X_test_tfidf)
accuracy = accuracy_score(y_test, y_pred)

print(f"\nModel Accuracy: {accuracy * 100:.2f}%\n")
print("Classification Report:")
print(classification_report(y_test, y_pred, target_names=["Ham", "Spam"]))

# ============================================
# STEP 4: CONFUSION MATRIX
# ============================================
cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(6, 4))
sns.heatmap(cm, annot=True, fmt='d', cmap='Reds',
            xticklabels=["Ham", "Spam"],
            yticklabels=["Ham", "Spam"])
plt.title("Confusion Matrix - Spam Detector", fontsize=14, fontweight='bold')
plt.ylabel("Actual")
plt.xlabel("Predicted")
plt.tight_layout()
plt.savefig("confusion_matrix.png", dpi=150)
plt.show()
print("Confusion matrix saved!")

# ============================================
# STEP 5: TEST WITH CUSTOM EMAILS
# ============================================
def predict_email(email_text):
    transformed = vectorizer.transform([email_text])
    prediction = model.predict(transformed)[0]
    probability = model.predict_proba(transformed)[0]
    label = "SPAM" if prediction == 1 else "HAM"
    confidence = max(probability) * 100
    print(f"Email: {email_text[:60]}...")
    print(f"Prediction: {label} | Confidence: {confidence:.1f}%\n")

print("\n--- Testing Custom Emails ---\n")
predict_email("Congratulations! You won a free iPhone click here now!")
predict_email("Hi, can we meet tomorrow for the project discussion?")
predict_email("URGENT! Your bank account needs verification immediately!")
predict_email("Please review the attached document and give feedback.")