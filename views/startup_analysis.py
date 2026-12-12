
import streamlit as st


def show_startup_analysis(df):

    st.title("Startup Analysis")
    st.caption("Explore funding details of individual startups")

    industries = df['Industry'].dropna().unique().tolist()

    selected_industry = st.sidebar.selectbox(
        "Select Industry",
        sorted(industries)
    )

    startups = sorted(
        df[df['Industry'] == selected_industry]['Startup']
        .dropna()
        .unique()
        .tolist()
    )

    selected_startup = st.sidebar.selectbox(
        "Select Startup",
        startups
    )

    btn1 = st.sidebar.button(
        "Search",
        use_container_width=True
    )

    if btn1:

        startup_data = df[
            (df['Startup'] == selected_startup) &
            (df['Industry'] == selected_industry)
        ]

        st.subheader(f"Funding Analysis of {selected_startup}")

        st.dataframe(
            startup_data,
            use_container_width=True,
            hide_index=True
        )
