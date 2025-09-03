import streamlit as st
import pandas as pd
import preprocessor,helper
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.figure_factory as ff

df=pd.read_csv('athlete_events.csv')
region_df=pd.read_csv('noc_regions.csv')

df=preprocessor.preprocess(df,region_df)
st.sidebar.title('Olympics analysis')
st.sidebar.image('data:image/jpeg;base64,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')

user_menu= st.sidebar.radio(
    'Select an option',
    ('Medal tally','overall analysis','country_wise analysis','athlete_wise analysis')
)

# st.dataframe(df)
if user_menu== 'Medal tally':
    st.sidebar.header('Medal tally')
    years,country= helper.country_year_list(df)

    selected_year= st.sidebar.selectbox('Select year',years)
    selected_country= st.sidebar.selectbox('Select country', country)

    medal_tally= helper.fetch_medal_tally(df,selected_year,selected_country)
    if selected_year == 'overall' and selected_country == 'overall':
        st.title('overall analysis')
    if selected_year != 'overall' and selected_country== 'overall':
        st.title('medal tally in ' + str(selected_year) + ' olympics')
    if selected_year == 'overall' and selected_country != 'overall':
        st.title(selected_country + ' overall performance')
    if selected_year != 'overall' and selected_country != 'overall':
        st.title(selected_country + ' performance in ' + str(selected_year) + ' olympics')



    st.table(medal_tally)

if user_menu== 'overall analysis':
    editions= df['Year'].unique().shape[0] - 1
    cities= df['City'].unique().shape[0]
    sports= df['Sport'].unique().shape[0]
    events= df['Event'].unique().shape[0]
    athletes= df['Name'].unique().shape[0]
    nations= df['region'].unique().shape[0]

    st.title('Top statistics')
    col1, col2, col3 = st.columns(3)
    with col1:
        st.header('Editions')
        st.title(editions)
    with col2:
        st.header('Hosts')
        st.title(cities)
    with col3:
        st.header('Sports')
        st.title(sports)
    col1, col2, col3 = st.columns(3)
    with col1:
        st.header('Events')
        st.title(events)
    with col2:
        st.header('Nations')
        st.title(nations)
    with col3:
        st.header('Athletes')
        st.title(athletes)

    nations_over_time= helper.data_over_time(df,'region')
    fig = px.line(nations_over_time,
                  x='Edition', y='region')
    st.title('Participating nations over the years')
    # fig.show()
    st.plotly_chart(fig)

    events_over_time = helper.data_over_time(df, 'Event')
    fig = px.line(events_over_time,
                  x='Edition', y='Event')
    st.title('Events over the years')
    st.plotly_chart(fig)

    athlete_over_time = helper.data_over_time(df, 'Name')
    fig = px.line(athlete_over_time,
                  x='Edition', y='Name')
    st.title('Athletes over the years')
    st.plotly_chart(fig)

    st.title('No of events over time(every sport)')
    fig,ax= plt.subplots(figsize=(20,20))
    x = df.drop_duplicates(['Year', 'Sport', 'Event'])
    ax= sns.heatmap(x.pivot_table(index='Sport', columns='Year', values='Event', aggfunc='count').fillna(0).astype('int'),
                annot=True)
    st.pyplot(fig)

    st.title('Most successful athletes')
    sport_list= df['Sport'].unique().tolist()
    sport_list.sort()
    sport_list.insert(0,'overall')
    selected_sport= st.selectbox('Select sport',sport_list)

    x= helper.most_successful(df,selected_sport)
    st.table(x)

if user_menu== 'country_wise analysis':
    st.sidebar.title('country_wise analysis')
    country_list= df['region'].dropna().unique().tolist()
    country_list.sort()
    selected_country= st.sidebar.selectbox('Select country',country_list)

    country_df= helper.yearwise_medal_tally(df,selected_country)
    fig = px.line(country_df,
                  x='Year', y='Medal')
    st.title(selected_country+' Medal Tally over the years')
    st.plotly_chart(fig)

    st.title(selected_country +' excels in the following sports')
    pivot= helper.country_event_heatmap(df,selected_country)
    fig, ax = plt.subplots(figsize=(20, 20))
    ax = sns.heatmap(pivot, annot=True)
    st.pyplot(fig)


    st.title('Top 10 athletes of '+selected_country)
    top10_df= helper.most_successful_countrywise(df,selected_country)
    st.table(top10_df)

if user_menu== 'athlete_wise analysis':
    athlete_df= df.drop_duplicates(subset= ['Name','region'])

    x1 = athlete_df['Age'].dropna()
    x2 = athlete_df[athlete_df['Medal'] == 'Gold']['Age'].dropna()
    x3 = athlete_df[athlete_df['Medal'] == 'Silver']['Age'].dropna()
    x4 = athlete_df[athlete_df['Medal'] == 'Bronze']['Age'].dropna()

    fig = ff.create_distplot([x1, x2, x3, x4], ['overall age', 'gold medalist', 'silver medalist', 'bronze medalist'],
                             show_hist=False, show_rug=False)
    fig.update_layout(autosize= False, width= 1000,height= 600)
    st.title('Distribution of Age')
    st.plotly_chart(fig)

    x = []
    name = []
    famous_sports = ['Basketball', 'Judo', 'Football', 'Tug-Of-War', 'Athletics',
                     'Swimming', 'Badminton', 'Sailing', 'Gymnastics',
                     'Art Competitions', 'Handball', 'Weightlifting', 'Wrestling',
                     'Water Polo', 'Hockey', 'Rowing', 'Fencing', 'Shooting', 'Boxing', 'Taekwondo', 'Cycling',
                     'Diving', 'Canoeing',
                     'Tennis', 'Golf', 'Softball', 'Archery', 'Volleyball', 'Synchronized Swimming', 'Table Tennis',
                     'Baseball',
                     'Rhythmic Gymnastics', 'Rugby Sevens', 'Beach Volleyball', 'Triathlon', 'Rugby', 'Polo',
                     'Ice Hockey']
    for sport in famous_sports:
        temp_df = athlete_df[athlete_df['Sport'] == sport]
        x.append(temp_df[temp_df['Medal'] == 'Gold']['Age'].dropna())
        name.append(sport)
    fig = ff.create_distplot(x, name, show_hist=False, show_rug=False)

    fig.update_layout(autosize=False, width=1000, height=600)
    st.title('Distribution of Age wrt Sport(Gold medalist)')
    st.plotly_chart(fig)

    sport_list = df['Sport'].unique().tolist()
    sport_list.sort()
    sport_list.insert(0, 'overall')

    st.title('Height_vs_Weight')
    selected_sport = st.selectbox('Select sport', sport_list)

    temp_df= helper.weight_v_height(df,selected_sport)
    fig,ax= plt.subplots()
    sns.scatterplot(x='Weight',y='Height',data= temp_df,hue='Medal',style='Sex',s=60,ax=ax)
    st.pyplot(fig)

    st.title('Men vs Women participation over the years')
    final= helper.men_v_women(df)
    fig = px.line(final, x='Year', y=['Male', 'Female'])
    fig.update_layout(autosize=False, width=1000, height=600)
    st.plotly_chart(fig)








