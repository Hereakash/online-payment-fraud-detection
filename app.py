import streamlit as st
import numpy as np
import pandas as pd
import joblib
import os
import re
import geocoder
from streamlit_folium import st_folium
import folium
import platform
from datetime import datetime
import plotly.express as px

# Set page config - MUST BE FIRST STREAMLIT COMMAND
st.set_page_config(page_title="Fraud Detection", layout="wide")

# Constants
HISTORY_FILE = "prediction_history.csv"
TYPE_MAP = {
    "CASH_OUT": 1, "PAYMENT": 2, "CASH_IN": 3,
    "TRANSFER": 4, "DEBIT": 5
}
CATEGORIES = ["Shopping", "Bills", "Transfer", "Entertainment", "Other"]


# Cached functions
@st.cache_data
def generate_synthetic_data(num_samples=100):
    """Generate synthetic transaction data"""
    data = []
    for _ in range(num_samples):
        step = np.random.randint(1, 1000)
        tx_type = np.random.choice(list(TYPE_MAP.keys()))
        amount = np.round(np.random.uniform(10, 10000), 2)

        sender_id = f"C{np.random.randint(100000000, 999999999)}"
        receiver_id = f"C{np.random.randint(100000000, 999999999)}"

        oldbalanceOrg = np.round(np.random.uniform(0, 20000), 2)
        newbalanceOrig = max(oldbalanceOrg - amount, 0.0) if tx_type in ["CASH_OUT", "TRANSFER", "PAYMENT",
                                                                         "DEBIT"] else oldbalanceOrg + (
            amount if tx_type == "CASH_IN" else 0)

        oldbalanceDest = np.round(np.random.uniform(0, 20000), 2)
        newbalanceDest = oldbalanceDest + amount if tx_type in ["CASH_OUT", "TRANSFER"] else oldbalanceDest

        isFlagged = np.random.choice([0, 1], p=[0.98, 0.02])

        data.append([step, tx_type, amount, sender_id, receiver_id,
                     oldbalanceOrg, newbalanceOrig, oldbalanceDest,
                     newbalanceDest, isFlagged])

    return pd.DataFrame(data, columns=[
        "Step", "Type", "Amount", "Sender", "Receiver",
        "Sender Old Balance", "Sender New Balance",
        "Receiver Old Balance", "Receiver New Balance", "Is Flagged"
    ])


@st.cache_resource
def load_model():
    """Load the trained fraud detection model"""
    try:
        return joblib.load('fraud_model.pkl')
    except FileNotFoundError:
        st.error("❌ Model file 'fraud_model.pkl' not found.")
        st.stop()


# Utility functions
def simple_encode(name):
    """Encode customer IDs"""
    numbers = re.findall(r'\d+', name)
    return float(numbers[0]) if numbers else float(hash(name) % 10000)


def get_user_info():
    """Get user location and device info"""
    try:
        g = geocoder.ip('me')
        location = g.latlng if g.ok else None
        city = g.city if g.ok else "Unknown"
        country = g.country if g.ok else "Unknown"
    except Exception:
        location, city, country = None, "Unknown", "Unknown"
    return location, city, country, platform.platform()


def initialize_history():
    """Initialize prediction history CSV if not exists"""
    if not os.path.exists(HISTORY_FILE):
        pd.DataFrame(columns=[
            "Timestamp", "Step", "Type", "Amount", "Sender", "Receiver",
            "Sender Old Balance", "Sender New Balance", "Receiver Old Balance",
            "Receiver New Balance", "Is Flagged", "Prediction",
            "Confidence", "City", "Country", "Device", "Category",
            "Sender Balance Mismatch", "Receiver Balance Mismatch",
            "Expected Sender Balance", "Expected Receiver Balance"
        ]).to_csv(HISTORY_FILE, index=False)


def prepare_input_data(step, tx_type, amount, sender, receiver, oldbalance_org, newbalance_orig, oldbalance_dest,
                       newbalance_dest, is_flagged):
    """Prepare transaction data for prediction"""
    return np.array([[
        step, TYPE_MAP[tx_type], amount, simple_encode(sender),
        oldbalance_org, newbalance_orig, simple_encode(receiver),
        oldbalance_dest, newbalance_dest, 1 if is_flagged else 0
    ]])


def make_prediction(model, input_data):
    """Make a prediction with confidence score"""
    pred = model.predict(input_data)[0]
    prob = model.predict_proba(input_data)[0][1]
    return pred, prob


def check_balances(tx_type, oldbalance_org, newbalance_orig, oldbalance_dest, newbalance_dest, amount):
    """Check balance consistency for sender and receiver based on transaction type"""
    sender_mismatch = False
    receiver_mismatch = False
    expected_sender_balance = oldbalance_org
    expected_receiver_balance = oldbalance_dest

    # Sender side calculations
    if tx_type in ["CASH_OUT", "TRANSFER", "PAYMENT", "DEBIT"]:
        expected_sender_balance = max(0, oldbalance_org - amount)
        if abs(newbalance_orig - expected_sender_balance) > 0.01:
            sender_mismatch = True
    elif tx_type == "CASH_IN":
        expected_sender_balance = oldbalance_org + amount
        if abs(newbalance_orig - expected_sender_balance) > 0.01:
            sender_mismatch = True

    # Receiver side calculations
    if tx_type in ["CASH_OUT", "TRANSFER"]:
        expected_receiver_balance = oldbalance_dest + amount
        if abs(newbalance_dest - expected_receiver_balance) > 0.01:
            receiver_mismatch = True

    return sender_mismatch, receiver_mismatch, expected_sender_balance, expected_receiver_balance


def display_results(pred, prob, confidence_threshold, tx_type, oldbalance_org, newbalance_orig,
                    oldbalance_dest, newbalance_dest, amount):
    """Show prediction results with clear mismatch warnings"""
    confidence = prob if pred == 1 else 1 - prob

    # Display model prediction result
    if pred == 1:
        st.error(f"⚠️ FRAUD DETECTED by model (Confidence: {confidence:.2%})")
        result = "Fraud"
    else:
        st.success(f"✅ Transaction appears legitimate (Confidence: {confidence:.2%})")
        result = "Legit"

    # Check for balance mismatches
    sender_mismatch, receiver_mismatch, expected_sender, expected_receiver = check_balances(
        tx_type, oldbalance_org, newbalance_orig, oldbalance_dest, newbalance_dest, amount
    )

    # Display balance mismatch warnings
    if sender_mismatch:
        st.warning(f"⚠️ Sender balance inconsistency detected:\n"
                   f"- Expected: {expected_sender:.2f}\n"
                   f"- Actual: {newbalance_orig:.2f}\n"
                   f"- Difference: {abs(expected_sender - newbalance_orig):.2f}")

    if receiver_mismatch:
        st.warning(f"⚠️ Receiver balance inconsistency detected:\n"
                   f"- Expected: {expected_receiver:.2f}\n"
                   f"- Actual: {newbalance_dest:.2f}\n"
                   f"- Difference: {abs(expected_receiver - newbalance_dest):.2f}")

    if not sender_mismatch and not receiver_mismatch:
        st.info("✓ All balances are consistent")

    # Return all relevant results for history recording
    return result, sender_mismatch, receiver_mismatch, expected_sender, expected_receiver


# Main application
def main():
    # Add custom styling
    st.markdown("""
        <style>
        .title {
            font-size: 36px;
            font-weight: bold;
            color: #FF4B4B;
        }
        .subheader {
            font-size: 20px;
            color: #4B4BFF;
        }
        </style>
        """, unsafe_allow_html=True)

    model = load_model()
    initialize_history()

    # Sidebar
    with st.sidebar:
        st.header("⚙️ Settings")
        confidence_threshold = st.slider("Confidence Threshold", 0.5, 0.95, 0.75)
        show_map = st.checkbox("Show Location Map", value=True)

    # Main content with styled title
    st.markdown('<p class="title">💳 Online Payment Fraud Detection</p>', unsafe_allow_html=True)
    st.markdown("Analyze transactions for potential fraud using AI-powered detection.")

    # Input form with better layout
    st.subheader("Enter Transaction Details")
    with st.form("transaction_form"):
        col1, col2, col3 = st.columns(3)

        with col1:  # Transaction Details
            step = st.number_input("Step", min_value=1, value=1, help="Transaction step number")
            tx_type = st.selectbox("Type", options=list(TYPE_MAP.keys()), help="Transaction type")
            amount = st.number_input("Amount", min_value=0.0, value=100.0, step=0.01, help="Amount in USD")
            category = st.selectbox("Category", options=CATEGORIES, help="Transaction category")
            is_flagged = st.checkbox("Flagged by System", help="Check if flagged as suspicious")

        with col2:  # Sender Info
            sender = st.text_input("Sender ID", "C123456789", help="Sender customer ID")
            oldbalance_org = st.number_input("Sender Old Balance", min_value=0.0, value=1000.0,
                                             help="Balance before transaction")

            # Calculate expected balance based on transaction type
            expected_sender_balance = oldbalance_org
            if tx_type in ["CASH_OUT", "TRANSFER", "PAYMENT", "DEBIT"]:
                expected_sender_balance = max(0, oldbalance_org - amount)
            elif tx_type == "CASH_IN":
                expected_sender_balance = oldbalance_org + amount

            newbalance_orig = st.number_input("Sender New Balance", min_value=0.0, value=expected_sender_balance,
                                              help="Enter the actual new balance after transaction")

        with col3:  # Receiver Info
            receiver = st.text_input("Receiver ID", "C987654321", help="Receiver customer ID")
            oldbalance_dest = st.number_input("Receiver Old Balance", min_value=0.0, value=500.0,
                                              help="Balance before transaction")

            # Calculate expected balance based on transaction type
            expected_receiver_balance = oldbalance_dest
            if tx_type in ["CASH_OUT", "TRANSFER"]:
                expected_receiver_balance = oldbalance_dest + amount

            newbalance_dest = st.number_input("Receiver New Balance", min_value=0.0, value=expected_receiver_balance,
                                              help="Enter the actual new balance after transaction")

        submit = st.form_submit_button("Analyze Transaction")

    if submit:
        input_data = prepare_input_data(step, tx_type, amount, sender, receiver, oldbalance_org, newbalance_orig,
                                        oldbalance_dest, newbalance_dest, is_flagged)
        try:
            pred, prob = make_prediction(model, input_data)
            # Now capture all returned values from display_results
            prediction, sender_mismatch, receiver_mismatch, expected_sender, expected_receiver = display_results(
                pred, prob, confidence_threshold, tx_type, oldbalance_org,
                newbalance_orig, oldbalance_dest, newbalance_dest, amount
            )

            # Show map if enabled
            location, city, country, device = get_user_info()
            if show_map and location:
                m = folium.Map(location=location, zoom_start=6)
                folium.Marker(location, popup=f"{city}, {country}").add_to(m)
                st_folium(m, width=700, height=300)

            # Save to history - now including mismatch information
            history_df = pd.DataFrame({
                "Timestamp": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
                "Step": [step], "Type": [tx_type], "Amount": [amount],
                "Sender": [sender], "Receiver": [receiver],
                "Sender Old Balance": [oldbalance_org], "Sender New Balance": [newbalance_orig],
                "Receiver Old Balance": [oldbalance_dest], "Receiver New Balance": [newbalance_dest],
                "Is Flagged": [is_flagged], "Prediction": [prediction],
                "Confidence": [f"{prob if pred == 1 else 1 - prob:.2%}"],
                "City": [city], "Country": [country], "Device": [device], "Category": [category],
                "Sender Balance Mismatch": [sender_mismatch], "Receiver Balance Mismatch": [receiver_mismatch],
                "Expected Sender Balance": [expected_sender], "Expected Receiver Balance": [expected_receiver]
            })
            history_df.to_csv(HISTORY_FILE, mode='a', header=False, index=False)

        except Exception as e:
            st.error(f"❌ Prediction failed: {str(e)}")

    # Batch Prediction
    with st.expander("Batch Prediction"):
        uploaded_file = st.file_uploader("Upload CSV", type="csv")
        if uploaded_file:
            df = pd.read_csv(uploaded_file)
            required_cols = ["Step", "Type", "Amount", "Sender", "Receiver", "Sender Old Balance", "Sender New Balance",
                             "Receiver Old Balance", "Receiver New Balance", "Is Flagged"]
            if not all(col in df.columns for col in required_cols):
                st.error("CSV must contain: " + ", ".join(required_cols))
            else:
                predictions = []
                confidences = []
                sender_mismatches = []
                receiver_mismatches = []
                expected_sender_balances = []
                expected_receiver_balances = []

                for _, row in df.iterrows():
                    try:
                        input_data = prepare_input_data(row["Step"], row["Type"], row["Amount"], row["Sender"],
                                                        row["Receiver"], row["Sender Old Balance"],
                                                        row["Sender New Balance"], row["Receiver Old Balance"],
                                                        row["Receiver New Balance"], row["Is Flagged"])
                        pred, prob = make_prediction(model, input_data)
                        confidence = prob if pred == 1 else 1 - prob
                        predictions.append("Fraud" if pred == 1 else "Legit")
                        confidences.append(confidence)

                        # Check balance mismatches for batch processing too
                        s_mismatch, r_mismatch, exp_sender, exp_receiver = check_balances(
                            row["Type"], row["Sender Old Balance"], row["Sender New Balance"],
                            row["Receiver Old Balance"], row["Receiver New Balance"], row["Amount"]
                        )
                        sender_mismatches.append(s_mismatch)
                        receiver_mismatches.append(r_mismatch)
                        expected_sender_balances.append(exp_sender)
                        expected_receiver_balances.append(exp_receiver)

                    except Exception as e:
                        st.warning(f"Error processing row {_}: {str(e)}. Skipping.")
                        predictions.append("Error")
                        confidences.append(0.0)
                        sender_mismatches.append(False)
                        receiver_mismatches.append(False)
                        expected_sender_balances.append(0.0)
                        expected_receiver_balances.append(0.0)
                        continue

                df["Prediction"] = predictions
                df["Confidence"] = [f"{c:.2%}" for c in confidences]
                df["Sender Balance Mismatch"] = sender_mismatches
                df["Receiver Balance Mismatch"] = receiver_mismatches
                df["Expected Sender Balance"] = expected_sender_balances
                df["Expected Receiver Balance"] = expected_receiver_balances
                st.dataframe(df)
                st.download_button("Download Results", df.to_csv(index=False).encode('utf-8'), "batch_results.csv",
                                   "text/csv")

    # Analytics Section
    st.markdown('<p class="subheader">📊 Transaction Analytics</p>', unsafe_allow_html=True)

    if os.path.exists(HISTORY_FILE):
        history_df = pd.read_csv(HISTORY_FILE)
    else:
        history_df = pd.DataFrame()

    if not history_df.empty:
        tab1, tab2, tab3, tab4 = st.tabs(["History", "Category Analysis", "Balance Mismatches", "Statistics"])

        with tab1:
            filter_fraud = st.checkbox("Show Fraud Only")
            filtered_df = history_df[history_df["Prediction"] == "Fraud"] if filter_fraud else history_df
            st.dataframe(filtered_df, use_container_width=True)

        with tab2:
            fig = px.bar(history_df, x="Category", color="Prediction", barmode="group",
                         title="Transactions by Category")
            st.plotly_chart(fig)
            fig_pie = px.pie(history_df, names="Prediction", title="Prediction Distribution")
            st.plotly_chart(fig_pie)

        with tab3:
            # New tab to analyze balance mismatches
            mismatch_counts = {
                "Sender Only": ((history_df["Sender Balance Mismatch"] == True) &
                                (history_df["Receiver Balance Mismatch"] == False)).sum(),
                "Receiver Only": ((history_df["Sender Balance Mismatch"] == False) &
                                  (history_df["Receiver Balance Mismatch"] == True)).sum(),
                "Both": ((history_df["Sender Balance Mismatch"] == True) &
                         (history_df["Receiver Balance Mismatch"] == True)).sum(),
                "None": ((history_df["Sender Balance Mismatch"] == False) &
                         (history_df["Receiver Balance Mismatch"] == False)).sum()
            }

            mismatch_df = pd.DataFrame(list(mismatch_counts.items()), columns=["Mismatch Type", "Count"])
            fig_mismatch = px.pie(mismatch_df, values="Count", names="Mismatch Type",
                                  title="Balance Mismatch Distribution")
            st.plotly_chart(fig_mismatch)

            # Show transactions with mismatches
            if st.checkbox("Show Transactions with Balance Mismatches"):
                mismatch_transactions = history_df[
                    (history_df["Sender Balance Mismatch"] == True) |
                    (history_df["Receiver Balance Mismatch"] == True)
                    ]
                st.dataframe(mismatch_transactions, use_container_width=True)

        with tab4:
            st.write(history_df.describe())
            fraud_rate = (history_df["Prediction"] == "Fraud").mean()
            st.metric("Fraud Rate", f"{fraud_rate:.2%}")

            # Add metrics for balance mismatches
            sender_mismatch_rate = history_df["Sender Balance Mismatch"].mean()
            receiver_mismatch_rate = history_df["Receiver Balance Mismatch"].mean()
            st.metric("Sender Balance Mismatch Rate", f"{sender_mismatch_rate:.2%}")
            st.metric("Receiver Balance Mismatch Rate", f"{receiver_mismatch_rate:.2%}")
    else:
        with st.expander("Generate Sample Data"):
            samples = st.number_input("Number of samples", 10, 1000, 100)
            if st.button("Generate"):
                synthetic_df = generate_synthetic_data(samples)
                st.dataframe(synthetic_df)
                st.download_button(
                    "Download CSV",
                    synthetic_df.to_csv(index=False).encode('utf-8'),
                    "synthetic_data.csv",
                    "text/csv"
                )


if __name__ == "__main__":
    main()