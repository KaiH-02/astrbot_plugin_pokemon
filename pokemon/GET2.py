import requests
import os
import time

base_url = "https://wiki.52poke.com/wiki/"
tag = "宝可梦列表（按全国图鉴编号）/简单版"
file_path = "/home/hk/AstrBot/data/plugins/astrbot_plugin_pokemon/pokemon/"
index = 2 # 去掉title
timeout = 5
retry_limit = 3
pokemon_name = []

def fetch_with_retry(url, timeout, retry_limit):
    for attempt in range(retry_limit):
        try:
            response = requests.get(url, timeout=timeout)
            if response.status_code == 200:
                print(f"Success: {url}")
                return response
        except requests.exceptions.RequestException as e:
            print(f"Error occurred for {url}: {e}. Retrying ({attempt + 1}/{retry_limit})...")
            time.sleep(timeout)
    print(f"Failed after {retry_limit} attempts for {url}")
    return None

print("connect: " + base_url+tag)
main_response = fetch_with_retry(base_url+tag, timeout, retry_limit)
if main_response:
    webpage_content = main_response.text
    lines = webpage_content.split('\n')
    search_string = '<td><a href="/wiki'
    for line in lines:
        if search_string in line:
            if index % 3 == 0:
                number = index // 3
                # if number < 521:
                #     index += 1
                #     continue
                pokemon_name.append(line.split('"')[3])
            index += 1

for i, name in enumerate(pokemon_name):
    print("#%04d: " %(i+1), name)
exit()

tag = "分类"
if os.path.exists(file_path + 'fenlei.txt'):
    os.remove(file_path + 'fenlei.txt')
print("connect: " + base_url+tag)
main_response = fetch_with_retry(base_url+tag, timeout, retry_limit)
if main_response:
    webpage_content = main_response.text
    lines = webpage_content.split('\n')
    for idx, name in enumerate(pokemon_name):
        for i, line in enumerate(lines):
            if name in line and "class" not in line:
                with open(file_path + 'fenlei.txt', 'a') as file:
                    file.write("#%04d" %(idx+1) + ': ' + lines[i + 2] + '\n')
                    print("#%04d" %(idx+1) + ': ' + lines[i + 2] + " 已保存到 " + file_path + 'fenlei.txt')
                    break