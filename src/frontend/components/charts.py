import plotly.express as px
import streamlit as st
import pandas as pd


def bar_chart(df, x, y, title):
    fig = px.bar(
        df,
        x=x,
        y=y,
        title=title,
        text_auto=True
    )

    fig.update_layout(
        height=450
    )

    st.plotly_chart(fig, width="stretch")


def pie_chart(df, names, values, title):

    fig = px.pie(
        df,
        names=names,
        values=values,
        title=title
    )

    st.plotly_chart(fig, width="stretch")


def line_chart(df, x, y, title):

    fig = px.line(
        df,
        x=x,
        y=y,
        markers=True,
        title=title
    )

    st.plotly_chart(fig, width="stretch")