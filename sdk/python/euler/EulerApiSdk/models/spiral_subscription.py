from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.spiral_platform import SpiralPlatform

T = TypeVar("T", bound="SpiralSubscription")


@_attrs_define
class SpiralSubscription:
    """
    Attributes:
        platform (SpiralPlatform):
        channel (str):
        shard_id (str):
        status (str): The room's state, e.g. GLOBAL_ROOM_STATUS_STATE_CONNECTED. Empty when the room has none stored.
        created_at (float): When the subscription was made, in Unix milliseconds.
        connection_id (str):
        jwt_id (None | str):
        jwt_name (None | str):
    """

    platform: SpiralPlatform
    channel: str
    shard_id: str
    status: str
    created_at: float
    connection_id: str
    jwt_id: None | str
    jwt_name: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        platform = self.platform.value

        channel = self.channel

        shard_id = self.shard_id

        status = self.status

        created_at = self.created_at

        connection_id = self.connection_id

        jwt_id: None | str
        jwt_id = self.jwt_id

        jwt_name: None | str
        jwt_name = self.jwt_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "platform": platform,
                "channel": channel,
                "shard_id": shard_id,
                "status": status,
                "created_at": created_at,
                "connection_id": connection_id,
                "jwt_id": jwt_id,
                "jwt_name": jwt_name,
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

        connection_id = d.pop("connection_id")

        def _parse_jwt_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        jwt_id = _parse_jwt_id(d.pop("jwt_id"))

        def _parse_jwt_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        jwt_name = _parse_jwt_name(d.pop("jwt_name"))

        spiral_subscription = cls(
            platform=platform,
            channel=channel,
            shard_id=shard_id,
            status=status,
            created_at=created_at,
            connection_id=connection_id,
            jwt_id=jwt_id,
            jwt_name=jwt_name,
        )

        spiral_subscription.additional_properties = d
        return spiral_subscription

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
