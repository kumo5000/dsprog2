import requests
import flet as ft
from pathlib import Path

AREA_URL = "https://www.jma.go.jp/bosai/common/const/area.json"
FORECAST_URL = "https://www.jma.go.jp/bosai/forecast/data/forecast/{}.json"

# 天気コード: (アイコンのファイル名, 天気の名前)
WEATHER_CODES = {
    "100": ("100.svg", "晴"),
    "101": ("101.svg", "晴時々曇"),
    "102": ("102.svg", "晴一時雨"),
    "103": ("102.svg", "晴時々雨"),
    "104": ("104.svg", "晴一時雪"),
    "105": ("104.svg", "晴時々雪"),
    "106": ("102.svg", "晴一時雨か雪"),
    "107": ("102.svg", "晴時々雨か雪"),
    "108": ("102.svg", "晴一時雨か雷雨"),
    "110": ("110.svg", "晴後時々曇"),
    "111": ("110.svg", "晴後曇"),
    "112": ("112.svg", "晴後一時雨"),
    "113": ("112.svg", "晴後時々雨"),
    "114": ("112.svg", "晴後雨"),
    "115": ("115.svg", "晴後一時雪"),
    "116": ("115.svg", "晴後時々雪"),
    "117": ("115.svg", "晴後雪"),
    "118": ("112.svg", "晴後雨か雪"),
    "119": ("112.svg", "晴後雨か雷雨"),
    "120": ("102.svg", "晴朝夕一時雨"),
    "121": ("102.svg", "晴朝の内一時雨"),
    "122": ("112.svg", "晴夕方一時雨"),
    "123": ("100.svg", "晴山沿い雷雨"),
    "124": ("100.svg", "晴山沿い雪"),
    "125": ("112.svg", "晴午後は雷雨"),
    "126": ("112.svg", "晴昼頃から雨"),
    "127": ("112.svg", "晴夕方から雨"),
    "128": ("112.svg", "晴夜は雨"),
    "130": ("100.svg", "朝の内霧後晴"),
    "131": ("100.svg", "晴明け方霧"),
    "132": ("101.svg", "晴朝夕曇"),
    "140": ("102.svg", "晴時々雨で雷を伴う"),
    "160": ("104.svg", "晴一時雪か雨"),
    "170": ("104.svg", "晴時々雪か雨"),
    "181": ("115.svg", "晴後雪か雨"),
    "200": ("200.svg", "曇"),
    "201": ("201.svg", "曇時々晴"),
    "202": ("202.svg", "曇一時雨"),
    "203": ("202.svg", "曇時々雨"),
    "204": ("204.svg", "曇一時雪"),
    "205": ("204.svg", "曇時々雪"),
    "206": ("202.svg", "曇一時雨か雪"),
    "207": ("202.svg", "曇時々雨か雪"),
    "208": ("202.svg", "曇一時雨か雷雨"),
    "209": ("200.svg", "霧"),
    "210": ("210.svg", "曇後時々晴"),
    "211": ("210.svg", "曇後晴"),
    "212": ("212.svg", "曇後一時雨"),
    "213": ("212.svg", "曇後時々雨"),
    "214": ("212.svg", "曇後雨"),
    "215": ("215.svg", "曇後一時雪"),
    "216": ("215.svg", "曇後時々雪"),
    "217": ("215.svg", "曇後雪"),
    "218": ("212.svg", "曇後雨か雪"),
    "219": ("212.svg", "曇後雨か雷雨"),
    "220": ("202.svg", "曇朝夕一時雨"),
    "221": ("202.svg", "曇朝の内一時雨"),
    "222": ("212.svg", "曇夕方一時雨"),
    "223": ("201.svg", "曇日中時々晴"),
    "224": ("212.svg", "曇昼頃から雨"),
    "225": ("212.svg", "曇夕方から雨"),
    "226": ("212.svg", "曇夜は雨"),
    "228": ("215.svg", "曇昼頃から雪"),
    "229": ("215.svg", "曇夕方から雪"),
    "230": ("215.svg", "曇夜は雪"),
    "231": ("200.svg", "曇海上海岸は霧か霧雨"),
    "240": ("202.svg", "曇時々雨で雷を伴う"),
    "250": ("204.svg", "曇時々雪で雷を伴う"),
    "260": ("204.svg", "曇一時雪か雨"),
    "270": ("204.svg", "曇時々雪か雨"),
    "281": ("215.svg", "曇後雪か雨"),
    "300": ("300.svg", "雨"),
    "301": ("301.svg", "雨時々晴"),
    "302": ("302.svg", "雨時々止む"),
    "303": ("303.svg", "雨時々雪"),
    "304": ("300.svg", "雨か雪"),
    "306": ("300.svg", "大雨"),
    "308": ("308.svg", "雨で暴風を伴う"),
    "309": ("303.svg", "雨一時雪"),
    "311": ("311.svg", "雨後晴"),
    "313": ("313.svg", "雨後曇"),
    "314": ("314.svg", "雨後時々雪"),
    "315": ("314.svg", "雨後雪"),
    "316": ("311.svg", "雨か雪後晴"),
    "317": ("313.svg", "雨か雪後曇"),
    "320": ("311.svg", "朝の内雨後晴"),
    "321": ("313.svg", "朝の内雨後曇"),
    "322": ("303.svg", "雨朝晩一時雪"),
    "323": ("311.svg", "雨昼頃から晴"),
    "324": ("311.svg", "雨夕方から晴"),
    "325": ("311.svg", "雨夜は晴"),
    "326": ("314.svg", "雨夕方から雪"),
    "327": ("314.svg", "雨夜は雪"),
    "328": ("300.svg", "雨一時強く降る"),
    "329": ("300.svg", "雨一時みぞれ"),
    "340": ("400.svg", "雪か雨"),
    "350": ("300.svg", "雨で雷を伴う"),
    "361": ("411.svg", "雪か雨後晴"),
    "371": ("413.svg", "雪か雨後曇"),
    "400": ("400.svg", "雪"),
    "401": ("401.svg", "雪時々晴"),
    "402": ("402.svg", "雪時々止む"),
    "403": ("403.svg", "雪時々雨"),
    "405": ("400.svg", "大雪"),
    "406": ("406.svg", "風雪強い"),
    "407": ("406.svg", "暴風雪"),
    "409": ("403.svg", "雪一時雨"),
    "411": ("411.svg", "雪後晴"),
    "413": ("413.svg", "雪後曇"),
    "414": ("414.svg", "雪後雨"),
    "420": ("411.svg", "朝の内雪後晴"),
    "421": ("413.svg", "朝の内雪後曇"),
    "422": ("414.svg", "雪昼頃から雨"),
    "423": ("414.svg", "雪夕方から雨"),
    "425": ("400.svg", "雪一時強く降る"),
    "426": ("400.svg", "雪後みぞれ"),
    "427": ("400.svg", "雪一時みぞれ"),
    "450": ("400.svg", "雪で雷を伴う"),
}


def get_json(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


def main(page: ft.Page):
    page.title = "天気予報アプリ"
    page.padding = 0
    page.appbar = ft.AppBar(
        leading=ft.Icon(ft.Icons.WB_SUNNY),
        title=ft.Text("天気予報"),
        bgcolor=ft.Colors.INDIGO_900,
        color=ft.Colors.WHITE,
    )

    area_title = ft.Text("東京都", size=24, weight=ft.FontWeight.BOLD)
    cards = ft.ResponsiveRow(spacing=16, run_spacing=16)
    message = ft.Text("")

    def show_forecast(code, name):
        area_title.value = name
        message.value = "読み込み中..."
        cards.controls.clear()
        page.update()

        try:
            data = get_json(FORECAST_URL.format(code))
            weekly = data[1]["timeSeries"]
            dates = weekly[0]["timeDefines"]
            weather_codes = weekly[0]["areas"][0]["weatherCodes"]
            pops = weekly[0]["areas"][0]["pops"]
            temps_min = weekly[1]["areas"][0]["tempsMin"]
            temps_max = weekly[1]["areas"][0]["tempsMax"]

            for date, weather_code, pop, temp_min, temp_max in zip(
                dates, weather_codes, pops, temps_min, temps_max
            ):
                icon, weather_name = WEATHER_CODES.get(
                    weather_code, ("200.svg", weather_code)
                )
                card = ft.Card(
                    col={"xs": 12, "sm": 6, "md": 4, "lg": 3},
                    content=ft.Container(
                        padding=20,
                        content=ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Text(date[:10], size=16),
                                ft.Image(
                                    src=f"weather/{icon}",
                                    width=80,
                                    height=80,
                                ),
                                ft.Text(weather_name, size=16),
                                ft.Text(
                                    f"降水確率 {pop}%" if pop else "降水確率 --%",
                                    color=ft.Colors.BLUE_GREY_700,
                                ),
                                ft.Row(
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    controls=[
                                        ft.Text(
                                            f"{temp_min}℃",
                                            color=ft.Colors.BLUE,
                                        ),
                                        ft.Text("/"),
                                        ft.Text(
                                            f"{temp_max}℃",
                                            color=ft.Colors.RED,
                                        ),
                                    ],
                                ),
                            ],
                        ),
                    ),
                )
                cards.controls.append(card)
            message.value = ""
        except Exception as error:
            message.value = f"天気を取得できませんでした: {error}"

        page.update()

    # (左側の地域一覧を作る)
    area_data = get_json(AREA_URL)
    offices = area_data["offices"]
    area_tiles = [ft.Text("地域を選択", size=18, color=ft.Colors.WHITE)]

    for center_code, center in area_data["centers"].items():
        office_tiles = []
        for office_code in center["children"]:
            office_name = offices[office_code]["name"]
            office_tiles.append(
                ft.ListTile(
                    title=ft.Text(office_name, color=ft.Colors.WHITE),
                    subtitle=ft.Text(office_code, color=ft.Colors.WHITE_70),
                    on_click=lambda e, code=office_code, name=office_name: show_forecast(
                        code, name
                    ),
                )
            )

        area_tiles.append(
            ft.ExpansionTile(
                title=ft.Text(center["name"], color=ft.Colors.WHITE),
                subtitle=ft.Text(center_code, color=ft.Colors.WHITE_70),
                icon_color=ft.Colors.WHITE,
                controls=office_tiles,
                expanded=center_code == "010300",
            )
        )

    left_menu = ft.Container(
        width=280,
        padding=16,
        bgcolor=ft.Colors.BLUE_GREY_600,
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            controls=area_tiles,
        ),
    )

    right_area = ft.Container(
        expand=True,
        padding=24,
        bgcolor=ft.Colors.BLUE_GREY_100,
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            controls=[area_title, message, cards],
        ),
    )

    page.add(
        ft.Row(
            expand=True,
            spacing=0,
            vertical_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[left_menu, right_area],
        )
    )

    # 最初は東京都を表示する
    show_forecast("130000", "東京都")


if __name__ == "__main__":
    assets_dir = Path(__file__).parent / "assets"
    ft.run(main, assets_dir=str(assets_dir))
