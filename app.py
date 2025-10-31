import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Project Samarth TN Dashboard", layout="wide")
st.title("🌾 Project Samarth Tamil Nadu – Data Dashboard")

@st.cache_data
def load_data():
    crops_df = pd.read_csv("data/crops.csv")
    rainfall_df = pd.read_csv("data/rainfall.csv")
    return crops_df, rainfall_df

crops_df, rainfall_df = load_data()

crop_options = [
    'Paddy (Rice) in Productivity Kg/Hec',
    'Cholam in Productivity Kg/Hec',
    'Cumbu in Productivity Kg/Hec',
    'Ragi in Productivity Kg/Hec',
    'Total Cereals in Productivity Kg/Hec',
    'Total Pulses in Productivity Kg/Hec',
    'Groundnut (Pods) in Productivity Kg/Hec',
    'Gingelly in Productivity Kg/Hec'
]

st.sidebar.header(" Choose Mode")
mode = st.sidebar.radio("Select Mode:", ("Dashboard Mode", "Question-Answer Mode"))

if mode == "Dashboard Mode":
    section = st.sidebar.radio(
        "Select Section:",
        ("Rainfall Trends", "Crop Productivity Trends", "Rainfall–Crop Correlation")
    )

   
    if section == "Rainfall Trends":
        st.subheader(" Rainfall Trend Over the Years")

        plt.figure(figsize=(10, 5))
        sns.lineplot(data=rainfall_df, x='Year', y='Actual Total in mm', marker='o')
        plt.title("Yearly Rainfall Trend in Tamil Nadu")
        plt.xlabel("Year")
        plt.ylabel("Actual Total Rainfall (mm)")
        st.pyplot(plt)
        st.write(" *This chart shows how Tamil Nadu’s annual rainfall has fluctuated over the years.*")

    elif section == "Crop Productivity Trends":
        st.subheader(" Crop Productivity Trends Over the Years")

        selected_crop = st.selectbox("Select a crop:", crop_options)
        plt.figure(figsize=(10, 5))
        sns.lineplot(data=crops_df, x='Year', y=selected_crop, marker='o', color='green')
        plt.title(f"{selected_crop} Trend Over the Years")
        plt.xlabel("Year")
        plt.ylabel("Productivity (Kg/Hec)")
        st.pyplot(plt)
        st.write(f" *This chart shows how the productivity of {selected_crop.split(' in ')[0]} has changed over time.*")

    elif section == "Rainfall–Crop Correlation":
        st.subheader("🌦️ Rainfall vs Crop Productivity Correlation")

        selected_crop = st.selectbox("Select a crop to compare with rainfall:", crop_options)
        merged_df = pd.merge(rainfall_df, crops_df, on='Year', how='inner')

        plt.figure(figsize=(8, 5))
        sns.scatterplot(data=merged_df, x='Actual Total in mm', y=selected_crop)
        plt.title(f"Rainfall vs {selected_crop.split(' in ')[0]} Productivity")
        plt.xlabel("Annual Rainfall (mm)")
        plt.ylabel("Productivity (Kg/Hec)")
        st.pyplot(plt)

        corr = merged_df['Actual Total in mm'].corr(merged_df[selected_crop])
        st.write(f"🔍 **Correlation coefficient:** {corr:.2f}")

        if corr > 0.5:
            st.success("Strong positive correlation — higher rainfall tends to increase productivity.")
        elif corr < -0.5:
            st.warning("Negative correlation — higher rainfall may be affecting productivity negatively.")
        else:
            st.info("Weak correlation — rainfall has limited effect on this crop’s productivity.")

elif mode == "Question-Answer Mode":
    st.subheader(" Ask Your Question About Rainfall & Crops")

    q = st.text_input("Ask your question (e.g., 'Show rainfall trend for Tamil Nadu'):", "").lower()

    if q:
        merged_df = pd.merge(rainfall_df, crops_df, on='Year', how='inner')

        if "rainfall" in q and "trend" in q:
            st.subheader(" Rainfall Trend Over the Years")
            plt.figure(figsize=(10, 5))
            sns.lineplot(data=rainfall_df, x='Year', y='Actual Total in mm', marker='o')
            plt.title("Yearly Rainfall Trend")
            plt.xlabel("Year")
            plt.ylabel("Rainfall (mm)")
            st.pyplot(plt)

        elif "productivity" in q and "trend" in q:
            st.subheader(" Crop Productivity Trend Over the Years")
            selected_crop = st.selectbox("Select a crop:", crop_options)
            plt.figure(figsize=(10, 5))
            sns.lineplot(data=crops_df, x='Year', y=selected_crop, marker='o', color='green')
            plt.title(f"{selected_crop} Trend Over the Years")
            plt.xlabel("Year")
            plt.ylabel("Productivity (Kg/Hec)")
            st.pyplot(plt)

        elif "correlation" in q or "relation" in q:
            st.subheader(" Correlation Between Rainfall and Productivity")
            selected_crop = st.selectbox("Select a crop for correlation:", crop_options)
            plt.figure(figsize=(8, 5))
            sns.scatterplot(data=merged_df, x='Actual Total in mm', y=selected_crop)
            plt.title(f"Rainfall vs {selected_crop.split(' in ')[0]} Productivity")
            plt.xlabel("Annual Rainfall (mm)")
            plt.ylabel("Productivity (Kg/Hec)")
            st.pyplot(plt)
            corr = merged_df['Actual Total in mm'].corr(merged_df[selected_crop])
            st.write(f"Correlation Coefficient: **{corr:.2f}**")

        else:
            st.warning(" Sorry, I couldn’t interpret that question yet. Try asking about 'trend', 'productivity', or 'correlation'.")

st.markdown("---")
st.caption("Developed as part of Project Samarth 🌱 Data-driven insights for agriculture.")
