import numpy as np
import tensorflow as tf
from tensorflow.keras import datasets, layers, models
from tensorflow.keras.utils import to_categorical
import matplotlib.pyplot as plt

# Load MINST Dataset
(train_images, train_label), (test_images, test_label) = datasets.mnist.load_data()

# Preprocessing: Normalize the pixel value to between 0 and 1
train_images = train_images / 255.0
test_images = test_images / 255.0

# Reshape the images to (28, 28, 1) as they greysclae
train_images = train_images.reshape((train_images.shape[0], 28, 28, 1))
test_images = test_images.reshape((test_images.shape[0], 28, 28, 1))

# Convert to labels to one-hot encoded format
train_label = to_categorical(train_label)
test_label = to_categorical(test_label)

# Build the CNN models
model = models.Sequential()

# First Conolutaions Layers
model.add(layers.Conv2D(32, (3,3), activation='relu', input_shape=(28, 28, 1)))
model.add(layers.MaxPool2D((2,2)))

# Second Convolutional
model.add(layers.Conv2D(64, (3,3), activation='relu'))
model.add(layers.MaxPool2D((2,2)))

# Third Convolutional layers
model.add(layers.Conv2D(64, (3,3), activation='relu'))

# Flatten the 3D output to 1D and add a Dense layers
model.add(layers.Flatten())
model.add(layers.Dense(64, activation='relu'))

# Output layers with 10 Neurons (for 10 digits classes)
model.add(layers.Dense(10, activation='softmax'))

# Compile the model
model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

# Train model
model.fit(train_images, train_label, epochs=5, batch_size=64, validation_data=(test_images, test_label))

# Evaluation model
test_loss, test_acc = model.evaluate(test_images, test_label)
print(f"Test Accuracy : {test_acc * 100:.2f}%")

# Make prediction on test images
predictions = model.predict(test_images)
print(f"Prediction for first test images : {np.argmax(predictions[0])}")

plt.imshow(test_images[0].reshape(28,28), cmap='grey')
plt.title(f"Prediction Label: {predictions[0].argmax()}")
plt.show()