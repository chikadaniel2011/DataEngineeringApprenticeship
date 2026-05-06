#%%
import pandas as pd
import numpy as np
##import folium # pip install --target PATH folium
#%%
class police_api_query:
    def __init__(self, lat = 52.237203, long = -0.897034,
                 year = 2024, month = '11'):
        """
        initialises the API class and loads attributes
            lat: Lattitude of the coordinate
            long: Longitude of the coordinate
            year: (YYYY) year to query
            month: (MM) number of the month to query
        """
        self.lat = lat
        self.long = long
        self.year = year
        self.month = month
        return
    def query_api(self):
        """
        Produces and runs an API query, puling data from the Police National
        Database.
        """
        query = f'https://data.police.uk/api/crimes-street/all-crime?date='\
            f'{self.year}-{self.month}&lat='\
            f'{self.lat}&lng={self.long}'
        try:
            self.data = pd.read_json(query)
            if self.data.shape[0] == 0:
                print("Warning: no data recovered")
        except:
            print("Bad HTTP request!")
       
        return self.data
    def data_process(self):
        data = self.data
        data['latitude'] = None
        data['longitude'] = None
        data['outcome_stat'] = None
        data['outcome_date'] = None
 
        for r in range(data.shape[0]):
            try:
                data.iloc[r,9] = data.iloc[r,2]['latitude']
                data.iloc[r,10] = data.iloc[r,2]['longitude']
            except TypeError as e:
                raise TypeError(f'No data in location column. Row: {r}. {e}')
            if data.iloc[r,4] != None:
                data.iloc[r,11] = data.iloc[r,2]['category']
                data.iloc[r,12] = data.iloc[r,2]['date']
            else:
                raise TypeError(f'No data in outcome column. Row: {r}.')
        data = data.drop(columns=['location','outcome_status',
                                  'context','location_subtype'])
        self.data = data
        return self.data
    def data_aggregate(self):
        grouped_data = self.data.groupby(['latitude','longitude']).agg(
            count = ('id','count')
        )
        self.grouped_data = grouped_data
        return grouped_data
 