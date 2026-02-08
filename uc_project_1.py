import datetime
import time
import pandas as pd

import numpy as np

CITY_DATA = {'chicago': 'chicago.csv',
             'new york city': 'new_york_city.csv',
             'washington': 'washington.csv'}
# defining the variables used to get filtered by user
cities_list = CITY_DATA.keys()
month_list = ['january', 'february', 'march', 'april', 'may', 'june', 'all']
day_list = ['saturday', 'sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'all']


def get_filters():
    """
    Asks user to specify a city, month, and day to analyze.

    Returns:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    """
    print('Hello! Let\'s explore some US bikeshare data!')
    # get user input for city (chicago, new york city, washington). HINT: Use a while loop to handle invalid inputs
    city = input('which city you would like to investigate: ').lower()
    while city not in cities_list:
        city = input('Sorry, something went wrong, make sure you enter a city of the following '
                     'cities\n-chicago \n-new york city \n-washington\n'
                     'which city you would like to investigate: ')

    # get user input for month (all, january, february, ... , june)
    # adding .lower(), .replace() in order to convert user input all to small and remove any
    # potential space
    while True:
        month = input('For which month are you looking for insights: ').lower().replace(" ", "")
        if month in month_list:
            break
        else:
            print('please provide the month name like\n'
                  'january,... june or you can type "all"\n')

    # get user input for day of week (all, monday, tuesday, ... sunday)
    while True:
        day = input('For which day are you looking for insights: ').lower().replace(" ", "")
        if day in day_list:
            break
        else:
            print('please provide the day name like\n'
                  'saturday,... friday or you can type "all"')

    print('-'*90)
    return city, month, day


def load_data(city, month, day):
    """
    Loads data for the specified city and filters by month and day if applicable.

    Args:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    Returns:
        df - Pandas DataFrame containing city data filtered by month and day
    """
    df = pd.read_csv(CITY_DATA[city])
    df['Start Time'] = pd.to_datetime(df['Start Time'])
    df['month'] = df['Start Time'].dt.month
    df['day_of_week'] = df['Start Time'].dt.day_name()
    df['start_hour'] = df['Start Time'].dt.hour

    if month != 'all':
        month = month_list.index(month) + 1
        df = df[df['month'] == month]

    if day != 'all':
        df = df[df['day_of_week'] == day.title()]

    return df


def time_stats(df):
    """Displays statistics on the most frequent times of travel."""

    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

    # display the most common month
    print(f'The most common \'month\' is: {month_list[df["month"].mode()[0] -1].title()}')

    # display the most common day of week
    print(f'The most common \'day\' is: {df["day_of_week"].mode()[0]}')

    # display the most common start hour
    print(f'The most common \'start hour\' is: {df["start_hour"].mode()[0]}:00')

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*90)


def station_stats(df):
    """Displays statistics on the most popular stations and trip."""

    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    # display most commonly used start station
    print(f"{df['Start Station'].mode()[0]} is the most common start station")

    # display most commonly used end station
    print(f"{df['End Station'].mode()[0]} is the most common end station")

    # display most frequent combination of start station and end station trip
    source_of_start_end = ('from: ' + df['Start Station'] + ' ,to: ' + df['End Station'])
    # MC_start_end = source_of_start_end.mode()[0]
    print(f'the most common trip is {source_of_start_end.mode()[0]}')

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*90)


def trip_duration_stats(df):
    """Displays statistics on the total and average trip duration."""

    print('\nCalculating Trip Duration...\n')
    start_time = time.time()

    # display total travel time
    print(f"Total travel time:\ntotal travel time is"
          f" {df['Trip Duration'].sum()} seconds, or:\n{convert_sec_to_day(df['Trip Duration'].sum())}")

    # display mean travel time
    print(f"mean travel time:\nmean travel time is: {df['Trip Duration'].mean()} seconds, "
          f"or:\n{convert_sec_to_day(df['Trip Duration'].mean())}")

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*90)


def user_stats(df):
    """Displays statistics on bikeshare users."""

    print('\nCalculating User Stats...\n')
    start_time = time.time()

    # Display counts of user types
    print(f"Total users of the system is {df['User Type'].value_counts().sum()} users\n"
          f"divided to: \n{df['User Type'].value_counts()}")

    # Display counts of gender
    if 'Gender' in df:
        print(f"segments of users based upon gender \n{df['Gender'].value_counts()}")
    else:
        print('the data does\'t contain gender information for this city')

    # Display earliest, most recent, and most common year of birth
    if 'Birth Year' in df:
        print(f"the earliest year of birth is: {int(df['Birth Year'].min())}\n"
              f"the most recent year of birth is: {int(df['Birth Year'].max())}\n"
              f"the most common year of birth is: {int(df['Birth Year'].mode()[0])}")
    else:
        print('the data does not contain birth year information for this city')

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*90)


def convert_sec_to_day(n):
    """
    convert the input argument to int. value then Return seconds calculated from time
    intervals as number into days, hours, minutes and seconds.

    arg
    number value.

    return
    integer value of days, hours, minutes, seconds in a 'f-string' str.
    """
    day = int(n // (24 * 3600))
    n = n % (24 * 3600)
    hour = int(n // 3600)
    n %= 3600
    minutes = int(n // 60)
    n %= 60
    seconds = int(n)
    return f'{day} days,{hour} hours,{minutes} minutes,{seconds} seconds'


def show_rows(df):
    """
    show rows 5 by 5 every time the answer is 'yes'.
    arg
    user input that is forced to lower with no spaces.

    return
    first 5 rows of the data frame then the next 5 rows each time the answer is 'yes'.
    """

    n = 0
    answer = ['yes', 'no']
    user_answer = input('would you lke to see the first 5 rows of data: ').lower().replace(" ", "")
    while True:
        if user_answer not in answer:
            print('please provide correct answer, either yes or no')
            user_answer = input('would you lke to see the first 5 rows of data: ')
        elif user_answer != 'no':
            print(df[n:n+5])
            n += 5
            user_answer = input('would you lke to see 5 more rows of data: ').lower().replace(" ", "")
        else:
            break


def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        time_stats(df)
        station_stats(df)
        trip_duration_stats(df)
        user_stats(df)
        show_rows(df)

        restart = input('\nWould you like to restart? Enter yes or no.\n')
        if restart.lower() != 'yes':
            break


if __name__ == "__main__":
    main()
