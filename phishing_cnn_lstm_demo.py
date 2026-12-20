# Phishing Detection using Hybrid CNN-LSTM - Demo
# Nicholas Hanks Osazuwa Okunwe, IAENG 288383
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

np.random.seed(42)
X = np.random.rand(1000, 20, 1)
y = (X[:, :, 0].mean(axis=1) > 0.5).astype(int)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

try:
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import Conv1D, MaxPooling1D, LSTM, Dense, Dropout
    model = Sequential([
        Conv1D(64, 3, activation='relu', input_shape=(20, 1)),
        MaxPooling1D(2),
        LSTM(64),
        Dropout(0.3),
        Dense(1, activation='sigmoid')
    ])
    model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
    model.fit(X_train, y_train, epochs=5, batch_size=32)
    pred = (model.predict(X_test) > 0.5).astype(int)
except ImportError:
    print("TensorFlow not installed, using baseline")
    pred = (X_test[:, :, 0].mean(axis=1) > 0.5).astype(int)

print("Accuracy:", accuracy_score(y_test, pred))
print(classification_report(y_test, pred, target_names=["Legit", "Phishing"]))
