import pickle
import streamlit as st
import numpy as np
st.title("Flower Classification App")
with open('best_model.pkl', 'rb') as f:
    lr_model = pickle.load(f)
sl=st.number_input("Enter sepal length")
sw=st.number_input("Enter sepal width") 
pl=st.number_input("Enter petal length")
pw=st.number_input("Enter petal width")
if st.button("Predict"):
    pred=lr_model.predict(np.array([[sl,sw,pl,pw]]))
    st.write("the flower is:",pred[0])
    