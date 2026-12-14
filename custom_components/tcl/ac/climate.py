import asyncio
import logging
from typing import Any

from homeassistant.components.climate import ClimateEntity
from homeassistant.components.climate.const import (
    ClimateEntityFeature,
    HVACMode,
    HVACAction,
    SWING_ON,
    SWING_OFF,
    SWING_BOTH,
    SWING_VERTICAL,
    SWING_HORIZONTAL,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import ATTR_TEMPERATURE, UnitOfTemperature, Platform
from homeassistant.core import HomeAssistant

from ..core.attribute import TclAttribute
from ..core.device import TclDevice
from ..entity import TclAbstractEntity

_LOGGER = logging.getLogger(__name__)

MODE_MAP = {
    "auto": HVACMode.AUTO,
    "cool": HVACMode.COOL,
    "dry": HVACMode.DRY,
    "fan_only": HVACMode.FAN_ONLY,
    "heat": HVACMode.HEAT,
}

REVERSE_MODE_MAP = {v: k for k, v in MODE_MAP.items()}
STR_TO_CODE = {
    "auto": 0,
    "cool": 1,
    "dry": 2,
    "fan_only": 3,
    "heat": 4
}
REVERSE_STR_TO_CODE = {v: k for k, v in STR_TO_CODE.items()}

# 百分比风速机型（windSpeedPercentage 0-100）
FAN_SPEED_MAP = {
    "自动": 0,
    "低": 20,
    "中低": 25,
    "中": 50,
    "高": 75,
    "全速": 100,
}
REVERSE_FAN_SPEED_MAP = {v: k for k, v in FAN_SPEED_MAP.items()}

# 档位风速机型（windSpeed 枚举）
# 依据云端面板规则推断：2 → 低速风，6 → 高速风，0 → 自动
WIND_SPEED_LEVEL_MAP = {
    "自动": 0,
    "静音": 1,
    "低": 2,
    "中低": 3,
    "中": 4,
    "中高": 5,
    "高": 6,
}
REVERSE_WIND_SPEED_LEVEL_MAP = {v: k for k, v in WIND_SPEED_LEVEL_MAP.items()}


def _to_int(value):
    """把云端可能返回的 int / str 统一成 int，失败返回 None"""
    if value is None:
        return None
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return None


def _to_float(value):
    if value is None:
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _first(data: dict, *keys):
    """按顺序返回第一个存在的 key 的值"""
    for key in keys:
        if key in data and data[key] is not None:
            return data[key]
    return None


async def async_setup_entry(hass: HomeAssistant, config_entry: ConfigEntry, async_add_entities) -> None:
    """设置 TCL 空调实体"""
    domain = "tcl"
    devices = hass.data[domain]["devices"]

    entities = []
    for device in devices:
        # 检查设备是否包含空调相关的属性，以此判断是否为空调设备
        has_climate_attrs = any(
            attr.key in ("powerSwitch", "workMode", "targetTemperature", "windSpeedPercentage") for attr in
            device.attributes)
        if has_climate_attrs:
            # 为该空调设备创建一个"虚拟"的 TclAttribute，用于兼容 TclAbstractEntity 的构造函数
            display_name = device.name if '空调' in str(device.name) else f"{device.name} 空调"
            climate_attr = TclAttribute(
                key="climate_control",  # 为气候实体定义一个通用 key
                display_name=display_name,  # 气候实体显示名称
                platform=Platform.CLIMATE  # 指定平台为 Climate
            )
            entities.append(TclClimateEntity(device, climate_attr))

    async_add_entities(entities)


class TclClimateEntity(TclAbstractEntity, ClimateEntity):
    """TCL 空调实体"""

    # 初始化支持的特性，温度单位和 HVAC 模式
    _attr_supported_features = (
            ClimateEntityFeature.TARGET_TEMPERATURE
            | ClimateEntityFeature.FAN_MODE
            | ClimateEntityFeature.SWING_MODE
            # 新增下面两行，开启 UI 的开关按钮
            | ClimateEntityFeature.TURN_ON
            | ClimateEntityFeature.TURN_OFF
        # 移除 ClimateEntityFeature.HVAC_MODE，因为您的 HomeAssistant 版本可能不支持此属性
    )
    _attr_native_temperature_unit = UnitOfTemperature.CELSIUS
    _attr_hvac_modes = [HVACMode.OFF] + list(MODE_MAP.values())
    _attr_min_temp = 16
    _attr_max_temp = 31
    _attr_target_temperature_step = 0.5

    def __init__(self, device: TclDevice, attribute: TclAttribute):
        """初始化空调实体。"""
        # 调用 TclAbstractEntity 的构造函数，它会处理 unique_id、name、device_info 以及事件监听
        super().__init__(device, attribute)

        # 初始化记忆模式，默认给个自动，防止第一次无数据
        self._last_on_mode = HVACMode.AUTO
        # 风速协议：部分机型上报 windSpeed 档位(0-6)，部分机型上报 windSpeedPercentage 百分比
        self._fan_protocol = (
            'level' if _first(device.attribute_snapshot_data, 'windSpeed', 'windSpeedLevel') is not None
            else 'percent'
        )
        # 扫风开关字段名：老机型 verticalWind/horizontalWind，部分机型 verticalSwitch/horizontalSwitch
        data = device.attribute_snapshot_data
        self._swing_vertical_key = 'verticalWind' if 'verticalWind' in data else 'verticalSwitch'
        self._swing_horizontal_key = 'horizontalWind' if 'horizontalWind' in data else 'horizontalSwitch'

    @property
    def fan_modes(self):
        """风速列表（按机型协议区分）"""
        if self._fan_protocol == 'level':
            return list(WIND_SPEED_LEVEL_MAP.keys())
        return list(FAN_SPEED_MAP.keys())

    @property
    def swing_modes(self):
        """摆动列表"""
        return [SWING_OFF, SWING_BOTH, SWING_VERTICAL, SWING_HORIZONTAL]

    def _update_value(self) -> None:
        """从设备属性数据中更新实体状态。"""
        data = self._device.attribute_snapshot_data

        # 电源状态
        power = data.get("powerSwitch")
        if power is None:
            # 如果 powerSwitch 不存在，可能设备离线或数据未完全加载
            self._attr_available = False
            return

        self._attr_available = True

        # HVAC 模式
        if power in ["off", False, 0, "0"]:
            self._attr_hvac_mode = HVACMode.OFF
        else:
            mode_code = _to_int(data.get("workMode"))
            mode_key = REVERSE_STR_TO_CODE.get(mode_code, "auto")
            self._attr_hvac_mode = MODE_MAP.get(mode_key, HVACMode.AUTO)
            # 只要不是关机，就实时记录当前模式到记忆变量
            self._last_on_mode = self._attr_hvac_mode

        # HVAC 动作
        if self._attr_hvac_mode == HVACMode.HEAT:
            self._attr_hvac_action = HVACAction.HEATING
        elif self._attr_hvac_mode == HVACMode.COOL:
            self._attr_hvac_action = HVACAction.COOLING
        elif self._attr_hvac_mode == HVACMode.DRY:
            self._attr_hvac_action = HVACAction.DRYING
        elif self._attr_hvac_mode == HVACMode.FAN_ONLY:
            self._attr_hvac_action = HVACAction.FAN
        elif self._attr_hvac_mode == HVACMode.AUTO:
            self._attr_hvac_action = HVACAction.IDLE  # 自动模式下设为空闲
        else:
            self._attr_hvac_action = HVACAction.IDLE

        # 目标温度
        target = _to_float(data.get("targetTemperature"))
        self._attr_native_target_temperature = target if target is not None else 24

        # 当前温度
        self._attr_native_current_temperature = _to_float(
            _first(data, "currentTemperature", "indoorTemperature")
        )

        # 风速
        if self._fan_protocol == 'level':
            level = _to_int(_first(data, "windSpeed", "windSpeedLevel"))
            self._attr_fan_mode = REVERSE_WIND_SPEED_LEVEL_MAP.get(level, "自动")
        else:
            percentage = _to_float(data.get("windSpeedPercentage"))
            if percentage is not None:
                # 找到最接近的预设风速
                closest_speed = min(FAN_SPEED_MAP.values(), key=lambda x: abs(x - percentage))
                self._attr_fan_mode = REVERSE_FAN_SPEED_MAP.get(closest_speed, "自动")
            else:
                self._attr_fan_mode = "自动"

        # 摆动模式
        vertical = _to_int(data.get(self._swing_vertical_key))
        horizontal = _to_int(data.get(self._swing_horizontal_key))
        if vertical == 1 and horizontal == 1:
            self._attr_swing_mode = SWING_BOTH
        elif vertical == 1:
            self._attr_swing_mode = SWING_VERTICAL
        elif horizontal == 1:
            self._attr_swing_mode = SWING_HORIZONTAL
        else:
            self._attr_swing_mode = SWING_OFF

    async def async_set_hvac_mode(self, hvac_mode: HVACMode) -> None:
        """设置 HVAC 模式。"""
        if hvac_mode == HVACMode.OFF:
            self._send_command({"powerSwitch": 0})
        else:
            # 如果当前是关闭状态，先打开电源
            if self._device.attribute_snapshot_data.get("powerSwitch") in ["off", False, 0, "0"]:
                self._send_command({"powerSwitch": 1})
                await asyncio.sleep(0.5)  # 稍微延迟，确保电源状态已更新
            mode_key = REVERSE_MODE_MAP.get(hvac_mode, "auto")
            self._send_command({"workMode": STR_TO_CODE.get(mode_key, 0)})

    async def async_turn_on(self):
        """Turn the entity on."""
        # 获取记忆模式
        target_mode = self._last_on_mode

        # 安全防御：如果记忆模式是 OFF (极少见)，则强制转为自动
        if target_mode == HVACMode.OFF:
            target_mode = HVACMode.AUTO

        # 调用自身的设置模式方法 (注意要加 await 和 self)
        await self.async_set_hvac_mode(target_mode)

    async def async_turn_off(self):
        """Turn the entity off."""
        # 关机前最后保存一次当前模式 (双重保险)
        if self._attr_hvac_mode != HVACMode.OFF:
            self._last_on_mode = self._attr_hvac_mode

        # 设置为 OFF
        await self.async_set_hvac_mode(HVACMode.OFF)

    async def async_set_fan_mode(self, fan_mode: str) -> None:
        """设置风扇模式。"""
        if self._fan_protocol == 'level':
            level = WIND_SPEED_LEVEL_MAP.get(fan_mode)
            if level is None:
                _LOGGER.warning(f"无法识别的风扇模式: {fan_mode}")
                return
            self._send_command({"windSpeed": level})
            return

        # 将自定义模式名称转换为对应的风速百分比
        target_speed = FAN_SPEED_MAP.get(fan_mode)
        if target_speed is not None:
            self._send_command({"windSpeedPercentage": target_speed})
        else:
            _LOGGER.warning(f"无法识别的风扇模式: {fan_mode}")

    async def async_set_temperature(self, **kwargs: Any) -> None:
        """设置目标温度。"""
        temp = kwargs.get(ATTR_TEMPERATURE)
        if temp is not None:
            self._send_command({"targetTemperature": temp})

    async def async_set_swing_mode(self, swing_mode: str) -> None:
        """设置摆动"""
        v_key = self._swing_vertical_key
        h_key = self._swing_horizontal_key

        if swing_mode == SWING_OFF:
            self._send_command({v_key: 0, h_key: 0})
        elif swing_mode == SWING_BOTH:
            self._send_command({v_key: 1, 'verticalDirection': 1, h_key: 1, 'horizontalDirection': 1})
        elif swing_mode == SWING_VERTICAL:
            self._send_command({v_key: 1, 'verticalDirection': 1, h_key: 0})
        elif swing_mode == SWING_HORIZONTAL:
            self._send_command({v_key: 0, h_key: 1, 'horizontalDirection': 1})
