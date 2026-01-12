# custom_nodes/chinese_keyword_mapper.py
import comfy

# 核心映射字典 (你的词汇表)
KEYWORD_MAPPING = {
    "阿格里巴": "Agrippa",
    "伏尔泰": "Voltaire",
    "巴特农": "Parthenon",
    "布鲁特斯": "Brutus",
    "带帽老人": "Old Man with Hat",
    "柏拉图": "Plato",
    "广东青年": "Guangdong Youth",
    "荷马": "Homer",
    "海盗": "Pseudo-Seneca",
    "伪塞内卡": "Pseudo-Seneca",  # 同一个输出，不同输入
    "赫拉克勒斯": "Hercules",
    "罗马青年": "Roman Youth",
    "雷锋": "Lei Feng",
    "罗马王": "Roman King",
    "马赛曲": "La Marseillaise",
    "刘胡兰": "Martyr Liu Hulan",
    "塔头": "Gattamelata",
    "加塔梅拉塔": "Gattamelata",
    "摩西": "Moses Mask",
    "塔吉克新娘": "Tajik Bride",
    "牛顿": "Newton",
    "陕北青年": "Northern Shaanxi Youth",
    "维纳斯": "Venus",
    "少数民族女青年": "Young Woman of Ethnic Minority",
    "雅典娜": "Athena",
    "小卫": "Giuliano de' Medici",
    "美第奇": "Giuliano de' Medici",  # 别名
    "战神": "Mars",
    "马尔斯": "Mars",  # 别名
    "中国工人": "Chinese Worker",
    "中国青年": "Chinese Youth",
    "中国老农": "Old Chinese Farmer"
}

class ChineseKeywordMapper:
    """
    将输入的中文关键词（如“小卫”）转换为预定义的英文选项（如“Giuliano de' Medici”）。
    只要输入文本中包含关键词即可触发匹配（例如：“画一个小卫的头像”也能匹配到“小卫”）。
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "chinese_input": ("STRING", {
                    "multiline": True,  # 允许多行，方便输入长句子
                    "default": "请输入中文关键词，例如：小卫",
                    "dynamicPrompts": False
                }),
            }
        }

    RETURN_TYPES = ("STRING",)  # 输出一个字符串
    RETURN_NAMES = ("mapped_output",)  # 输出端口的显示名称
    FUNCTION = "do_map"  # 核心处理函数
    CATEGORY = "utils"  # 节点在菜单中的分类

    def do_map(self, chinese_input):
        """
        核心映射逻辑：遍历字典，检查输入文本是否包含任何关键词。
        """
        # 去除首尾空格，提高容错性
        input_text = chinese_input.strip()
        
        # 遍历映射字典
        for keyword, mapped_value in KEYWORD_MAPPING.items():
            if keyword in input_text:
                # 匹配到第一个关键词后，立即返回对应的映射值
                return (mapped_value,)
        
        # 如果遍历完都没有匹配到，则返回原输入文本（或你希望的默认值）
        # 这里返回原文本，方便调试；你也可以改为返回一个空字符串或提示。
        return (input_text,)

# 以下是ComfyUI识别节点所必需的注册代码，请勿更改格式
NODE_CLASS_MAPPINGS = {
    "ChineseKeywordMapper": ChineseKeywordMapper
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "ChineseKeywordMapper": "中文关键词映射器 (Chinese Keyword Mapper)"
}