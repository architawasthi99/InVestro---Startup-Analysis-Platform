
import streamlit as st


def show_investor_analysis(df):

    st.title("Investor Analysis")
    st.caption("Explore investment activities of different investors")

    selected_investor = st.sidebar.selectbox(
        "Select Investor",
        sorted(set(df['Investors'].str.split(',').sum()))
    )

    btn2 = st.sidebar.button(
        "Search",
        use_container_width=True
    )

    if btn2:

        investor_data = df[df['Investors'].str.contains(selected_investor,na=False)]
        investor_data=investor_data.sort_values(
            by='Date',
            ascending=False
        )

        st.subheader(f"Funding Analysis of {selected_investor}")

        st.dataframe(
            investor_data,
            use_container_width=True,
            hide_index=True
        )
