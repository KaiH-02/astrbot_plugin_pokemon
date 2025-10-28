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
                # if number < 521:
                #     index += 1
                #     continue
                pokemon_name = line.split('"')[3]
                print("#%04d: %s" %(number, pokemon_name))
                if not os.path.exists(file_path + "#%04d" %number):
                    os.mkdir(file_path + "#%04d" %number)
                new_url = base_url + pokemon_name
                print("connect: " + new_url)
                new_response = fetch_with_retry(new_url, timeout, retry_limit)
                if new_response:
                    # 创建文件，文件里是图片和属性分类能力文本
                    new_content = new_response.text
                    new_lines = new_content.split('\n')
                    new_string1 = '<span typeof="mw:File"><a href="/wiki/File:'
                    new_string2 = 'class="mw-file-description"><img src="//s1.52poke.com/wiki/thumb/'
                    new_string3 = 'decoding="async" loading="lazy" width='
                    new_string4 = 'class="mw-file-element" data-loginonly-srcset="//media.52poke.com/wiki/thumb/'
                    pic_url = "https://media.52poke.com/wiki/"
                    
                    # 图片
                    # https://media.52poke.com/wiki/B.png
                    # <span typeof="mw:File"><a href="/wiki/File:019Rattata-Alola.png" class="mw-file-description"><img src="//s1.52poke.com/wiki/thumb/9/91/019Rattata-Alola.png/300px-019Rattata-Alola.png" decoding="async" loading="lazy" width="300" height="300" class="mw-file-element" data-loginonly-srcset="//media.52poke.com/wiki/thumb/9/91/019Rattata-Alola.png/450px-019Rattata-Alola.png 1.5x, //media.52poke.com/wiki/thumb/9/91/019Rattata-Alola.png/600px-019Rattata-Alola.png 2x" />
                    for i, new_line in enumerate(new_lines):
                        if new_string1 in new_line and new_string2 in new_line and new_string3 in new_line and new_string4 in new_line:
                            tmp_name = new_line.split('"')[7].split('/')
                            if len(tmp_name) < 6:
                                continue
                            png_name = tmp_name[5] + '/' + tmp_name[6] + '/' + tmp_name[7]
                            file_name = tmp_name[7].split('.')[0]
                            if not f"{number}" in file_name:
                                continue
                            if not os.path.exists(file_path + "#%04d" %number + f"/{file_name}"):
                                os.mkdir(file_path + "#%04d" %number + f"/{file_name}")
                            print("download: " + pic_url + png_name)
                            pic_response = fetch_with_retry(pic_url + png_name, timeout, retry_limit)
                            if pic_response:
                                with open(file_path + "#%04d" %number + f"/{file_name}/{file_name}.png", 'wb') as file:
                                    file.write(pic_response.content)
                            # 属性 
                            # +5 or +6
                            output_path = file_path + "#%04d" %number + f"/{file_name}/shuxing.txt"
                            with open(output_path, 'w', encoding='utf-8') as file:
                                if new_lines[i + 6] == '':
                                    file.write(new_lines[i + 5]) 
                                    print(f"{new_lines[i + 5]} 已保存到 {output_path}")
                                else:
                                    file.write(new_lines[i + 6]) 
                                    print(f"{new_lines[i + 6]} 已保存到 {output_path}")
                    
                    
                    # 分类
                    # 去分类表里pull id -> 分类

                    # 能力
                    # 1. <td><span class="toggle-pbase toggle-p-1base"><b>一般的样子</b></span><span class="toggle-lbase toggle-l-1base _toggle _toggler_hide-toggle-pbase _toggler_show-toggle-lbase _toggler_show-toggle-p-1base _toggler_hide-toggle-l-1base _toggler_hide-toggle-cbase _toggler_show-toggle-1base" style="display: none;"><b>一般的样子</b></span>｜
                    #        <span class="toggle-pbase toggle-p-2base" style="display: none;"><b>阿罗拉的样子</b></span><span class="toggle-lbase toggle-l-2base _toggle _toggler_hide-toggle-pbase _toggler_show-toggle-lbase _toggler_show-toggle-p-2base _toggler_hide-toggle-l-2base _toggler_hide-toggle-cbase _toggler_show-toggle-2base"><b>阿罗拉的样子</b></span>
                    # 2. <tr class="bgl-HP"> +16
                    # 3. <tr class="bgl-攻击"> +16
                    # 4. <tr class="bgl-防御"> +16
                    # 5. <tr class="bgl-特攻"> +16
                    # 6. <tr class="bgl-特防"> +16
                    # 7. <tr class="bgl-速度"> +16

                    # 描述
                    # roundy bg-朱 textwhite
                    # roundy bg-紫 textwhite
                    # without:
                    # roundy bg-劍 textwhite
                    # roundy bg-盾 textwhite
                    
                    # 给每个文件夹加个中文名
            index += 1

