import keras
keras.__version__
import tensorflow as tf

def main():
    print("Hello from deep-learning-with-python-notebooks!")

    print("Num GPUs Available: ", len(tf.config.list_physical_devices('GPU')))

if __name__ == "__main__":
    main()
