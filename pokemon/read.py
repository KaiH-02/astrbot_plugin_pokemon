import os
import re

def read_miaoshu(whoami):
    # 先只用第一个描述，后续做增加 若不存在朱、紫、剑、盾的描述，则返回空
    if not os.path.exists(whoami + 'miaoshu.txt'):
        return ''
    with open(whoami + 'miaoshu.txt') as file:
        miaoshus = file.readlines()
        miaoshuci = []
        for miaoshu in miaoshus:
            tag = miaoshu[0]
            pattern = r'>(.*?)<'
            content = re.findall(pattern, miaoshu)
            if len(content) == 1:
                content = list(filter(lambda x: x != '', content))
                miaoshuci.append({tag: content})
            elif len(content) == 0:
                pattern = r'>(.*?)\n'
                content = re.findall(pattern, miaoshu)
                miaoshuci.append({tag: content})
            else:
                content = list(filter(lambda x: x != '', content))
                for con in content:
                    miaoshuci.append({tag: con})
    return miaoshuci

if __name__ == "__main__":
    tmp = 0
    file_path = '/home/hk/AstrBot/data/plugins/astrbot_plugin_pokemon/pokemon'
    for index in range(1025):
        id = "#%04d" %(index+1)
        with os.scandir(f'{file_path}/{id}/') as entries:
            whoamis = sorted([entry.name for entry in entries if entry.is_dir()])
        for i, whoami in enumerate(whoamis):
            miaoshu = read_miaoshu(f'{file_path}/{id}/') # list
        if len(miaoshu) > 2:
            print(index+1, len(miaoshu))
            print(miaoshu)
            tmp += 1
    print(tmp)
