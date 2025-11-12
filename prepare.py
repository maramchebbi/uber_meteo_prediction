def prepare():
	data = pd.read_csv('nyc_taxi_trip_duration.csv')
	weather = pd.read_csv('nyc_2016_weather.csv')
	data=data.merge(weather, how='left', left_on=pd.to_datetime(data['dropoff_datetime']).dt.date, right_on=pd.to_datetime(weather['date']).dt.date)
	data.drop(['key_0','date'],axis=1, inplace=True)
	data['precipitation'].replace('T','0', inplace=True)
	data['snow fall'].replace('T','0', inplace=True)
	data['snow fall']=data['snow fall'].astype('float64')
	data['snow depth'].replace('T','0', inplace=True)
	data['snow depth']=data['snow depth'].astype('float64')
	date_pick = pd.DatetimeIndex(data['pickup_datetime'])
	data['day_of_month'] = date_pick.strftime("%d")
	data['weekday'] = date_pick.strftime("%A")
	data['month_pick'] = date_pick.month
	data['hour_pick'] = date_pick.strftime("%H")
	timedelta=pd.to_datetime(data['dropoff_datetime'])-pd.to_datetime(data['pickup_datetime'])
	data['validation']=round(timedelta.dt.total_seconds(),0)==data['trip_duration']
	data.drop('validation',axis=1,inplace=True) # Hence is not usable in future
	data = data.drop(columns = ['pickup_datetime','dropoff_datetime'])
	
