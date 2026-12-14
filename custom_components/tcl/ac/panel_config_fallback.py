"""
TCL 空调面板物模型 fallback 数据。

当 API (rn-panel-config) 返回的属性列表不完整时，
使用此本地数据补充缺失的属性定义。

数据来源: TCL Plus App RN 插件包 2ed0bf34 (productKey: 1112017519N) 的 config.json
"""

PANEL_CONFIG_FALLBACK = {
    "1112017519N": [
        {"function": "powerSwitch", "identifier": "powerSwitch", "title": "电源开关", "description": "", "type": "bool", "specs": {"0": "开机", "1": "关机"}, "uiComponent": "UISwitch"},
        {"function": "targetTemperature", "identifier": "targetTemperature", "title": "温度", "description": "", "type": "int", "specs": {"min": 16, "max": 31, "step": 0.5, "unit": "℃"}, "uiComponent": "UISwitch"},
        {"function": "newWind", "identifier": "newWindSwitch", "title": "新风", "description": "", "type": "bool", "specs": {"0": "关", "1": "开"}, "uiComponent": "UISwitch"},
        {"function": "newWind", "identifier": "newWindPercentage", "title": "新风", "description": "", "type": "int", "specs": {"min": 1, "max": 100, "step": 1, "unit": "%"}, "uiComponent": "UISwitch"},
        {"function": "newWind", "identifier": "newWindAutoSwitch", "title": "新风", "description": "", "type": "bool", "specs": {"0": "关", "1": "开"}, "uiComponent": "UISwitch"},
        {"function": "workMode", "identifier": "workMode", "title": "模式", "description": "", "type": "enum", "specs": {"1": "制冷", "4": "制热", "2": "除湿", "3": "送风", "0": "自动"}, "uiComponent": "UISwitch"},
        {"function": "windSpeed", "identifier": "windSpeedAutoSwitch", "title": "风速", "description": "", "type": "bool", "specs": {"0": "关", "1": "开"}, "uiComponent": "UISwitch"},
        {"function": "windSpeed", "identifier": "windSpeedPercentage", "title": "风速百分比", "description": "", "type": "int", "specs": {"min": 1, "max": 100, "step": 1, "unit": "%"}, "uiComponent": "UISwitch"},
        {"function": "softWind", "identifier": "softWind", "title": "柔风", "description": "", "type": "bool", "specs": {"1": "开", "0": "关"}, "uiComponent": "UISwitch"},
        {"function": "ECO", "identifier": "ECO", "title": "节能", "description": "", "type": "bool", "specs": {"1": "开", "0": "关"}, "uiComponent": "UISwitch"},
        {"function": "newWindECOSwitch", "identifier": "newWindECOSwitch", "title": "新风节能", "description": "夜间室内环境温度达到舒适区时关闭空调外机，并保持新风继续维护室内舒适度", "type": "bool", "specs": {"1": "开", "0": "关"}, "uiComponent": "UISwitch"},
        {"function": "blueLightSwitch", "identifier": "blueLightSwitch", "title": "小蓝翼灯光", "description": "", "type": "bool", "specs": {"1": "开", "0": "关"}, "uiComponent": "UISwitch"},
        {"function": "PTC", "identifier": "PTC", "title": "电辅热", "description": "", "type": "bool", "specs": {"1": "开", "0": "关"}, "uiComponent": "UISwitch"},
        {"function": "lightSense", "identifier": "lightSense", "title": "光敏", "description": "自动调节灯光亮度和提示音大小", "type": "bool", "specs": {"1": "开", "0": "关"}, "uiComponent": "UISwitch"},
        {"function": "beepSwitch", "identifier": "beepSwitch", "title": "提示音", "description": "", "type": "bool", "specs": {"1": "开", "0": "关"}, "uiComponent": "UISwitch"},
        {"function": "screen", "identifier": "screen", "title": "灯光", "description": "", "type": "bool", "specs": {"1": "开", "0": "关"}, "uiComponent": "UISwitch"},
        {"function": "sleep", "identifier": "sleep", "title": "睡眠模式", "description": "", "type": "enum", "specs": {"1": "标准", "3": "儿童", "2": "老人", "0": "关"}, "uiComponent": "UISwitch"},
        {"function": "purifyDeodorizeSwitch", "identifier": "purifyDeodorizeSwitch", "title": "净化除味", "description": "监测空气质量，智能开启新风", "type": "bool", "specs": {"1": "开", "0": "关"}, "uiComponent": "UISwitch"},
        {"function": "selfClean", "identifier": "selfClean", "title": "蒸发器清洁", "description": "", "type": "bool", "specs": {"1": "开", "0": "关"}, "uiComponent": "UISwitch"},
        {"function": "selfCleanStatus", "identifier": "selfCleanStatus", "title": "蒸发器清洁状态", "description": "", "type": "enum", "specs": {"0": "凝露", "1": "结霜", "2": "除霜", "3": "风干", "4": "失败", "5": "成功", "6": "未启动"}, "uiComponent": "UISwitch"},
        {"function": "antiMoldew", "identifier": "antiMoldew", "title": "干燥", "description": "自动吹干空调内的水汽，保持干燥，防止潮湿而发生霉变", "type": "bool", "specs": {"1": "开", "0": "关"}, "uiComponent": "UISwitch"},
        {"function": "selfLearn", "identifier": "selfLearn", "title": "自学习", "description": "在空调开机时，根据用户习惯自动控制空调", "type": "bool", "specs": {"1": "开", "0": "关"}, "uiComponent": "UISwitch"},
        {"function": "horizontalDirection", "identifier": "horizontalDirection", "title": "左右送风", "description": "", "type": "enum", "specs": {"1": "左右扫风", "2": "左中扫风", "3": "中扫风", "4": "右中扫风", "8": "送风关闭", "9": "送风", "10": "偏左风", "11": "中风", "12": "偏右风", "13": "右风"}, "uiComponent": "UISwitch"},
        {"function": "verticalDirection", "identifier": "verticalDirection", "title": "上下送风", "description": "", "type": "enum", "specs": {"1": "上下扫风", "2": "上中扫风", "3": "中下扫风", "8": "送风关闭", "9": "上风", "10": "偏上风", "11": "中风", "12": "偏下风", "13": "下风"}, "uiComponent": "UISwitch"},
        {"function": "filterAgePercentage", "identifier": "filterAgePercentage", "title": "净化滤芯", "description": "", "type": "int", "specs": {"min": 0, "max": 100, "step": 1, "unit": "%"}, "uiComponent": "UISwitch"},
        {"function": "roomSize", "identifier": "roomSize", "title": "房间大小", "description": "", "type": "int", "specs": {"min": 0, "max": 100, "step": 1, "unit": "㎡"}, "uiComponent": "UISwitch"}
    ]
}


"""
通用空调物模型 fallback。

部分空调（例如 productKey=nGToSO3KTkRRi8G3 的小蓝翼双分区柜机）
在 TCL 云端的 rn-panel-config 里返回 pages.home = []，
即云端没有该型号的小程序面板定义，导致集成解析不出任何属性、实体无法生成。

这里的通用模型只覆盖 TCL 空调的常见属性，实际使用时会被设备快照
(thing/status) 返回的 key 做交集裁剪，因此不会凭空产生设备不支持的实体。
"""

GENERIC_AC_FALLBACK = [
    {"function": "powerSwitch", "identifier": "powerSwitch", "title": "电源开关", "description": "", "type": "bool", "specs": {"0": "关闭", "1": "开启"}, "uiComponent": "UISwitch"},
    {"function": "targetTemperature", "identifier": "targetTemperature", "title": "温度", "description": "", "type": "double", "specs": {"min": "16", "max": "31", "step": "0.5", "unit": "°C", "unitName": "摄氏度"}, "uiComponent": "UISwitch"},
    {"function": "currentTemperature", "identifier": "currentTemperature", "title": "室内温度", "description": "", "type": "int", "specs": {"min": "-30", "max": "60", "step": "1", "unit": "°C", "unitName": "摄氏度"}, "uiComponent": "UIText"},
    {"function": "workMode", "identifier": "workMode", "title": "模式", "description": "", "type": "enum", "specs": {"0": "自动", "1": "制冷", "2": "除湿", "3": "送风", "4": "制热"}, "uiComponent": "UISwitch"},
    {"function": "windSpeed", "identifier": "windSpeedAutoSwitch", "title": "风速自动", "description": "", "type": "bool", "specs": {"0": "手动", "1": "自动"}, "uiComponent": "UISwitch"},
    {"function": "silenceSwitch", "identifier": "silenceSwitch", "title": "静音风", "description": "", "type": "bool", "specs": {"0": "关闭", "1": "开启"}, "uiComponent": "UISwitch"},
    {"function": "turbo", "identifier": "turbo", "title": "强劲风", "description": "", "type": "bool", "specs": {"0": "关闭", "1": "开启"}, "uiComponent": "UISwitch"},
    {"function": "softWind", "identifier": "softWind", "title": "柔风", "description": "", "type": "bool", "specs": {"0": "关闭", "1": "开启"}, "uiComponent": "UISwitch"},
    {"function": "healthy", "identifier": "healthy", "title": "健康模式", "description": "", "type": "bool", "specs": {"0": "关闭", "1": "开启"}, "uiComponent": "UISwitch"},
    {"function": "ECO", "identifier": "ECO", "title": "节能", "description": "", "type": "bool", "specs": {"0": "关闭", "1": "开启"}, "uiComponent": "UISwitch"},
    {"function": "sleep", "identifier": "sleep", "title": "睡眠模式", "description": "", "type": "enum", "specs": {"0": "关闭", "1": "标准模式", "2": "老人模式", "3": "小孩模式"}, "uiComponent": "UISwitch"},
    {"function": "selfClean", "identifier": "selfClean", "title": "蒸发器清洁", "description": "", "type": "bool", "specs": {"0": "关闭", "1": "开启"}, "uiComponent": "UISwitch"},
    {"function": "antiMoldew", "identifier": "antiMoldew", "title": "干燥", "description": "自动吹干空调内的水汽，保持干燥，防止潮湿而发生霉变", "type": "bool", "specs": {"0": "关闭", "1": "开启"}, "uiComponent": "UISwitch"},
    {"function": "PTC", "identifier": "PTC", "title": "电辅热", "description": "", "type": "bool", "specs": {"0": "关闭", "1": "开启"}, "uiComponent": "UISwitch"},
    {"function": "lightSense", "identifier": "lightSense", "title": "光敏", "description": "自动调节灯光亮度和提示音大小", "type": "bool", "specs": {"0": "关闭", "1": "开启"}, "uiComponent": "UISwitch"},
    {"function": "beepSwitch", "identifier": "beepSwitch", "title": "提示音", "description": "", "type": "bool", "specs": {"0": "关闭", "1": "开启"}, "uiComponent": "UISwitch"},
    {"function": "screen", "identifier": "screen", "title": "灯光", "description": "", "type": "bool", "specs": {"0": "关闭", "1": "开启"}, "uiComponent": "UISwitch"},
    {"function": "selfLearn", "identifier": "selfLearn", "title": "自学习", "description": "在空调开机时，根据用户习惯自动控制空调", "type": "bool", "specs": {"0": "关闭", "1": "开启"}, "uiComponent": "UISwitch"},
    {"function": "verticalWind", "identifier": "verticalWind", "title": "上下扫风", "description": "", "type": "bool", "specs": {"0": "关闭", "1": "开启"}, "uiComponent": "UISwitch"},
    {"function": "horizontalWind", "identifier": "horizontalWind", "title": "左右扫风", "description": "", "type": "bool", "specs": {"0": "关闭", "1": "开启"}, "uiComponent": "UISwitch"},
    {"function": "verticalDirection", "identifier": "verticalDirection", "title": "上下送风", "description": "", "type": "enum", "specs": {"1": "上下送风", "2": "上送风", "3": "下送风", "8": "当前位置定格（停摆风）", "9": "上定格", "10": "偏上定格", "11": "上下中定格", "12": "偏下定格", "13": "下定格"}, "uiComponent": "UISwitch"},
    {"function": "horizontalDirection", "identifier": "horizontalDirection", "title": "左右送风", "description": "", "type": "enum", "specs": {"1": "左右送风", "2": "左送风", "3": "中送风", "4": "右送风", "8": "当前位置定格（停摆风）", "9": "左定格", "10": "偏左定格", "11": "左右中定格", "12": "偏右定格", "13": "右定格", "17": "环抱风"}, "uiComponent": "UISwitch"},
]

# 品类 -> 通用物模型，仅在该品类云端面板缺失时使用
GENERIC_BY_CATEGORY = {
    "AC": GENERIC_AC_FALLBACK,
}


def get_fallback_attributes(product_key: str, category: str = None) -> list:
    """获取 fallback 属性列表。

    优先使用 productKey 专属的完整定义；
    若云端面板缺失，则回退到该品类的通用模型（设备快照会再裁剪一次）。
    """
    if product_key in PANEL_CONFIG_FALLBACK:
        return PANEL_CONFIG_FALLBACK[product_key]

    if category:
        return GENERIC_BY_CATEGORY.get(str(category).upper(), [])

    return []


def merge_attributes(api_attributes: list, product_key: str, category: str = None,
                     allowed_keys: set = None) -> list:
    """
    将 API 返回的属性列表与 fallback 数据合并。
    以 API 返回为主，补充 API 中缺失的属性。

    allowed_keys: 设备快照里真实存在的 key 集合。
    传入时仅保留这些 key，避免为设备不支持的属性生成实体。
    """
    if not product_key:
        return api_attributes or []

    fallback = get_fallback_attributes(product_key, category)

    if allowed_keys:
        fallback = [item for item in fallback
                    if item.get('identifier') in allowed_keys]
    if not fallback:
        return api_attributes or []

    if not api_attributes:
        _log_fallback_used(product_key, len(fallback), "API 返回为空")
        return fallback

    # 已有的 identifier 集合
    existing_ids = set()
    for item in api_attributes:
        identifier = item.get('identifier')
        if identifier:
            existing_ids.add(identifier)

    # 补充缺失的属性
    merged = list(api_attributes)
    added = []
    for item in fallback:
        identifier = item.get('identifier')
        if identifier and identifier not in existing_ids:
            merged.append(item)
            added.append(identifier)

    if added:
        _log_fallback_used(product_key, len(added), "补充缺失属性: " + ", ".join(added))

    return merged


def _log_fallback_used(product_key: str, count: int, reason: str):
    import logging
    logger = logging.getLogger(__name__)
    logger.info(
        "Panel config fallback used for productKey=%s, %d attributes added. Reason: %s",
        product_key, count, reason
    )
