import streamlit as st
import pandas as pd
import pydeck as pdk

st.set_page_config(
    page_title="PPE Safety Monitoring App",
    page_icon="🦺",
)

st.write("# Current Site Overview")
st.write(" Monitor current non-complying employees.")

st.write("##### Employees")
employee_table = pd.DataFrame(
    {
        "Employee ID": ["12345", "567890", "28949", "10932"],
        "Name": ["Fred Smith", "Bob Joe", "Darrel Hugh", "Rick Smith"],
        "Time": ["12:00 PM", "4:00 PM", "5:00 PM", "5:23 PM"],
        "Safety Vest": ["✅", "❌", "✅", "❌"],
        "Hard Hat": ["❌", "✅", "❌", "✅"],
        "Eye Protection": ["✅", "✅", "✅", "✅"],
        "Hearing Protection": ["✅", "✅", "✅", "✅"],
        "PPE Score": ["89", "70", "90", "95"],
        "latitude": [43.636583,43.636656,43.636308,43.637023],
        "longitude": [-79.418333,-79.417989,-79.419150,-79.416648],
    },
)

st.table(employee_table.drop(columns=["latitude", "longitude"]))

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
    <b>Employee ID:</b> {Employee ID}<br/>
    <b>Time:</b> {Time}<br/>
    <b>PPE Score:</b> {PPE Score}<br/>
    <b>Safety Vest:</b> {Safety Vest}<br/>
    <b>Hard Hat:</b> {Hard Hat}<br/>
    <b>Eye Protection:</b> {Eye Protection}<br/>
    <b>Hearing Protection:</b> {Hearing Protection}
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