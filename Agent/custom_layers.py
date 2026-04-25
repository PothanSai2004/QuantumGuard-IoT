import tensorflow as tf
# from tensorflow.keras.layers import Dense, LayerNormalization
# import tensorflow as tf
import pickle


@tf.keras.utils.register_keras_serializable()
class EnhancedAttention(tf.keras.layers.Layer):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def build(self, input_shape):
        dim = input_shape[-1]

        self.query = tf.keras.layers.Dense(dim)
        self.key = tf.keras.layers.Dense(dim)
        self.value = tf.keras.layers.Dense(dim)
        self.norm = tf.keras.layers.LayerNormalization()

    def call(self, inputs):
        q = self.query(inputs)
        k = self.key(inputs)
        v = self.value(inputs)

        scores = tf.matmul(q, k, transpose_b=True)
        scores = scores / tf.sqrt(tf.cast(tf.shape(q)[-1], tf.float32))

        weights = tf.nn.softmax(scores)
        attended = tf.matmul(weights, v)

        return self.norm(inputs + attended)

    def get_config(self):
        return super().get_config()
