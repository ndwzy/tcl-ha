from homeassistant.const import Platform

DOMAIN = 'tcl'

SUPPORTED_PLATFORMS = [
    Platform.SELECT,
    Platform.NUMBER,
    Platform.SENSOR,
    Platform.SWITCH,
    Platform.CLIMATE # 添加这一行
]

FILTER_TYPE_INCLUDE = 'include'
FILTER_TYPE_EXCLUDE = 'exclude'

# 除「微信小程序可控」设备外，额外支持的品类。
# TCL 账号下的设备 weChatControl 可能为 "0"（不属于小程序控制范围），
# 但云端控制接口同样可用，这类设备按品类放行。
SUPPORTED_CATEGORIES = ('AC',)

# 登录方式
LOGIN_METHOD_TOKEN = 'token'
LOGIN_METHOD_PASSWORD = 'password'
LOGIN_METHOD_SMS = 'sms'