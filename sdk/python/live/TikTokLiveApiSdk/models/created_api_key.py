from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CreatedApiKey")


@_attrs_define
class CreatedApiKey:
    """
    Attributes:
        name (str):
        prefix (None | str):
        suffix (str):
        account_id (float):
        updated_at (datetime.datetime):
        created_at (datetime.datetime):
        id (float):
        value (str):
    """

    name: str
    prefix: None | str
    suffix: str
    account_id: float
    updated_at: datetime.datetime
    created_at: datetime.datetime
    id: float
    value: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        prefix: None | str
        prefix = self.prefix

        suffix = self.suffix

        account_id = self.account_id

        updated_at = self.updated_at.isoformat()

        created_at = self.created_at.isoformat()

        id = self.id

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "prefix": prefix,
                "suffix": suffix,
                "account_id": account_id,
                "updated_at": updated_at,
                "created_at": created_at,
                "id": id,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        def _parse_prefix(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        prefix = _parse_prefix(d.pop("prefix"))

        suffix = d.pop("suffix")

        account_id = d.pop("account_id")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        id = d.pop("id")

        value = d.pop("value")

        created_api_key = cls(
            name=name,
            prefix=prefix,
            suffix=suffix,
            account_id=account_id,
            updated_at=updated_at,
            created_at=created_at,
            id=id,
            value=value,
        )

        created_api_key.additional_properties = d
        return created_api_key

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
