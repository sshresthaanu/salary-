import streamlit as st 
import pandas as pd
import pickle

st.title("Salary Prediction!")
st.image("https://nycdsa-blog-files.s3.us-east-2.amazonaws.com/2024/10/oreste-rukundo/cover-p-319049-2nKgoxW4.jpg")

# loading pickle file
dbfile = open('salaryLinearRegression.pickle', 'rb')
model = pickle.load(dbfile)

age = st.number_input("Enter age = ", 18,60)
exp = st.number_input("Enter years of expenrience = ", 0,30)
edu = st.selectbox("Education", ["Bachelor's", "Master's", "PhD"])

if edu == "Bachelor's": # if we have use get dummies in our module 
    b = 1; m = 0; p = 0
elif edu == "Master's":
    b = 0; m = 1; p = 0
else:
    b = 0; m = 0; p = 1

if st.button("Submit"):
    df = pd.DataFrame(
        {'Age':[age],
         'Years of Experience': [exp],
         "Bachelor's": [b],
         "Master's": [m],
         "PhD": [p]}
    )
    result = model.predict(df)[0]
    st.dataframe(df)
    st.write("Salary should be ", result)

