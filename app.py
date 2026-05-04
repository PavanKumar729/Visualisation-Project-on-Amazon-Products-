import streamlit as st
import matplotlib.pyplot as plt 
import pandas as pd
import seaborn as sns

@st.cache_data
def load_data(dataset):
    afp = pd.read_csv(dataset,sep=',')
    
    # Drop rows where 'brand','title','price' or 'rating' are missing
    afp= afp.dropna(subset=['price', 'rating','brand','title'])

    # Counting the quantity of products across each brand
    total_brand = afp['brand'].value_counts()

    # Getting the indexes of brands with more than 10 products
    valid_brands = total_brand[total_brand>10].index

    # Filtering by removing the brands having less than 10 products
    afp_filtered = afp[afp['brand'].isin(valid_brands)]
    return afp_filtered

afp_filtered = load_data('products.csv')

#1. Plotting median price for each brand 
def median_priceplot(dataset): 

    # Collecting the median price for each brand due to our skewed plot on the price distribution
    average_prices = dataset.groupby('brand')['price'].median().sort_values(ascending=False).head(15)

    # Configuring the plot for the top 15 brands by Average Price
    fig, ax = plt.subplots(figsize=(5,5))

    sns.barplot(x=average_prices.values,y=average_prices.index,hue=average_prices.index,ax=ax,legend=False)
    ax.set_title('Top 15 Brands by Median Price')
    ax.set_xlabel("Median Price")
    ax.set_ylabel("Brands")
    fig.tight_layout()

    return fig 


#2. Plotting Top 15 brands by Average Rating

def avg_ratingplot(dataset):

    # Collecting the top 15 brands based on ratings
    best_brands = dataset.groupby('brand')['rating'].mean().sort_values(ascending=False).head(15)

    # Using raw data due to boxplots 
    afp_top = dataset[dataset['brand'].isin(best_brands.index)]

    # Configuring the plot for the top 15 brands by Average Rating
    fig, ax = plt.subplots(figsize=(5,5))
    sns.boxplot(data=afp_top,x='rating',y='brand')
    ax.set_title('Top 15 Brands by Average Rating')
    ax.set_xlabel("Rating")
    ax.set_ylabel("Brands")
    fig.tight_layout()

    return fig

st.title("Amazon Products Analysis Dashboard")

plotting_options = {
    'Top Brands by Median Price': median_priceplot,
    'Top Brands by Average Rating': avg_ratingplot
}

plot_selection = st.selectbox('Choose any plot to display',list(plotting_options.keys()))

fig = plotting_options[plot_selection](afp_filtered)
st.pyplot(fig)