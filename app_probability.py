import random

# おみくじの種類とそれぞれの出る確率（%）
omikuji = {
    "大吉": 5,   # 5%
    "中吉": 10,  # 10%
    "吉": 35,    # 35%
    "凶": 30,    # 30%
    "大凶": 20,  # 20%
}

# 1~100の数をランダムで設定
rand = random.randint(1, 100)

# 変数を初期化
# 確率の合計を保持し、どのおみくじかを判定する
total_rate = 0
omikuji_result = ""

# 確率の合計を保持し、どのおみくじかを判定する
for fortune, prob in omikuji.items():
    total_rate += prob
    if rand <= total_rate:
        omikuji_result = fortune
        break

print(f"あなたの運勢は{omikuji_result}です")
