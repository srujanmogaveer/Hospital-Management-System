import os
from dotenv import load_dotenv
import dj_database_url
import urllib.parse

load_dotenv()
url = os.environ.get('DATABASE_URL')
try:
    config = dj_database_url.parse(url)
    print("SUCCESS")
except Exception as e:
    open("error_msg.txt", "w").write(str(e))
    print("WROTE ERROR TO error_msg.txt")
