def pm10_grade(value):
    if value <= 30:
        return "좋음"
    elif value <= 80:
        return "보통"
    elif value <= 150:
        return "나쁨"
    else:
        return "매우나쁨"


def pm25_grade(value):
    if value <= 15:
        return "좋음"
    elif value <= 35:
        return "보통"
    elif value <= 75:
        return "나쁨"
    else:
        return "매우나쁨"


def make_advice(weather, dust):
    advice = []

    bad = ["나쁨", "매우나쁨"]
    if pm10_grade(dust["pm10"]) in bad or pm25_grade(dust["pm25"]) in bad:
        advice.append("마스크를 챙기세요!")

    rain_prob = weather["rain_prob"] or 0
    if weather["rain"] > 0 or rain_prob >= 50:
        advice.append("우산을 챙기세요!")

    if weather["temp"] < 5:
        advice.append("두꺼운 외투를 입으세요!")
    elif weather["temp"] < 12:
        advice.append("겉옷을 챙기세요!")
    elif weather["temp"] >= 28:
        advice.append("더워요. 물을 챙기세요!")

    if not advice:
        advice.append("특별히 챙길 것 없어요. 좋은 하루 보내세요!")
    return advice
