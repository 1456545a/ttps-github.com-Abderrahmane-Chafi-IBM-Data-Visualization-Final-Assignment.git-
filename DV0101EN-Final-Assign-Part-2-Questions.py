
# Yearly Statistic Report Plots 
     # Check for Yearly Statistics.
    elif (input_year and selected_statistics=='...............') :
        yearly_data = data[data['Year'] == ......]
                              
..........
# Plot 1 :Yearly Automobile sales using line chart for the whole period.
............
        # grouping data for plotting.
		# Hint:Use the columns Year and Automobile_Sales.
        yas= data.groupby('Year')['Automobile_Sales'].mean().reset_index()
        Y_chart1 = dcc.Graph(figure=px.line(.................))
            
..........
# Plot 2 :Total Monthly Automobile sales using line chart.

..........
         # grouping data for plotting.
		# Hint:Use the columns Month and Automobile_Sales.
        mas=data.groupby(.............)
        Y_chart2 = dcc.Graph(figure=px.line(............,
            x='.....',
            y='......',
            title='Total Monthly Automobile Sales'))


 ..........
# Plot bar chart for average number of vehicles sold during the given year
............
         # grouping data for plotting.
		 # Hint:Use the columns Year and Automobile_Sales
        avr_vdata=yearly_data.groupby........................
        Y_chart3 = dcc.Graph( figure=.................,title='Average Vehicles Sold by Vehicle Type in the year {}'.format(input_year)))

..........
# Plot 4 Total Advertisement Expenditure for each vehicle using pie chart
          # grouping data for plotting.
		  # Hint:Use the columns Vehicle_Type and Advertising_Expenditure
         exp_data=yearly_data.groupby('.......')
        Y_chart4 = dcc.Graph(
            figure=px.pie(........., 
            values='......',
            names='......',
            title='Total Advertisment Expenditure for Each Vehicle'))
  return [
                html.Div(className='chart-item', children=[html.Div(children=Y_chart1),html.Div(children=Y_chart2)],style={'display':'flex'}),
                html.Div(className='chart-item', children=[...........],style={'display': 'flex'})
                ]

