import os
from dotenv import load_dotenv
import sys
import json

load_dotenv()
import pandas as pd
import numpy as np
import pymongo
from networksecurity.logging.logger import logging
from networksecurity.exception.exception import NetworkSecurityException

import certifi

MONGO_DB_URL = os.getenv("MONGO_DB_URL")

ca=certifi.where()

class NetworkDataExtract():
    def __init__(self):
        try:
            pass
        except Exception as e:
            raise NetworkSecurityException(e, sys)

    def csv_to_json(self, csv_file_path: str) -> list:
        try:
            df = pd.read_csv(csv_file_path)
            df.reset_index(drop=True, inplace=True)
            json_data = list(json.loads(df.T.to_json()).values())
            return json_data
        except Exception as e:
            raise NetworkSecurityException(e, sys)

    def insert_data_mongodb(self, records,databse,collection):
        try:
            self.database = databse
            self.collection = collection
            self.records = records

            self.mongo_client=pymongo.MongoClient(MONGO_DB_URL)
            self.database=self.mongo_client[self.database]

            self.collection=self.database[self.collection]
            self.collection.insert_many(self.records)
            return(len(self.records))
        except Exception as e:
            raise NetworkSecurityException(e, sys)

if __name__ == "__main__":
    FILE_PATH = "Network_Data/phisingData.csv"
    DATABASE = "NetworkSecurity"
    COLLECTION = "NeteworkData"
    networkObj = NetworkDataExtract()
    records=networkObj.csv_to_json(FILE_PATH)
    no_of_records = networkObj.insert_data_mongodb(records,DATABASE,COLLECTION)
    print(f"Total number of records inserted in the database: {no_of_records}")