from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.spiral_platform import SpiralPlatform

T = TypeVar("T", bound="SpiralRoom")


@_attrs_define
class SpiralRoom:
    """
    Attributes:
        platform (SpiralPlatform):
        channel (str):
        shard_id (str):
        status (str): The room's state, e.g. GLOBAL_ROOM_STATUS_STATE_CONNECTED. Empty when the room has none stored.
        created_at (float): When the subscription was made, in Unix milliseconds.
    """

    platform: SpiralPlatform
    channel: str
    shard_id: str
    status: str
    created_at: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        platform = self.platform.value

        channel = self.channel

        shard_id = self.shard_id

        status = self.status

        created_at = self.created_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "platform": platform,
                "channel": channel,
                "shard_id": shard_id,
                "status": status,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        platform = SpiralPlatform(d.pop("platform"))

        channel = d.pop("channel")

        shard_id = d.pop("shard_id")

        status = d.pop("status")

        created_at = d.pop("created_at")

        spiral_room = cls(
            platform=platform,
            channel=channel,
            shard_id=shard_id,
            status=status,
            created_at=created_at,
        )

        spiral_room.additional_properties = d
        return spiral_room

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
