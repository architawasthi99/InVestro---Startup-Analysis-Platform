
import streamlit as st
import numpy as np
import plotly.express as px

from utils.helpers import prepare_funding_data
from utils.charts import style_chart


def show_overall_analysis(df):

    overall_df = prepare_funding_data(df)

    st.title("Overall Analysis")
    st.caption("Explore India's startup funding ecosystem")

    years = sorted(
        overall_df['Year'].dropna().unique().astype(int).tolist()
    )

    selected_year = st.selectbox(
        "Select Year",
        ['All Years'] + years
    )

    if selected_year != 'All Years':
        overall_df = overall_df[
            overall_df['Year'] == selected_year
        ]

    # KPI CALCULATIONS

    total_startups = overall_df['Startup'].nunique()

    total_funding = overall_df['InvestmentAmount_USD'].sum()

    total_investors = (
        overall_df['Investors']
        .dropna()
        .astype(str)
        .str.split(',')
        .explode()
        .str.strip()
        .replace('', np.nan)
        .dropna()
        .nunique()
    )

    total_industries = overall_df['Industry'].nunique()

    # KPI CARDS

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Startups", f"{total_startups:,}")
    col2.metric("Total Funding", f"${total_funding / 1e9:.2f}B")
    col3.metric("Total Investors", f"{total_investors:,}")
    col4.metric("Total Industries", f"{total_industries:,}")

    st.divider()

    # COMMON CHART SETTINGS

    chart_layout = dict(
        height=430,
        margin=dict(l=30, r=30, t=30, b=40),
        plot_bgcolor='white',
        paper_bgcolor='white',
        template='plotly_white',
        font=dict(
            family='Arial',
            color='#334155',
            size=14
        )
    )

    # 1. INDUSTRY-WISE FUNDING

    with st.container(border=True):

        st.subheader("Industry-wise Funding")

        industry = (
            overall_df.groupby('Industry')[
                'InvestmentAmount_USD'
            ]
            .sum()
            .sort_values(ascending=True)
            .tail(10)
        )

        if not industry.empty:

            fig = px.bar(
                x=industry.values,
                y=industry.index,
                orientation='h',
                labels={
                    'x': 'Funding (USD)',
                    'y': 'Industry'
                }
            )

            fig.update_traces(
                marker_color='#3478db',
                hovertemplate=(
                    '%{y}<br>'
                    'Funding: $%{x:,.0f}'
                    '<extra></extra>'
                )
            )

            fig.update_layout(
                **chart_layout,
                xaxis=dict(
                    title='Funding (USD)',
                    tickformat='~s',
                    gridcolor='#e2e8f0'
                ),
                yaxis=dict(
                    title='',
                    showgrid=False
                )
            )

            fig = style_chart(fig)

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.info("No industry data available.")

    st.divider()

    # 2. ANNUAL FUNDING TRENDS

    with st.container(border=True):

        st.subheader("Annual Funding Trends")

        yearly = (
            overall_df.dropna(subset=['Year'])
            .groupby('Year')['InvestmentAmount_USD']
            .sum()
            .reset_index()
        )

        if not yearly.empty:

            fig = px.line(
                yearly,
                x='Year',
                y='InvestmentAmount_USD',
                markers=True,
                labels={
                    'Year': 'Year',
                    'InvestmentAmount_USD': 'Funding (USD)'
                }
            )

            fig.update_traces(
                line=dict(
                    color='#2563eb',
                    width=3
                ),
                marker=dict(size=10),
                fill='tozeroy',
                fillcolor='rgba(37,99,235,0.10)',
                hovertemplate=(
                    'Year: %{x}<br>'
                    'Funding: $%{y:,.0f}'
                    '<extra></extra>'
                )
            )

            fig.update_layout(
                **chart_layout,
                xaxis=dict(
                    title='Year',
                    dtick=1,
                    gridcolor='#e2e8f0'
                ),
                yaxis=dict(
                    title='Funding (USD)',
                    tickformat='~s',
                    gridcolor='#e2e8f0'
                )
            )

            fig = style_chart(fig)

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.info("No yearly funding data available.")

    st.divider()

    # 3. FUNDING STAGE DISTRIBUTION

    with st.container(border=True):

        st.subheader("Funding Stage Distribution")

        stage = (
            overall_df['InvestmentType']
            .dropna()
            .value_counts()
            .reset_index()
        )

        stage.columns = ['Stage', 'Rounds']

        if not stage.empty:

            fig = px.pie(
                stage,
                names='Stage',
                values='Rounds',
                hole=0.55,
                color_discrete_sequence=[
                    '#2563eb',
                    '#8b5cf6',
                    '#f59e0b',
                    '#10b981',
                    '#64748b',
                    '#ec4899'
                ]
            )

            fig.update_traces(
                textposition='inside',
                textinfo='percent',
                textfont=dict(
                    color='white',
                    size=14
                ),
                hovertemplate=(
                    '%{label}<br>'
                    'Funding rounds: %{value}'
                    '<extra></extra>'
                )
            )

            fig.update_layout(
                height=450,
                margin=dict(
                    l=30,
                    r=30,
                    t=30,
                    b=60
                ),
                paper_bgcolor='white',
                plot_bgcolor='white',
                template='plotly_white',
                font=dict(
                    color='#334155',
                    size=14
                ),
                legend=dict(
                    orientation='h',
                    y=-0.12,
                    font=dict(
                        color='#334155',
                        size=13
                    )
                )
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.info("No funding stage data available.")

    st.divider()

    # 4. CITY-WISE STARTUP DISTRIBUTION

    with st.container(border=True):

        st.subheader("City-wise Startup Distribution")

        city = (
            overall_df.groupby('City')['Startup']
            .nunique()
            .sort_values(ascending=True)
            .tail(10)
        )

        if not city.empty:

            fig = px.bar(
                x=city.values,
                y=city.index,
                orientation='h',
                labels={
                    'x': 'Number of Startups',
                    'y': 'City'
                }
            )

            fig.update_traces(
                marker_color='#6366d8',
                hovertemplate=(
                    '%{y}<br>'
                    'Startups: %{x}'
                    '<extra></extra>'
                )
            )

            fig.update_layout(
                **chart_layout,
                xaxis=dict(
                    title='Number of Startups',
                    gridcolor='#e2e8f0'
                ),
                yaxis=dict(
                    title='',
                    showgrid=False
                )
            )

            fig = style_chart(fig)

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.info("No city data available.")

    st.divider()

    # 5. TOP 10 FUNDED STARTUPS

    with st.container(border=True):

        st.subheader("Top 10 Funded Startups")

        top_startups = (
            overall_df.groupby('Startup')[
                'InvestmentAmount_USD'
            ]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
        )

        top_startups.insert(
            0,
            'Rank',
            range(1, len(top_startups) + 1)
        )

        top_startups['Funding (USD)'] = (
            top_startups['InvestmentAmount_USD']
            .apply(lambda x: f"${x:,.0f}")
        )

        top_startups = top_startups[
            ['Rank', 'Startup', 'Funding (USD)']
        ]

        st.dataframe(
            top_startups,
            use_container_width=True,
            hide_index=True,
            height=390
        )

    st.caption(
        "InVestro | Startup Funding & Investment Analytics"
    )
