import streamlit as st
import pandas as pd
import joblib


@st.cache_resource
def load_purchase_model():
    return joblib.load("models/purchase_model.joblib")


def show_purchase_prediction():
    st.title("Customer Purchase Prediction")
    st.write(
        "Use customer information to generate a prediction "
        "from the trained Random Forest classification pipeline."
    )

    model = load_purchase_model()

    st.subheader("Enter Customer Information")

    with st.form("purchase_prediction_form"):
        col1, col2 = st.columns(2)

        with col1:
            age = st.slider("Age", 18, 70, 30)
            gender = st.selectbox("Gender (encoded)", [0, 1])
            annual_income = st.number_input(
                "Annual Income",
                min_value=20001.51,
                max_value=149785.17,
                value=60000.0,
                step=1000.0
            )
            number_purchases = st.slider(
                "Number of Purchases", 0, 20, 5
            )

        with col2:
            product_category = st.selectbox(
                "Product Category (encoded)", [0, 1, 2, 3, 4]
            )
            time_spent = st.slider(
                "Time Spent on Website (minutes)",
                1.0, 60.0, 30.0
            )
            loyalty = st.selectbox(
                "Loyalty Program (encoded)", [0, 1]
            )
            discounts = st.slider(
                "Discounts Availed", 0, 5, 2
            )

        submitted = st.form_submit_button(
            "Predict Purchase Status",
            use_container_width=True
        )

    if submitted:
        input_data = pd.DataFrame([{
            "Age": age,
            "Gender": gender,
            "AnnualIncome": annual_income,
            "NumberOfPurchases": number_purchases,
            "ProductCategory": product_category,
            "TimeSpentOnWebsite": time_spent,
            "LoyaltyProgram": loyalty,
            "DiscountsAvailed": discounts
        }])

        prediction = model.predict(input_data)[0]
        probabilities = model.predict_proba(input_data)[0]
        classes = model.classes_

        st.divider()
        st.subheader("Prediction Result")

        result_col, probability_col = st.columns(2)

        with result_col:
            st.metric("Predicted Class", str(prediction))

        with probability_col:
            class_one_index = list(classes).index(1)
            class_one_probability = probabilities[class_one_index]
            st.metric(
                "Estimated Probability of Class 1",
                f"{class_one_probability * 100:.2f}%"
            )

        st.write("### Class Probability Breakdown")

        for class_value, probability in zip(classes, probabilities):
            st.write(
                f"Class {class_value}: {probability * 100:.2f}%"
            )
            st.progress(float(probability))

        st.caption(
            "Class 0 and Class 1 meanings have not been independently "
            "verified from the dataset documentation."
        )

    st.divider()

    st.subheader("Model Information")

    st.write("""
    - Algorithm: Random Forest Classifier
    - Model: Trained Scikit-learn Pipeline
    - Input features: 8
    - Training dataset: 1,388 customer records
    - Test accuracy: 90.65%
    - Test F1-score: 89.76%

    **Important limitations**

    These metrics come from a random train-test split, not a
    time-based evaluation. Number of Purchases and Discounts Availed
    were included during training and may introduce information
    unavailable at the actual prediction time.

    Predictions are experimental estimates, not guarantees of
    future customer behaviour.
    """)
