import requests
import pandas as pd

# 日本語の列を綺麗に整列させるための設定
pd.set_option('display.unicode.east_asian_width', True)

# 1. 設定（API接続情報）
url = 'https://webservice.recruit.co.jp/hotpepper/gourmet/v1/'
api_key = 'a5cb99a6a43fa8d5' 

params = {
    'key': api_key,
    'keyword': '五反田駅',
    'format': 'json',
    'start': 1,
    'count': 100
}

# 2. データ取得
res = requests.get(url, params)
shops = res.json()['results']['shop']

# 3. データの整形
data = []
for shop in shops:
    datum = {
        'name': shop['name'],
        'budget': shop['budget']['name'],
    }
    data.append(datum)

df = pd.DataFrame(data)

# 4. 予算数値の抽出
lower_budgets = []
upper_budgets = []

for budget_str in df['budget']:
    # 全角「～」と半角「~」の両方に対応
    target_sep = None
    if '～' in budget_str:
        target_sep = '～'
    elif '~' in budget_str:
        target_sep = '~'
    
    if target_sep:
        parts = budget_str.split(target_sep)
        # 数字だけを抜き出す処理
        lower = int(''.join(filter(str.isdigit, parts[0])))
        upper = int(''.join(filter(str.isdigit, parts[1])))
    else:
        lower, upper = 0, 0
    
    lower_budgets.append(lower)
    upper_budgets.append(upper)

df['lower_budget'] = lower_budgets
df['upper_budget'] = upper_budgets

# 5. 条件に合う店舗を抽出（4000円以下）
df_filtered = df[df['upper_budget'] <= 4000]

# 結果の表示
print(f"全取得件数: {len(df)} 件")
print(f"予算4,000円以下の件数: {len(df_filtered)} 件\n")

# 見やすく整列して表示（インデックス番号を非表示に）
print(df_filtered[['name', 'budget', 'upper_budget']].to_string(index=False))