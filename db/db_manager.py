"""Index of the recorded videos, stored in the `records` collection of MongoDB.

One document per recording::

    {"Path": "captures_out2\\rec_<timestamp>.mp4", "Number of Frames": 154, "Timestamp": "<timestamp>"}
"""

from pymongo.errors import PyMongoError
from db.db_config import db
import datetime

def insert_record(record_path, frames_num, timestamp):
    """Add a recording to the index and return its id (None if MongoDB is unreachable)."""
    record = {
        "Path": record_path,
        "Number of Frames": frames_num,
        "Timestamp": timestamp,
    }
    try:
        res = db.records.insert_one(record)
    except PyMongoError as e:  # the video file is kept, only the index entry is lost
        print(f'Could not save the record in MongoDB: {e}')
        return None
    return res.inserted_id

def get_records_by_date(date):
    """Recordings of one day, `date` as 'YYYY-MM-DD'."""
    date = datetime.datetime.strptime(date, "%Y-%m-%d")
    start_date = datetime.datetime(date.year, date.month, date.day, 0, 0, 0, 000000)
    end_date = datetime.datetime(date.year, date.month, date.day, 23, 59, 59, 999999)

    return db.records.find({"Timestamp": {'$gte': start_date, '$lte': end_date}})

def get_record_by_date_range(date1, date2):
    """Recordings from the start of `date1` to the end of `date2` ('YYYY-MM-DD')."""
    date1 = datetime.datetime.strptime(date1, "%Y-%m-%d")
    date2 = datetime.datetime.strptime(date2, "%Y-%m-%d")

    start_date = datetime.datetime(date1.year, date1.month, date1.day, 0, 0, 0, 000000)
    end_date = datetime.datetime(date2.year, date2.month, date2.day, 23, 59, 59, 999999)

    return db.records.find({"Timestamp": {'$gte': start_date, '$lte': end_date}})

def get_record_by_time_range(start_time, end_time):
    """Recordings between two instants given as 'YYYY-MM-DD HH:MM:SS'."""
    start_time = datetime.datetime.strptime(start_time, "%Y-%m-%d %H:%M:%S")
    end_time = datetime.datetime.strptime(end_time, "%Y-%m-%d %H:%M:%S")
    start_time = datetime.datetime(start_time.year, start_time.month, start_time.day, start_time.hour, start_time.minute, start_time.second, 000000)
    end_time = datetime.datetime(end_time.year, end_time.month, end_time.day, end_time.hour, end_time.minute, end_time.second, 000000)

    return db.records.find({"Timestamp": {'$gte': start_time, '$lte': end_time}})

def get_records_all():
    """The 20 most recent recordings (shown in the Playback tab)."""
    return db.records.find().sort({"Timestamp": -1}).limit(20)

def delete_record(record):
    """Delete the document matching `record` (same Path, Number of Frames and Timestamp)."""
    try:
        db.records.delete_one(record)
    except :
        print('row deletion failed !')
