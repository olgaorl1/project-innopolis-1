from yandex_cloud_ml_sdk import YCloudML
from dotenv import load_dotenv
import os

load_dotenv()

YC_SECRET_KEY = os.getenv("YC_SECRET_KEY", "ВАШ_API_КЛЮЧ")
YC_FOLDER_ID = os.getenv("YC_FOLDER_ID", "ВАШ_ID_КЛАСТЕРА")

sdk = YCloudML(
    folder_id = YC_FOLDER_ID,
    auth = YC_SECRET_KEY
)