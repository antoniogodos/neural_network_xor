import numpy as np
np.random.seed(444)

from tensorflow import keras
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Input
from tensorflow.keras.optimizers import SGD

X = np.array([[0, 0],
              [0, 1],
              [1, 0],
              [1, 1]])

y = np.array([[0], [1], [1], [0]])

model = Sequential([
    Input(shape=(2,)),
    Dense(4, activation='tanh'),
    Dense(1, activation='sigmoid')
])

sgd = SGD(learning_rate=0.1)

model.compile(loss='mean_squared_error', optimizer=sgd)

model.fit(X, y, batch_size=1, epochs=800, verbose=1)

print(model.predict(X))