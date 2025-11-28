import pandas as pd

data = pd.read_csv('adult.data.csv')

def race_col():
    d = data['race'].value_counts()
    print(d)

def avg_men_age():
    d = data[data['sex'] == 'Male']['age'].mean()
    print(d)

def bachelors_percentage():
    d = data[data['education'] == 'Bachelors'].shape[0]
    a = data['education'].shape[0]
    p = (d/a)*100
    print(p)

def adv_edu_more_50k():
    higher_edu = ['Bachelors', 'Masters', 'Doctorate']
    d = data[(data['education'].isin(higher_edu)) & (data['salary'] == '>50K')].shape[0]
    a = data[data['education'].isin(higher_edu)].shape[0]
    p = (d / a) * 100
    print(p)

def non_adv_edu_more_50k():
    higher_edu = ['Bachelors', 'Masters', 'Doctorate']
    lower_edu_filter = ~data['education'].isin(higher_edu)
    d = data[(lower_edu_filter) & (data['salary'] == '>50K')].shape[0]
    a = data[lower_edu_filter].shape[0]
    p = (d / a) * 100
    print(p)

def min_work_hours():
    d = data['hours-per-week'].min()
    print(d)

def min_work_hours_more_50k():
    min_hours = data['hours-per-week'].min()
    d = data[(data['hours-per-week'] == min_hours) & (data['salary'] == '>50K')].shape[0]
    a = data[data['hours-per-week'] == min_hours].shape[0]
    p = (d/a)*100
    print(p)

def country_highest_earning():
    country_total = data['native-country'].value_counts()
    country_rich = data[data['salary'] == '>50K']['native-country'].value_counts()
    rich_percentage = (country_rich / country_total) * 100
    highest_country = rich_percentage.idxmax()
    highest_percentage = rich_percentage.max()
    print(highest_country, highest_percentage)

def top_occupation_india():
    india_data = data[data['native-country'] == 'India']
    top_occupation = india_data[india_data['salary'] == '>50K']['occupation'].value_counts().idxmax()
    print(top_occupation)