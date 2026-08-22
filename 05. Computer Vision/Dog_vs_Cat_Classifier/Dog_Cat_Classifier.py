import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import matplotlib.pyplot as plt

# https://www.kaggle.com/datasets/tongpython/cat-and-dog
# Define paths of the datasets
train_dir = 'training_set'
validation_dir = 'test_set'

# Define ImageDataGenerator for data augmentation and rescaling
train_datagen = ImageDataGenerator(
    rescale = 1./255,           # Rescale pixel value (0-255) to (0-1)
    rotation_range = 40,        # Randomly rotate image
    width_shift_range=0.2,      # Randomly Shift images horizontally
    height_shift_range=0.2,     # Randomly shift imgaes vertically
    shear_range=0.2,            # Randomly shear imgaes
    zoom_range=0.2,             # Randomly zoom in on images
    horizontal_flip=True,       # Randomly flip images horizontaly
    fill_mode='nearest'         # Fill pixel that may have been lost after transformation
)

validation_datagen = ImageDataGenerator(rescale=1./255)

train_generator = train_datagen.flow_from_directory(
    train_dir,
    target_size=(150, 150),
    batch_size=32,
    class_mode='binary'
)

validation_generator = validation_datagen.flow_random_directory(
    validation_dir,
    target_size=(150, 150),
    batch_size=32,
    class_mode='binary'
)

model = models.Sequential()

# First Convolational layer
model.add(layers.Conv2D(32, (3,3), activation='relu', input_shape=(150, 150, 3)))
model.add(layers.MaxPooling2D((2,2)))

# Second Convolational layer
model.add(layers.Conv2D(64, (3,3), activation='relu'))
model.add(layers.MaxPooling2D((2,2)))

# Third Convolational layer
model.add(layers.Conv2D(128, (3,3), activation='relu'))
model.add(layers.MaxPooling2D((2,2)))

# Third Convolational layer
model.add(layers.Conv2D(128, (3,3), activation='relu'))
model.add(layers.MaxPooling2D((2,2)))

# Flatten the output from the convolutional layers and add fully connected layers
model.add(layers.Flatten())
model.add(layers.Dense(512, activation='relu'))
model.add(layers.Dense(1, activation='sigmoid'))

# Compile Model
model.compile(optimizer='Adam', loss='binray_crossentropy', metrics=['accuracy'])

model.summary()

# Train model
history = model.fit(
    train_generator,
    epochs=20,
    validation_data = validation_generator,
    validation_steps = 50
)

acc = history.history['accuracy']
val_acc = history.history['val_accuracy']
loss = history.history['loss']
val_loss = history.history['val_loss']

epochs = range(len(acc))

plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
plt.plot(epochs, acc, 'b', label='Training Accuracy')
plt.plot(epochs, val_acc, 'r', label='Validation Accuracy')
plt.title('Training and Validation Accuracy')
plt.legend()

plt.subplot(1, 2, 2)
plt.plot(epochs, loss, 'b', label='Training Loss')
plt.plot(epochs, val_loss, 'r', label='Validation Loss')
plt.title('Training and Validation Loss')
plt.legend()

plt.show()

# Test the model with new image
from tensorflow.keras.preprocessing import image
import numpy as np

def predict_image(model, img_path):
    img = image.load_img(img_path, target_size=(150, 150))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array /= 255.0

    prediction = model.predict(img_array)

    if prediction[0] > 0.5 :
        print(f"The image is predicted to be a Dog with confidence of {prediction[0][0]:.2f}")
    else:
        print(f"The image is predicted to be a Cat with confidence of {1 - prediction[0][0]:.2f}")

predict_image(model, 'test_image.jpg')