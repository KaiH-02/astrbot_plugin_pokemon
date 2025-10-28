import random
import pandas as pd
import ast

root_path = "/home/hk/AstrBot/data/plugins/astrbot_plugin_pokemon"
idx = random.randint(1, 1261)
df = pd.read_excel(f'{root_path}/pokemon.xlsx')
for idx in range(1261):
    choice = df.iloc[idx]
    id = choice['id']
    whoami = choice['whoami']
    name = choice['name']
    tag = choice['tag']
    power = choice['power']
    content = choice['content']
    png_path = choice['png_path']
    power_value = next(iter(ast.literal_eval(power).values()))
    xueliang = next(iter(power_value[0].values()))[0]
    gongji = next(iter(power_value[1].values()))[0]
    fangyu = next(iter(power_value[2].values()))[0]
    tegong = next(iter(power_value[3].values()))[0]
    tefang = next(iter(power_value[4].values()))[0]
    sudu = next(iter(power_value[5].values()))[0]
    new_content = ''
    if not pd.isna(content):
        content = ast.literal_eval(content)
        for tmp in content:
            content_key = next(iter(tmp.keys()))
            content_value = next(iter(tmp.values()))
            new_content += f'{content_key}: {content_value}\n'

    print(new_content)