import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

st.title("Which Birth Month Is Most Common?")
st.write("Hypothesis: I think July will be the most common birth month.")
st.write("Help us find out by entering your information below!")

# Month options
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# Second question (age group)
age_groups = ["Kid (under 18)", "Adult (18+)"]

# User inputs
selected_month = st.selectbox("Select your birth month:", months)
selected_age = st.selectbox("Are you a kid or an adult?", age_groups)

# File to store data
file_name = "birthdays.csv"

# Load existing data or create new
if os.path.exists(file_name):
    df = pd.read_csv(file_name)
else:
    df = pd.DataFrame(columns=["month", "age_group"])

# Submit button
if st.button("Submit"):
    new_data = pd.DataFrame({
        "month": [selected_month],
        "age_group": [selected_age]
    })
    df = pd.concat([df, new_data], ignore_index=True)
    df.to_csv(file_name, index=False)
    st.success("Thanks! Your response was recorded!")

# Show results if data exists
if len(df) > 0:
    st.subheader("Survey Results")

    # Split data
    kids = df[df["age_group"] == "Kid (under 18)"]
    adults = df[df["age_group"] == "Adult (18+)"]

    # Count months
    kid_counts = kids["month"].value_counts().reindex(months, fill_value=0)
    adult_counts = adults["month"].value_counts().reindex(months, fill_value=0)

    # Create two columns for graphs
    col1, col2 = st.columns(2)

    with col1:
        st.write("Kids")
        fig1, ax1 = plt.subplots()
        ax1.bar(months, kid_counts)
        ax1.set_xlabel("Month")
        ax1.set_ylabel("Number of People")
        plt.xticks(rotation=45)
        st.pyplot(fig1)

    with col2:
        st.write("Adults")
        fig2, ax2 = plt.subplots()
        ax2.bar(months, adult_counts)
        ax2.set_xlabel("Month")
        ax2.set_ylabel("Number of People")
        plt.xticks(rotation=45)
        st.pyplot(fig2)

    # Show totals
    st.write("Total responses:", len(df))

    # Most / least common (overall)
    total_counts = df["month"].value_counts().reindex(months, fill_value=0)

    max_count = total_counts.max()
    min_count = total_counts.min()

    most_common = total_counts[total_counts == max_count].index.tolist()
    least_common = total_counts[total_counts == min_count].index.tolist()

    st.write("Most common month(s):", most_common)
    st.write("Least common month(s):", least_common)
