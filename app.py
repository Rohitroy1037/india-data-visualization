import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

df = pd.read_csv('india.csv')

list_of_states = list(df['State'].unique())
list_of_states.insert(0, 'Overall India')

st.sidebar.title('An Interactive Data Visualization Dashboard for India')

selected_state = st.sidebar.selectbox('Select State', list_of_states)


numeric_cols = df.select_dtypes(include=np.number).columns
primary = st.sidebar.selectbox('Select Primary Parameter (bubble size)', sorted(numeric_cols))


secondary = st.sidebar.selectbox('Select Secondary Parameter (color)', sorted(df.columns))

plot = st.sidebar.button('Plot Graph')

if plot:

    st.text('Size represent primary parameter')
    st.text('Color represent secondary parameter')
    if selected_state == 'Overall India':
        fig = px.scatter_map(
            df,
            lat='Latitude',
            lon='Longitude',
            size=primary,
            color=secondary,
            zoom=4,
            size_max=35,
            width=1200,
            height=700,
            hover_name='District'
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        state_df = df[df['State'] == selected_state]

        fig = px.scatter_map(
            state_df,
            lat='Latitude',
            lon='Longitude',
            size=primary,
            color=secondary,
            zoom=4,
            size_max=35,
            width=1200,
            height=700,
            hover_name = 'District'
        )
        st.plotly_chart(fig, use_container_width=True)