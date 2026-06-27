import streamlit as st
import pandas as pd
import altair as alt

df = pd.read_csv('listings.csv')

df['price'] = df['price'].replace('[\$,]', '', regex=True).astype(float)

st.title("Cambridge Airbnb Dashboard")

st.sidebar.header("Filter Options")

neighborhood = st.sidebar.selectbox(
    "Select Neighborhood",
    options=["All"] + sorted(df['neighbourhood_cleansed'].unique())
)

max_price = st.sidebar.slider(
    "Max Nightly Price ($)",
    min_value=0,
    max_value=1000,
    value=1000
)

df_filtered = df.copy()

if neighborhood != "All":
    df_filtered = df_filtered[df_filtered['neighbourhood_cleansed'] == neighborhood]

df_filtered = df_filtered[df_filtered['price'] <= max_price]

donut = alt.Chart(df_filtered).mark_arc(innerRadius=60).encode(
    theta='count()',
    color=alt.Color('neighbourhood_cleansed:N',
                    title='Neighborhood',
                    sort=alt.EncodingSortField(op='count', order='descending'),
                    scale=alt.Scale(scheme='tableau20')),
    order=alt.Order('count()', sort='descending')
).properties(title='Neighborhood Breakdown of Listings')

bar_property = alt.Chart(df_filtered).mark_bar().encode(
    x=alt.X('neighbourhood_cleansed:N',
            title='Neighborhood',
            sort=alt.EncodingSortField(field='neighbourhood_cleansed', op='count', order='descending')),
    y=alt.Y('count()', title='Number of Listings'),
    color=alt.Color('room_type:N',
                    title='Room Type',
                    scale=alt.Scale(
                        domain=['Entire home/apt', 'Private room', 'Shared room', 'Hotel room'],
                        range=['#1f77b4', '#d62728', '#2ca02c', '#ff7f0e']
                    ))
).properties(title='Property Types by Neighborhood')

bar_price = alt.Chart(df_filtered).mark_bar().encode(
    x=alt.X('median(price):Q', title='Median Nightly Price ($)'),
    y=alt.Y('neighbourhood_cleansed:N',
            title='Neighborhood',
            sort=alt.EncodingSortField(op='count', order='descending'))
).properties(title='Median Nightly Price by Neighborhood')

st.altair_chart(donut, use_container_width=True)
st.altair_chart(bar_property, use_container_width=True)
st.altair_chart(bar_price, use_container_width=True)
