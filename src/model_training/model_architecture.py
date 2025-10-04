from typing import Tuple
from tensorflow import keras


def build_vgg16_like(input_shape: Tuple[int, int, int] = (136, 136, 3)) -> keras.Model:
    inputs = keras.Input(shape=input_shape)

    x = inputs
    for filters in [32, 64, 128]:
        x = keras.layers.Conv2D(filters, (3, 3), padding="same", activation="relu")(x)
        x = keras.layers.Conv2D(filters, (3, 3), padding="same", activation="relu")(x)
        x = keras.layers.MaxPooling2D((2, 2))(x)

    x = keras.layers.Flatten()(x)
    x = keras.layers.Dense(256, activation="relu")(x)
    x = keras.layers.Dropout(0.5)(x)
    outputs = keras.layers.Dense(1, activation="sigmoid")(x)

    model = keras.Model(inputs, outputs, name="vgg16_like")
    return model


