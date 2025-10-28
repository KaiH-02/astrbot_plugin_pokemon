import re
import os
import pandas

'''
#0003
├── 003Venusaur
│   ├── 003Venusaur.png
│   ├── shuxing.txt
├── 003Venusaur-Gigantamax
│   ├── 003Venusaur-Gigantamax.png
│   ├── shuxing.txt
├── 003Venusaur-Mega
│   ├── 003Venusaur-Mega.png
│   ├── shuxing.txt
├── miaoshu.txt (if not os.path.exists(this): 暂无描述)
├── name.txt
├── nengli.txt
'''
# csv: #0003 -> 003Venusaur -> 中文名 -> shuxing.txt -> nengli.txt -> miaoshu.txt -> png_path

def read_name(whoami):
    with open(whoami + 'name.txt') as file:
        names = file.readlines()
        allname = names[0].split()
        if len(names) > 1:
            for name in names[1:]:
                pattern = r'>(.*?)\n'
                allname += re.findall(pattern, name)
    return allname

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
            if len(content) != 0:
                content = list(filter(lambda x: x != '', content))
                miaoshuci.append({tag: content[0]})
            else:
                pattern = r'>(.*?)\n'
                content = re.findall(pattern, miaoshu)
                miaoshuci.append({tag: content[0]})
    return miaoshuci

def read_shuxing(whoami):
    with open(whoami + 'shuxing.txt') as file:
        shuxing = file.read()
        tag1 = shuxing.split(' ')[2].split('-')[1]
        tag2 = shuxing.split(' ')[3].split('-')[1]
    return tag1, tag2

def read_nengli(whoami):
    '''
    N * name -> HP -> 数值 -> 基础点数 —> Lv.50 -> Lv.100
                            -> GO力量 —> Lv.50 -> Lv.100
                            -> 奋斗等级 -> Lv.50 -> Lv.100
              -> 攻击 -> ...
              -> 防御 -> ...
              -> 特攻 -> ...
              -> 特防 -> ...
              -> 速度 -> ...
    '''
    vector_nengli = [] #[mingzi: {HP: {shishu, feilei1_50, fenlei1_100, fenlei2_50, fenlei2_100, fenlei3_50, fenlei3_100}, gongji: {...}, ...}]
    with open(whoami + 'nengli.txt') as file:
        nenglis = file.readlines()
        xueliang = '<td style="width:180px"><div class="bd-HP bw-1 bg-HP"'
        gongji = '<td style="width:180px"><div class="bd-攻击 bw-1 bg-攻击"'
        fangyu = '<td style="width:180px"><div class="bd-防御 bw-1 bg-防御"'
        tegong = '<td style="width:180px"><div class="bd-特攻 bw-1 bg-特攻"'
        tefang = '<td style="width:180px"><div class="bd-特防 bw-1 bg-特防"'
        sudu = '<td style="width:180px"><div class="bd-速度 bw-1 bg-速度"'
        BasePoint = '<th class="_toggle BasePoint">'
        GOPower = '<th class="_toggle GOPower" style="display:none">'
        EffortLevel = '<th class="_toggle EffortLevel" style="display:none">'
        fenlei = ['基础点数', 'GO力量', '奋斗等级']
        dengji = ['Lv.50', 'Lv.100']
        pattern_name = r'<b>(.*?)</b>'
        pattern_shishu = r'calc\(100%\s*\*\s*(\d+)/255\)'
        pattern_zhi = r'<small>(.*?)</small>'
        mingzi = re.findall(pattern_name, nenglis[0]) # 名字 取0 2 4 ...
        if len(mingzi) == 0:
            mingzi = read_name(whoami)
        matches = [] 
        for nengli in nenglis:
            if xueliang in nengli or gongji in nengli or fangyu in nengli or tegong in nengli or tefang in nengli or sudu in nengli:
                match = re.search(pattern_shishu, nengli)
                matches.append(match[1])
            elif BasePoint in nengli or GOPower in nengli or EffortLevel in nengli:
                match = re.search(pattern_zhi, nengli)
                matches.append(match[1])
        for i in range(len(matches) // 42):
            vector_nengli.append({mingzi[2*i]: [{"HP": [matches[i*42], {fenlei[0]: [{dengji[0]: matches[i*42+1]}, {dengji[1]: matches[i*42+2]}]}, {fenlei[1]: [{dengji[0]: matches[i*42+3]}, {dengji[1]: matches[i*42+4]}]}, {fenlei[2]: [{dengji[0]: matches[i*42+5]}, {dengji[1]: matches[i*42+6]}]}]}, {"攻击": [matches[i*42+7], {fenlei[0]: [{dengji[0]: matches[i*42+8]}, {dengji[1]: matches[i*42+9]}]}, {fenlei[1]: [{dengji[0]: matches[i*42+10]}, {dengji[1]: matches[i*42+11]}]}, {fenlei[2]: [{dengji[0]: matches[i*42+12]}, {dengji[1]: matches[i*42+13]}]}]}, {"防御": [matches[i*42+14], {fenlei[0]: [{dengji[0]: matches[i*42+15]}, {dengji[1]: matches[i*42+16]}]}, {fenlei[1]: [{dengji[0]: matches[i*42+17]}, {dengji[1]: matches[i*42+18]}]}, {fenlei[2]: [{dengji[0]: matches[i*42+19]}, {dengji[1]: matches[i*42+20]}]}]}, {"特攻": [matches[i*42+21], {fenlei[0]: [{dengji[0]: matches[i*42+22]}, {dengji[1]: matches[i*42+23]}]}, {fenlei[1]: [{dengji[0]: matches[i*42+24]}, {dengji[1]: matches[i*42+25]}]}, {fenlei[2]: [{dengji[0]: matches[i*42+26]}, {dengji[1]: matches[i*42+27]}]}]}, {"特防": [matches[i*42+28], {fenlei[0]: [{dengji[0]: matches[i*42+29]}, {dengji[1]: matches[i*42+30]}]}, {fenlei[1]: [{dengji[0]: matches[i*42+31]}, {dengji[1]: matches[i*42+32]}]}, {fenlei[2]: [{dengji[0]: matches[i*42+33]}, {dengji[1]: matches[i*42+34]}]}]}, {"速度": [matches[i*42+35], {fenlei[0]: [{dengji[0]: matches[i*42+36]}, {dengji[1]: matches[i*42+37]}]}, {fenlei[1]: [{dengji[0]: matches[i*42+38]}, {dengji[1]: matches[i*42+39]}]}, {fenlei[2]: [{dengji[0]: matches[i*42+40]}, {dengji[1]: matches[i*42+41]}]}]}]})
    return vector_nengli

if __name__ == "__main__":
    data = []
    tmp = 0
    file_path = '/home/hk/AstrBot/data/plugins/astrbot_plugin_pokemon/pokemon'
    for number in range(1025):
        id = "#%04d" %(number+1)
        if id == "#0025":
            continue
        with os.scandir(f'{file_path}/{id}/') as entries:
            whoamis = sorted([entry.name for entry in entries if entry.is_dir()])
        for i, whoami in enumerate(whoamis):
            png_path = f'{file_path}/{id}/{whoami}/{whoami}.png'
            name = read_name(f'{file_path}/{id}/') # list
            name_zhu = name[0]
            if len(name) > 1:
                name_fu = name[i+1]
            else:
                name_fu = ''
            miaoshu = read_miaoshu(f'{file_path}/{id}/') # list
            vector_nengli = read_nengli(f'{file_path}/{id}/')[0] # complex
            tag1, tag2 = read_shuxing(f'{file_path}/{id}/{whoami}/') # string
            if name_fu != '':
                new_name = name_zhu+'——'+name_fu
            else:
                new_name = name_zhu
            if tag1 != tag2:
                new_tag = tag1+','+tag2
            else:
                new_tag = tag1
            data.append({
                "id":id,
                "whoami":whoami,
                "name":new_name,
                "tag":new_tag,
                "power":str(vector_nengli),
                "content":str(miaoshu),
                "png_path":png_path
            })
    df = pandas.DataFrame(data)
    # df.to_excel(f"{file_path}/output.xlsx", index=False)
