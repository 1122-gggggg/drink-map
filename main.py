from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI()

# 模擬台灣飲料店資料（擴充各地區）
SHOPS = [
    # 台北
    {"id": 1, "name": "50嵐 (台北車站店)", "lat": 25.0478, "lng": 121.5170, "brand": "50嵐", "address": "台北市中正區"},
    {"id": 2, "name": "清心福全 (西門店)", "lat": 25.0422, "lng": 121.5080, "brand": "清心福全", "address": "台北市萬華區"},
    {"id": 3, "name": "春水堂 (信義店)", "lat": 25.0330, "lng": 121.5654, "brand": "春水堂", "address": "台北市信義區"},
    {"id": 4, "name": "迷客夏 (公館店)", "lat": 25.0150, "lng": 121.5330, "brand": "迷客夏", "address": "台北市大安區"},
    {"id": 5, "name": "可不可熟成紅茶 (中山店)", "lat": 25.0520, "lng": 121.5200, "brand": "可不可熟成紅茶", "address": "台北市中山區"},
    {"id": 6, "name": "麻古茶坊 (大安店)", "lat": 25.0335, "lng": 121.5434, "brand": "麻古茶坊", "address": "台北市大安區"},
    {"id": 7, "name": "茶湯會 (市府店)", "lat": 25.0400, "lng": 121.5640, "brand": "茶湯會", "address": "台北市信義區"},
    
    # 新竹
    {"id": 8, "name": "河堤上的貓", "lat": 24.8055, "lng": 120.9745, "brand": "獨立品牌", "address": "新竹市東區"},
    {"id": 9, "name": "五十嵐 (竹科店)", "lat": 24.7820, "lng": 121.0116, "brand": "50嵐", "address": "新竹市東區"},

    # 台中
    {"id": 10, "name": "春水堂 (創始店)", "lat": 24.1437, "lng": 120.6659, "brand": "春水堂", "address": "台中市西區"},
    {"id": 11, "name": "八曜和茶 (一中店)", "lat": 24.1524, "lng": 120.6860, "brand": "八曜和茶", "address": "台中市北區"},
    {"id": 12, "name": "得正 (勤美店)", "lat": 24.1501, "lng": 120.6650, "brand": "得正", "address": "台中市西區"},
    
    # 台南
    {"id": 13, "name": "甜又鮮", "lat": 22.9922, "lng": 120.2030, "brand": "甜又鮮", "address": "台南市中西區"},
    {"id": 14, "name": "藥師的私房紅茶", "lat": 22.9972, "lng": 120.2016, "brand": "藥師的私房紅茶", "address": "台南市中西區"},
    {"id": 15, "name": "波哥茶飲", "lat": 22.9877, "lng": 120.2114, "brand": "波哥", "address": "台南市東區"},

    # 高雄
    {"id": 16, "name": "麻古茶坊 (裕誠店)", "lat": 22.6631, "lng": 120.3013, "brand": "麻古茶坊", "address": "高雄市左營區"},
    {"id": 17, "name": "神農本舖", "lat": 22.6393, "lng": 120.3015, "brand": "獨立品牌", "address": "高雄市三民區"},
    {"id": 18, "name": "烏弄 (瑞豐店)", "lat": 22.6651, "lng": 120.2987, "brand": "烏弄", "address": "高雄市鼓山區"}
]

@app.get("/api/shops")
def get_shops():
    return SHOPS

# 掛載靜態檔案目錄
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def read_root():
    return FileResponse("static/index.html")
