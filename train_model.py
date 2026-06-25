import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# Training data generator
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=20,
    zoom_range=0.2,
    horizontal_flip=True
)

# Validation data generator
validation_datagen = ImageDataGenerator(
    rescale=1./255
)

print("Image Data Generators Created Successfully!")