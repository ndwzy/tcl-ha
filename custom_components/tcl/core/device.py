import json
import logging
from typing import List

from .attribute import TclAttribute, V1SpecAttributeParser
from ..const import SUPPORTED_CATEGORIES

_LOGGER = logging.getLogger(__name__)


class TclDevice:
    _raw_data: dict
    _attributes: List[TclAttribute]
    _attribute_snapshot_data: dict

    def __init__(self, client, raw: dict):
        self._client = client
        self._raw_data = raw
        self._attributes = []
        self._attribute_snapshot_data = {}

    @property
    def id(self):
        return self._raw_data['deviceId']

    @property
    def name(self):
        return self._raw_data['nickName'] if 'nickName' in self._raw_data else self.id

    @property
    def type(self):
        return self._raw_data['category'] if 'category' in self._raw_data else None

    @property
    def product_key(self):
        return self._raw_data['productKey'] if 'productKey' in self._raw_data else None

    @property
    def is_online(self):
        return self._raw_data['isOnline'] if 'isOnline' in self._raw_data else None

    @property
    def is_control(self):
        return str(self._raw_data.get('weChatControl', '1'))

    @property
    def category(self) -> str:
        """设备品类，统一大写（如 AC）"""
        return str(self._raw_data.get('category') or '').upper()

    @property
    def is_supported(self) -> bool:
        """是否纳入集成管理。

        原实现只认 weChatControl == "1"（微信小程序可控），
        会把 TCL App 账号下 weChatControl == "0" 的设备（例如部分空调）整台丢弃。
        """
        return self.is_control == '1' or self.category in SUPPORTED_CATEGORIES

    @property
    def attributes(self) -> List[TclAttribute]:
        return self._attributes

    @property
    def attribute_snapshot_data(self) -> dict:
        return self._attribute_snapshot_data

    @property
    def getClient(self):
        return self._client

    def update_attribute_snapshot_data(self, new_data: dict):
        # 可以在这里添加数据验证逻辑
        self._attribute_snapshot_data = new_data

    async def async_init(self):
        # 解析Attribute
        # noinspection PyBroadException
        try:
            # 先取一次设备快照：既作为初始状态，也用来裁剪本地物模型 fallback
            snapshot_data = {}
            try:
                snapshot_data = await self._client.get_device_snapshot_data(self.id) or {}
            except Exception:
                _LOGGER.exception('Tcl device %s snapshot fetch failed', self.id)
            self._attribute_snapshot_data = snapshot_data
            allowed_keys = set(snapshot_data.keys()) or None

            parser = V1SpecAttributeParser()
            attributes = await self._client.get_digital_model_from_cache(self, allowed_keys=allowed_keys)

            _LOGGER.info(
                'Device %s (productKey=%s) got %d raw attributes',
                self.id, self.product_key, len(attributes) if attributes else 0
            )

            for item in (attributes or []):
                try:
                    attr = parser.parse_attribute(item)
                    if attr:
                        self._attributes.append(attr)
                        _LOGGER.info(
                            'Device %s parsed: key=%s -> platform=%s',
                            self.id, attr.key, attr.platform
                        )
                    else:
                        _LOGGER.warning(
                            'Device %s attribute %s (type=%s) returned None',
                            self.id, item.get('identifier'), item.get('type')
                        )
                except Exception:
                    _LOGGER.exception(
                        "Tcl device %s attribute %s parsing error occurred",
                        self.id, item.get('name', item.get('identifier', 'unknown'))
                    )

        except Exception:
            _LOGGER.exception('Tcl device %s init failed', self.id)

    def __str__(self) -> str:
        return json.dumps({
            'id': self.id,
            'name': self.name,
            'type': self.type,
            'product_key': self.product_key,
            'is_online': self.is_online,
            'is_control': self.is_control
        })
