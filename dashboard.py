import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

# Load dataset
data = pd.read_excel(r"C:\Users\Arshad\Downloads\Afroz Data Analytics\automobile_sales.xlsx")

# Create app
app = Dash(__name__)

# Layout
app.layout = html.Div([

    html.H1("Automobile Statistics Dashboard"),

    dcc.Dropdown(
        id='dropdown-statistics',
        options=[
            {'label': 'Yearly Statistics', 'value': 'Yearly Statistics'},
            {'label': 'Recession Period Statistics', 'value': 'Recession Period Statistics'}
        ],
        value='Yearly Statistics'
    ),

    dcc.Dropdown(
        id='select-year',
        options=[{'label': i, 'value': i} for i in sorted(data['Year'].unique())],
        value=min(data['Year'])
    ),

    html.Div(id='output-container')
])

# Callback
@app.callback(
    Output('output-container', 'children'),
    [Input('dropdown-statistics', 'value'),
     Input('select-year', 'value')]
)

def update_graph(selected_statistics, selected_year):

    if selected_statistics == 'Recession Period Statistics':

        recession_data = data[data['Recession'] == 1]

        fig = px.line(
            recession_data,
            x='Year',
            y='Automobile_Sales',
            color='Vehicle_Type',
            title='Sales During Recession'
        )

        return dcc.Graph(figure=fig)

    else:

        yearly_data = data[data['Year'] == selected_year]

        fig = px.bar(
            yearly_data,
            x='Vehicle_Type',
            y='Automobile_Sales',
            color='Vehicle_Type',
            title='Yearly Vehicle Sales'
        )

        return dcc.Graph(figure=fig)

# Run app
if __name__ == '__main__':
    app.run(debug=True)