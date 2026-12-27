from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.connect_refusal_detail import ConnectRefusalDetail


T = TypeVar("T", bound="ConnectRefusalResponse")


@_attrs_define
class ConnectRefusalResponse:
    """
    Attributes:
        code (float):
        detail (ConnectRefusalDetail):
        message (str | Unset):
    """

    code: float
    detail: ConnectRefusalDetail
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        detail = self.detail.to_dict()

        message = self.message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "detail": detail,
            }
        )
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connect_refusal_detail import ConnectRefusalDetail  # noqa: PLC0415

        d = dict(src_dict)
        code = d.pop("code")

        detail = ConnectRefusalDetail.from_dict(d.pop("detail"))

        message = d.pop("message", UNSET)

        connect_refusal_response = cls(
            code=code,
            detail=detail,
            message=message,
        )

        connect_refusal_response.additional_properties = d
        return connect_refusal_response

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
