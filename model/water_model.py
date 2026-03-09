import pickle

with open('model/water_quality.pkl','rb') as f:
    Model = pickle.load(f)