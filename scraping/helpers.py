import pytz, os
from datetime import datetime


# Get timestamp now
def get_timestamp_now():
    return datetime.now(tz=pytz.UTC).strftime("%d-%m-%y_%H-%M-%S")


# Convert from epoch to UTC date and time in ISO format
def epoch_to_UTC_datetime(epoch: int) -> str:
    return datetime.fromtimestamp(epoch, tz=pytz.UTC).isoformat()


# Clear contents of given folder
def clear_folder(folder_path):
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        if os.path.isfile(file_path):
            os.remove(file_path)
