import pandas as pd

# 1. Extração
data = {'UserID': [1, 2], 'Name': ['Naruto', 'Hinata'], 'Limit': [500, 800]}
df = pd.DataFrame(data)

# 2. Transformação
users = df.to_dict(orient='records')
for user in users:
    user['news'] = f"Ola {user['Name']}, invista seu limite de R${user['Limit']}!"

# 3. Carregamento
print(users)
