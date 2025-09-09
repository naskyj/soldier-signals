import random

class MLModel:
  def __init__(self):
    pass

  def predict(self, features):
    prediction = random.choice(["normal", "abnormal"])
    return prediction