from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.tik_tok_account_restriction_reason import TikTokAccountRestrictionReason

T = TypeVar("T", bound="TikTokAccountRestrictionDetail")


@_attrs_define
class TikTokAccountRestrictionDetail:
    """
    Attributes:
        reason (TikTokAccountRestrictionReason):
    """

    reason: TikTokAccountRestrictionReason
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason = self.reason.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = TikTokAccountRestrictionReason(d.pop("reason"))

        tik_tok_account_restriction_detail = cls(
            reason=reason,
        )

        tik_tok_account_restriction_detail.additional_properties = d
        return tik_tok_account_restriction_detail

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
