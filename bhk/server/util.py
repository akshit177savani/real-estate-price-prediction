import json
import pickle
import numpy as np
import os

__locations = None
__data_columns = None
__model = None


def load_saved_artifacts():
    global __data_columns, __locations, __model

    if __model is not None and __data_columns is not None:
        return

    print("loading saved artifacts")

    # Base folder of this file: D:\bhk\server
    base_dir = os.path.dirname(__file__)

    # Model folder: D:\bhk\model
    model_dir = os.path.join(base_dir, "..", "model")

    # Full path to columns.json
    columns_path = os.path.join(model_dir, "columns.json")

    # Loaded data columns
    with open(columns_path, "r") as f:
        __data_columns = json.load(f)["data_columns"]
        __locations = __data_columns[3:]   # first 3 = sqft, bath, bhk

    # Full path to model file
    model_path = os.path.join(model_dir, "banglore_home_prices_model.pickle")

    # Load trained model
    with open(model_path, "rb") as f:
        __model = pickle.load(f)

    print("loaded saved artifacts")


def get_location_name():
    return __locations


def get_estimated_price(sqft, location, bhk, bath):
    if __model is None or __data_columns is None:
        load_saved_artifacts()

    x = np.zeros(len(__data_columns))

    # numeric features
    x[0] = sqft
    x[1] = bath
    x[2] = bhk

    # location (one-hot)
    location = location.lower()
    if location in __data_columns:
        loc_index = __data_columns.index(location)
        x[loc_index] = 1

    return round(float(__model.predict([x])[0]), 2)


if __name__ == "__main__":
    load_saved_artifacts()
    print(get_location_name()[:5])
    print(get_estimated_price(1000, "1st phase jp nagar", 3, 3))
    print(get_estimated_price(1000, "1st phase jp nagar", 2, 2))
    print(get_estimated_price(1000, "kalhalli", 2, 3))
    print(get_estimated_price(1000, "ejipura", 2, 3))
