from pathlib import Path
import joblib
import cv2
import numpy as np 
import pandas as pd

MODEL_PATH = Path(__file__).parent/"artifacts"/"model_fruits.pkl"

model = joblib.load(MODEL_PATH)
NOMS = {0: "Pomme", 1: "Banane"}



def extract_features(contenu):
  #lire les images
  img = cv2.imdecode(
  np.frombuffer(contenu,np.uint8),
  cv2.IMREAD_COLOR)
  if img is None:
    raise ValueError("image illisible")
  #convertire BGR to RBG
  img = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
  #redimensionner une image
  img = cv2.resize(img,(100,100))

  R,G,B=cv2.split(img)
  return  [
      np.mean(R),np.mean(G),np.mean(B),
      np.std(R),np.std(G),np.std(B)]

def predict_fruit(contenu):
    features = extract_features(contenu)

    colonnes = ["mean_R", "mean_G", "mean_B",
                "std_R", "std_G", "std_B"]

    X_new = pd.DataFrame([features], columns=colonnes)

    classe = int(model.predict(X_new)[0])

    return {
        "classe": classe,
        "fruit": NOMS[classe]
    }