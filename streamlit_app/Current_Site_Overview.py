import streamlit as st
import pandas as pd
import pydeck as pdk
import os
from pathlib import Path
import pandas as pd

# Import model results

BASE_DIR = Path(__file__).resolve().parent

df_results = pd.read_csv(BASE_DIR / "compliance.csv")
# df_results = pd.read_csv("./compliance.csv")
print(df_results)

df_results["vest_emoji"] = df_results["vest"].apply(lambda x: "✅" if x == 1 else "❌")
df_results["gloves_emoji"] = df_results["gloves"].apply(lambda x: "✅" if x == 1 else "❌")
df_results["helmet_emoji"] = df_results["helmet"].apply(lambda x: "✅" if x == 1 else "❌")

st.set_page_config(
    page_title="PPE Safety Monitoring App",
    page_icon="🦺",
    layout="wide"
)

# Custom margins
col_1, col_2, col_3 = st.columns([1,3,1])
with col_2:
    st.write("# Current Site Overview")


    show_noncompliant = st.checkbox("Only show noncompliant workers")
    # Filter workers missing PPE
    if show_noncompliant:
        df_results = df_results[
            (df_results["vest"] == 0) |
            (df_results["helmet"] == 0) |
            (df_results["gloves"] == 0)
        ]

    employee_table = pd.DataFrame(
        {
            "ID": df_results["id"],
            "Name": df_results["name"],
            "Time": df_results["time"],
            "Safety Vest": df_results["vest_emoji"],
            "Hard Hat": df_results["helmet_emoji"],
            "Gloves": df_results["gloves_emoji"],
            "Safety Vest Confidence": df_results["score_vest"],
            "Hard Hat Confidence": df_results["score_helmet"],
            "Gloves Confidence": df_results["score_gloves"],
            "latitude": df_results["lat"],
            "longitude": df_results["long"],
            "img": df_results["img"]
        },
    )

    event = st.dataframe(
        employee_table.drop(columns=["latitude", "longitude", "img"]),
        on_select="rerun",
        selection_mode="single-row"
    )

    # Make the columns
    col1, col2 = st.columns(2)

    #  Left side
    with col1:
        st.write("##### Image Verification")
        if event.selection.rows:
            selected_index = event.selection.rows[0]

            selected_worker = employee_table.iloc[selected_index]

            BASE_DIR = Path(__file__).resolve().parent

            image_path = BASE_DIR / "../runs/detect/predict" / selected_worker["img"]
            st.image(
                image_path,
                caption="Detected PPE Compliance",
                width=400
            )
        else:
            st.info("Select an employee to view their picture.")

    # Right side
    with col2:
        st.write("##### Map of Site")
        # st.map(data=employee_table, latitude="latitude", longitude="longitude", zoom=16, size=0.5)

        layer = pdk.Layer(
            "ScatterplotLayer",
            data=employee_table,
            get_position="[longitude, latitude]",
            get_radius=5,
            get_fill_color=[255, 0, 0, 180],  # Red
            pickable=True,                    # Enables hovering
        )

        view_state = pdk.ViewState(
            latitude=employee_table["latitude"].mean(),
            longitude=employee_table["longitude"].mean(),
            zoom=16,
        )

        tooltip = {
            "html": """
            <b>Name:</b> {Name}<br/>
            <b>Employee ID:</b> {ID}<br/>
            <b>Time:</b> {Time}<br/>
            <b>Safety Vest:</b> {Safety Vest}<br/>
            <b>Hard Hat:</b> {Hard Hat}<br/>
            <b>Gloves:</b> {Gloves}<br/>
            """,
            "style": {
                "backgroundColor": "white",
                "color": "black"
            },
        }

        st.pydeck_chart(
            pdk.Deck(
                layers=[layer],
                initial_view_state=view_state,
                tooltip=tooltip,
                map_style="light",
            )
        )

    # st.sidebar.success("Select a demo above.")