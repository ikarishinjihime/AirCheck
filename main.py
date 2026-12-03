import csv
import os

import requests

from api import CITIES, get_weather, get_dust
from judge import pm10_grade, pm25_grade, make_advice

HISTORY_FILE = "history.csv"


def show_result(city, weather, dust, advice):
    print()
    print(f"[{city}] {weather['time'].replace('T', ' ')} 기준")
    print("-" * 32)
    print(f"미세먼지   {dust['pm10']:>6.1f} ㎍/㎥  {pm10_grade(dust['pm10'])}")
    print(f"초미세먼지 {dust['pm25']:>6.1f} ㎍/㎥  {pm25_grade(dust['pm25'])}")
    print(f"기온       {weather['temp']:>6.1f} ℃")
    print(f"강수량     {weather['rain']:>6.1f} mm  (강수확률 {weather['rain_prob'] or 0}%)")
    print("-" * 32)
    for line in advice:
        print("▶", line)


def save_history(city, weather, dust):
    is_new = not os.path.exists(HISTORY_FILE)
    with open(HISTORY_FILE, "a", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow(["시간", "도시", "PM10", "PM2.5", "기온", "강수량"])
        writer.writerow([weather["time"], city, dust["pm10"], dust["pm25"],
                         weather["temp"], weather["rain"]])


def show_history():
    if not os.path.exists(HISTORY_FILE):
        print("\n아직 저장된 기록이 없어요.")
        return
    with open(HISTORY_FILE, encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    print()
    for row in rows:
        print(" | ".join(row))


def check_city():
    print("\n도시 목록:", ", ".join(CITIES))
    city = input("도시 입력 > ").strip()

    if city not in CITIES:
        print("목록에 없는 도시예요. 다시 입력해 주세요.")
        return

    lat, lon = CITIES[city]
    try:
        weather = get_weather(lat, lon)
        dust = get_dust(lat, lon)
    except requests.exceptions.RequestException:
        print("데이터를 받아오지 못했어요. 인터넷 연결을 확인해 주세요.")
        return
    except KeyError:
        print("받아온 데이터 형식이 예상과 달라요.")
        return

    if dust["pm10"] is None or dust["pm25"] is None or weather["temp"] is None:
        print("지금은 측정값이 비어 있어요. 잠시 후 다시 시도해 주세요.")
        return

    advice = make_advice(weather, dust)
    show_result(city, weather, dust, advice)
    save_history(city, weather, dust)


def main():
    print("=== AirCheck 외출 알리미 ===")
    while True:
        print("\n1. 날씨·미세먼지 조회")
        print("2. 조회 기록 보기")
        print("0. 종료")
        menu = input("메뉴 선택 > ").strip()

        if menu == "1":
            check_city()
        elif menu == "2":
            show_history()
        elif menu == "0":
            print("프로그램을 종료합니다. 좋은 하루 보내세요!")
            break
        else:
            print("0, 1, 2 중에서 골라 주세요.")


if __name__ == "__main__":
    main()
