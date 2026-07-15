import requests
import xml.etree.ElementTree as ET

import os
from dotenv import load_dotenv

load_dotenv()

SERVICE_KEY = os.getenv("SERVICE_KEY")

def fetch_apt_trade(LAWD_CD, DEAL_YMD):

    serviceKey = "8cb337c7869cd0fca833b6b0e7d0a5b6c42ed84dddd05a28eee2718bd4d07fb8"
    URL = "https://apis.data.go.kr/1613000/RTMSDataSvcAptTrade/getRTMSDataSvcAptTrade"

    params = {
        "serviceKey": serviceKey,
        "LAWD_CD": LAWD_CD,
        "DEAL_YMD": DEAL_YMD
    }

    response = requests.get(URL, params=params)
    root = ET.fromstring(response.content)

    items = root.findall("./body/items/item")
    print(items)
    print(len(items))

    results = []
    for item in items:
        row = {}
        for child in item:
            row[child.tag] = child.text

        results.append(row)

    return results