from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.spiral_transport import SpiralTransport

T = TypeVar("T", bound="SpiralConnection")


@_attrs_define
class SpiralConnection:
    """
    Attributes:
        connection_id (str):
        account_id (float):
        api_key_id (float):
        jwt_id (None | str):
        jwt_name (None | str):
        jwt_has_session (bool):
        transport (None | SpiralTransport): How the client reached Spiral. Null when its gateway did not say.
        created_at (float): When the connection was opened, in Unix milliseconds.
        last_heartbeat_at (float): Unix milliseconds.
    """

    connection_id: str
    account_id: float
    api_key_id: float
    jwt_id: None | str
    jwt_name: None | str
    jwt_has_session: bool
    transport: None | SpiralTransport
    created_at: float
    last_heartbeat_at: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        connection_id = self.connection_id

        account_id = self.account_id

        api_key_id = self.api_key_id

        jwt_id: None | str
        jwt_id = self.jwt_id

        jwt_name: None | str
        jwt_name = self.jwt_name

        jwt_has_session = self.jwt_has_session

        transport: None | str
        if isinstance(self.transport, SpiralTransport):
            transport = self.transport.value
        else:
            transport = self.transport

        created_at = self.created_at

        last_heartbeat_at = self.last_heartbeat_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "connection_id": connection_id,
                "account_id": account_id,
                "api_key_id": api_key_id,
                "jwt_id": jwt_id,
                "jwt_name": jwt_name,
                "jwt_has_session": jwt_has_session,
                "transport": transport,
                "created_at": created_at,
                "last_heartbeat_at": last_heartbeat_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        connection_id = d.pop("connection_id")

        account_id = d.pop("account_id")

        api_key_id = d.pop("api_key_id")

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

        jwt_has_session = d.pop("jwt_has_session")

        def _parse_transport(data: object) -> None | SpiralTransport:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                transport_type_1 = SpiralTransport(data)

                return transport_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SpiralTransport, data)

        transport = _parse_transport(d.pop("transport"))

        created_at = d.pop("created_at")

        last_heartbeat_at = d.pop("last_heartbeat_at")

        spiral_connection = cls(
            connection_id=connection_id,
            account_id=account_id,
            api_key_id=api_key_id,
            jwt_id=jwt_id,
            jwt_name=jwt_name,
            jwt_has_session=jwt_has_session,
            transport=transport,
            created_at=created_at,
            last_heartbeat_at=last_heartbeat_at,
        )

        spiral_connection.additional_properties = d
        return spiral_connection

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
