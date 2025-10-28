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
                    new_string1 = 'roundy bg-朱 textwhite'
                    new_string2 = 'roundy bg-紫 textwhite'
                    new_string3 = 'roundy bg-劍 textwhite'
                    new_string4 = 'roundy bg-盾 textwhite'
                    new_string5 = 'roundy bg-BD textwhite'
                    new_string6 = 'roundy bg-SP textwhite'
                    tmp = 'dex'
                    tmp2 = 'href='
                    if os.path.exists(file_path + "#%04d" %number + '/miaoshu.txt'):
                        os.remove(file_path + "#%04d" %number + '/miaoshu.txt')
                    for i, new_line in enumerate(new_lines):
                        if new_string1 in new_line:
                            if tmp not in new_lines[i + 3] and tmp2 not in new_lines[i + 3]:
                                with open(file_path + "#%04d" %number + '/miaoshu.txt', 'a') as file:
                                    file.write("朱: " + new_lines[i + 3] + '\n')
                                    print("朱: " + new_lines[i + 3] + " 已保存到 " + file_path + "#%04d" %number + '/miaoshu.txt')
                        if new_string2 in new_line:
                            if tmp not in new_lines[i + 3] and tmp2 not in new_lines[i + 3]:
                                with open(file_path + "#%04d" %number + '/miaoshu.txt', 'a') as file:
                                    file.write("紫: " + new_lines[i + 3] + '\n')
                                    print("紫: " + new_lines[i + 3] + " 已保存到 " + file_path + "#%04d" %number + '/miaoshu.txt')
                    if not os.path.exists(file_path + "#%04d" %number + '/miaoshu.txt'):
                        for i, new_line in enumerate(new_lines):
                            if new_string3 in new_line:
                                if tmp not in new_lines[i + 3] and tmp2 not in new_lines[i + 3]:
                                    with open(file_path + "#%04d" %number + '/miaoshu.txt', 'a') as file:
                                        file.write("劍: " + new_lines[i + 3] + '\n')
                                        print("劍: " + new_lines[i + 3] + " 已保存到 " + file_path + "#%04d" %number + '/miaoshu.txt')
                            if new_string4 in new_line:
                                if tmp not in new_lines[i + 3] and tmp2 not in new_lines[i + 3]:
                                    with open(file_path + "#%04d" %number + '/miaoshu.txt', 'a') as file:
                                        file.write("盾: " + new_lines[i + 3] + '\n')
                                        print("盾: " + new_lines[i + 3] + " 已保存到 " + file_path + "#%04d" %number + '/miaoshu.txt')
                    if not os.path.exists(file_path + "#%04d" %number + '/miaoshu.txt'):
                        for i, new_line in enumerate(new_lines):
                            if new_string5 in new_line:
                                if tmp not in new_lines[i + 3] and tmp2 not in new_lines[i + 3]:
                                    with open(file_path + "#%04d" %number + '/miaoshu.txt', 'a') as file:
                                        file.write("晶灿钻石: " + new_lines[i + 3] + '\n')
                                        print("晶灿钻石: " + new_lines[i + 3] + " 已保存到 " + file_path + "#%04d" %number + '/miaoshu.txt')
                            if new_string6 in new_line:
                                if tmp not in new_lines[i + 3] and tmp2 not in new_lines[i + 3]:
                                    with open(file_path + "#%04d" %number + '/miaoshu.txt', 'a') as file:
                                        file.write("明亮珍珠: " + new_lines[i + 3] + '\n')
                                        print("明亮珍珠: " + new_lines[i + 3] + " 已保存到 " + file_path + "#%04d" %number + '/miaoshu.txt')
            index += 1
