data = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths

def display_kda_ranking(player_stats):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player in player_stats:
        name, kills, deaths, assists = player
        try:
            kda = calculate_kda(int(kills), int(deaths), int(assists))
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda}")
        except ZeroDivisionError:
            print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!")
            continue
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
            continue
    print("--- HOÀN TẤT ---")

display_kda_ranking(data)