from config.mongo import game_collection
import pandas as pd
def game_update(dataframe: pd.DataFrame):
    for index, row in dataframe.iterrows():
        title_kor: str = row['title(kor)']
        title_eng: str = row['title(eng)']
        release: str = row['releaseDate']
        
        print(f"Updating game: {title_kor} ({title_eng}) - Release Date: {release}")
        
        filter_condition = {
            '$or': [
                {'autokwd': title_eng.lower()},
                {'autokwd': title_kor}
            ]
        }
        
        result = game_collection.find_one_and_update(
            filter_condition,
            {'$set': {
                "trending_games": True,
            }}
        )
        print(result)