import streamlit as st
import altair as alt
import pandas as pd
import numpy as np
import os

st.title('Lemonade Analysis')

# load data
data_url = 'https://raw.githubusercontent.com/asmalizaa/pythongeek/master/data/Lemonade.csv'
data = pd.read_csv(data_url)

# drop unnamed columns
data = data.loc[:, ~data.columns.str.contains('^Unnamed')]

# convert date columns to date and drop time
for column in data.select_dtypes(include='object').columns:
    try:
        data['Date'] = pd.to_datetime(data['Date']).dt.date
    except Exception:
        pass

# create a new column month after column Date
data.insert(data.columns.get_loc('Date') + 1, 'Month', pd.to_datetime(data['Date']).dt.month)

# dictionary to map month numbers to month names
month_names = {1: 'January', 2: 'February', 3: 'March', 4: 'April', 5: 'May', 6: 'June', 7: 'July', 8: 'August', 9: 'September', 10: 'October', 11: 'November', 12: 'December'}

st.subheader('Raw data')
st.write(data)
    
# show summary statistics for numerical columns except the month column
st.subheader('Summary statistics')
st.write(data.drop(columns=['Month']).describe())

# add paragraph explaining the statistics for numerical columns
st.write("The table above shows summary statistics for the numerical columns in the dataset, excluding the month column. This includes measures such as mean, standard deviation, minimum, and maximum values.")
st.write("It can be seen that the highest sales is 43 and the lowest sales is 7.")

# add paragraph explaining the total sales for each month chart
st.write("The bar chart below shows the total sales for each month. This helps to visualize the seasonal trends in lemonade sales.")

# plot total sales for each month, display as bar chart
st.subheader('Total sales for each month')
monthly_sales = data.groupby('Month')['Sales'].sum()
# replace month numbers with month names for better readability in the chart, 
# keep the order of months correct in the chart in chronological order
monthly_sales = monthly_sales.reindex(range(1, 13))
monthly_sales.index = monthly_sales.index.map(lambda x: month_names[x])
chart = alt.Chart(monthly_sales.rename_axis('Month').reset_index()).mark_bar().encode(
    x=alt.X('Month', sort=list(month_names.values())),
    y='Sales',
)
st.altair_chart(chart)

# add check box to allow filtering by month
filter_by_month = st.checkbox('Filter by month')
if filter_by_month:
    selected_month = st.selectbox('Select month', list(month_names.values()))
    data = data[data['Month'] == list(month_names.keys())[list(month_names.values()).index(selected_month)]]    
    st.write(f"Filtered data for {selected_month}")
    st.write(data)
    st.write(f"Total sales for {selected_month}: {data['Sales'].sum()}")
    st.write(f"Average sales for {selected_month}: {data['Sales'].mean()}")
    st.write(f"Maximum sales for {selected_month}: {data['Sales'].max()}")
    st.write(f"Minimum sales for {selected_month}: {data['Sales'].min()}")
    st.write(f"Number of sales records for {selected_month}: {data.shape[0]}")
    
st.write("Next, we analyze the factors affecting lemonade sales, such as temperature and rainfall.")

# add paragraph explaining regression analysis for temperature and rainfall vs sales
st.write("The following sections show the correlation between temperature and sales, as well as rainfall and sales. This helps to understand how weather conditions impact lemonade sales.")

# show correlation score for temperature vs sales  
st.subheader('Correlation matrix for temperature vs sales')
st.write(data[['Temperature', 'Sales']].corr())

# scatter plot to show correlation for temperature vs sales
st.subheader('Correlation for temperature vs sales')
st.scatter_chart(data, x='Temperature', y='Sales')

st.write("The scatter plot above shows a strong positive correlation between temperature and sales, indicating that higher temperatures are associated with increased lemonade sales. " \
"The correlation matrix above also confirms this relationship, showing a high positive correlation coefficient between temperature and sales. " \
"The analysis for rainfall and sales will follow a similar approach, helping to understand how rainfall impacts lemonade sales.")

# calculate correlation for rainfall vs sales
st.subheader('Correlation matrix for rainfall vs sales')
st.write(data[['Rainfall', 'Sales']].corr())

# scatter plot to show correlation for rainfall vs sales
st.subheader('Correlation for rainfall vs sales')
st.scatter_chart(data, x='Rainfall', y='Sales')
st.write("The scatter plot above shows the relationship between rainfall and sales. A negative correlation is expected, indicating that higher rainfall may lead to lower lemonade sales. " \
"The correlation matrix above also confirms this relationship, showing a negative correlation coefficient between rainfall and sales.") 

# analyze the correlation between flyers and sales
st.subheader('Correlation matrix for flyers vs sales')
st.write(data[['Flyers', 'Sales']].corr())

# scatter plot to show correlation for flyers vs sales
st.subheader('Correlation for flyers vs sales')
st.scatter_chart(data, x='Flyers', y='Sales')
st.write("The scatter plot above shows the relationship between flyers and sales. A positive correlation is expected, indicating that more flyers may lead to higher lemonade sales. " \
"The correlation matrix above also confirms this relationship, showing a positive correlation coefficient between flyers and sales.") 

# add summary section for overall analysis
st.subheader('Summary')
st.write("In summary, temperature has a strong positive impact on lemonade sales, while rainfall tends to negatively affect sales. Flyers also show a positive correlation with sales, indicating that marketing efforts can boost lemonade sales. Understanding these relationships can help in planning and optimizing lemonade sales strategies based on weather conditions and promotional activities.")