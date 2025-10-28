from astrbot.api.event import filter, AstrMessageEvent, MessageEventResult
from astrbot.api.message_components import *
from astrbot.api.star import Context, Star, register
from astrbot.api import logger
from astrbot.api.provider import Personality
from astrbot.core.conversation_mgr import Conversation
import random
import pandas as pd
import ast

@register("pokemon", "kruff", "pokemonGO", "1.0.0")
class MyPlugin(Star):
    def __init__(self, context: Context):
        super().__init__(context)
    
    @filter.command_group("pokemon")
    def pokemon():
        pass

    @pokemon.command("card")
    async def card(self, event: AstrMessageEvent):
        root_path = "data/plugins/astrbot_plugin_pokemon"
        idx = random.randint(1, 1261)
        df = pd.read_excel(f'{root_path}/pokemon.xlsx')
        choice = df.iloc[idx]
        id = choice['id']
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
        chain = [
            Plain(f'{id} {name}\n属性: {tag}\nHP: {xueliang}\n攻击: {gongji}\n防御: {fangyu}\n特攻: {tegong}\n特防: {tefang}\n速度: {sudu}\n{new_content}'),
            Image.fromFileSystem(png_path[17:])                
        ]
        yield event.chain_result(chain)

    @pokemon.command("search")
    async def search(self, event: AstrMessageEvent, tag: int):
        if tag < 1 or tag > 1025:
            yield event.plain_result("查询失败！编号应为 1 ~ 1025")
            return
        root_path = "data/plugins/astrbot_plugin_pokemon"
        df = pd.read_excel(f'{root_path}/pokemon.xlsx')
        search_id = "#%04d" %(tag)
        filter_df = df[df['id'] == search_id]
        for _, choice in filter_df.iterrows():
            id = choice['id']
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
            chain = [
                Plain(f'{id} {name}\n属性: {tag}\nHP: {xueliang}\n攻击: {gongji}\n防御: {fangyu}\n特攻: {tegong}\n特防: {tefang}\n速度: {sudu}\n{new_content}'),
                Image.fromFileSystem(png_path[17:])                
            ]
            yield event.chain_result(chain)

    async def terminate(self):
        '''可选择实现 terminate 函数，当插件被卸载/停用时会调用。'''
