
def style_chart(fig):

    fig.update_layout(
        template='plotly_white',
        font=dict(
            family='Arial',
            size=14,
            color='#334155'
        ),
        legend=dict(
            font=dict(
                color='#334155',
                size=13
            )
        )
    )

    fig.update_xaxes(
        tickfont=dict(
            color='#475569',
            size=12
        ),
        title_font=dict(
            color='#334155',
            size=13
        ),
        showgrid=True,
        gridcolor='#e2e8f0',
        zerolinecolor='#cbd5e1'
    )

    fig.update_yaxes(
        tickfont=dict(
            color='#475569',
            size=12
        ),
        title_font=dict(
            color='#334155',
            size=13
        ),
        showgrid=False,
        zerolinecolor='#cbd5e1'
    )

    return fig
