from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TikTokShareUser")


@_attrs_define
class TikTokShareUser:
    """
    Attributes:
        id (None | str): The numeric TikTok user ID of the account that generated the link.
        sec_uid (None | str): The secure user ID (sec_uid) of the account that generated the link.
    """

    id: None | str
    sec_uid: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: None | str
        id = self.id

        sec_uid: None | str
        sec_uid = self.sec_uid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "sec_uid": sec_uid,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))

        def _parse_sec_uid(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sec_uid = _parse_sec_uid(d.pop("sec_uid"))

        tik_tok_share_user = cls(
            id=id,
            sec_uid=sec_uid,
        )

        tik_tok_share_user.additional_properties = d
        return tik_tok_share_user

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
