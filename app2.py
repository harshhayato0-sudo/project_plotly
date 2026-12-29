
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

india2 = pd.read_csv(
    r"C:\Users\Harsh\Downloads\Telegram Desktop\india2.csv"
)

# State dropdown
list_states = sorted(india2['State_name'].dropna().unique())
list_states.insert(0, 'overall_india')

st.sidebar.title('India Data Dashboard')

selected_state = st.sidebar.selectbox(
    'Select a state', list_states
)

# District dropdown
if selected_state != 'overall_india':

    list_districts = sorted(
        india2[india2['State_name'] == selected_state]
        ['District'].dropna().unique()
    )

    list_districts.insert(0, 'All districts')

    selected_district = st.sidebar.selectbox(
        'Select a district', list_districts
    )

# Numerical parameters
numeric_columns = india2.select_dtypes(include=np.number).columns.tolist()

primary = st.sidebar.selectbox(
    'Select primary parameter',
    numeric_columns
)

secondary = st.sidebar.selectbox(
    'Select secondary parameter',
    numeric_columns
)

plot = st.sidebar.button('Graph Plot')

if plot:

    # Filtering data
    if selected_state == 'overall_india':

        temp_df = india2

    elif selected_district == 'All districts':

        temp_df = india2[
            india2['State_name'] == selected_state
        ]

    else:

        temp_df = india2[
            (india2['State_name'] == selected_state) &
            (india2['District'] == selected_district)
        ]

    st.title('India Census Data Analysis')

    # Scatter Map
    fig = px.scatter_map(
        temp_df,
        lat='Latitude',
        lon='Longitude',
        size=primary,
        color=secondary,
        hover_name='District',
        hover_data=['State_name'],
        zoom=4,
        map_style='carto-positron',
        title=f'{primary} vs {secondary} - India Map'
    )

    st.plotly_chart(fig, use_container_width=True)

    # 3D Scatter Plot
    fig2 = px.scatter_3d(
        temp_df,
        x=primary,
        y=secondary,
        z=numeric_columns[2],
        hover_name='District',
        color='State_name',
        title='3D Scatter Plot'
    )

    st.plotly_chart(fig2, use_container_width=True)
