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
                new_url = base_url + pokemon_name
                print("connect: " + new_url)
                new_response = fetch_with_retry(new_url, timeout, retry_limit)
                if new_response:
                    new_content = new_response.text
                    new_lines = new_content.split('\n')
                    new_string1 = '<td><span class="toggle-pbase toggle-p-'
                    new_string2 = '<tr class="bgl-HP">'
                    new_string3 = '<tr class="bgl-攻击">'
                    new_string4 = '<tr class="bgl-防御">'
                    new_string5 = '<tr class="bgl-特攻">'
                    new_string6 = '<tr class="bgl-特防">'
                    new_string7 = '<tr class="bgl-速度">'
                    if os.path.exists(file_path + "#%04d" %number + '/nengli.txt'):
                        os.remove(file_path + "#%04d" %number + '/nengli.txt')
                    for i, new_line in enumerate(new_lines):
                        if new_string1 in new_line:
                            with open(file_path + "#%04d" %number + '/nengli.txt', 'a') as file:
                                file.write(new_line + '\n')
                                print(new_line + " 已保存到 " + file_path + "#%04d" %number + '/nengli.txt')
                        if new_string2 in new_line or new_string3 in new_line or new_string4 in new_line \
                        or new_string5 in new_line or new_string6 in new_line or new_string7 in new_line:
                            for j in range(15):
                                with open(file_path + "#%04d" %number + '/nengli.txt', 'a') as file:
                                    file.write(new_lines[i + 1+j] + '\n')
                            print(new_line + " 已保存到 " + file_path + "#%04d" %number + '/nengli.txt')
            index += 1