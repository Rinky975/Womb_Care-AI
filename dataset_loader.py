import tensorflow as tf

# ---------------- SETTINGS ----------------
IMG_SIZE = (224, 224)
BATCH_SIZE = 32

# ---------------- LOAD TRAIN DATASET ----------------
train_ds = tf.keras.utils.image_dataset_from_directory(
    "dataset/train",
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE
)

# ---------------- LOAD VALIDATION DATASET ----------------
val_ds = tf.keras.utils.image_dataset_from_directory(
    "dataset/validation",
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE
)

# ---------------- LOAD TEST DATASET ----------------
test_ds = tf.keras.utils.image_dataset_from_directory(
    "dataset/Test",
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE
)

# ---------------- NORMALIZATION ----------------
normalization_layer = tf.keras.layers.Rescaling(1./255)

train_ds = train_ds.map(lambda x, y: (normalization_layer(x), y))
val_ds = val_ds.map(lambda x, y: (normalization_layer(x), y))
test_ds = test_ds.map(lambda x, y: (normalization_layer(x), y))

# ---------------- PERFORMANCE OPTIMIZATION ----------------
AUTOTUNE = tf.data.AUTOTUNE

train_ds = train_ds.cache().shuffle(1000).prefetch(buffer_size=AUTOTUNE)
val_ds = val_ds.cache().prefetch(buffer_size=AUTOTUNE)
test_ds = test_ds.prefetch(buffer_size=AUTOTUNE)

# ---------------- TEST OUTPUT ----------------
for images, labels in train_ds.take(1):
    print("Image batch shape:", images.shape)
    print("Label batch:", labels.numpy())

print("\n✅ Dataset loaded successfully and ready for EfficientNetB0")