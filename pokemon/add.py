import requests
import os
import time

base_url = "https://wiki.52poke.com/wiki/"
tag = "宝可梦列表（按全国图鉴编号）/简单版"
file_path = "/home/hk/AstrBot/data/plugins/astrbot_plugin_pokemon/pokemon/"
index = 2 # 去掉title
timeout = 5
retry_limit = 3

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
                pokemon_name = line.split('"')[3]
                print("#%04d: %s" %(number, pokemon_name))
                path = file_path + "#%04d" %number + '/name.txt'
                with open(path, 'r') as filer:
                    tmp = filer.readlines()
                # if tmp[0] != pokemon_name+'\n':
                #     tmp.insert(0, pokemon_name+'\n')
                #     with open(path, 'w') as filew:
                #         filew.writelines(tmp)
                #     print("插入: " + pokemon_name)
                if tmp[1] == tmp[0]:
                    with open(path, 'w') as filew:
                        filew.writelines(tmp[1:])
                    print("删除: " + pokemon_name)
            index += 1