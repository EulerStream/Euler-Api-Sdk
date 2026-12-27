from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tik_tok_short_link_detail import TikTokShortLinkDetail


T = TypeVar("T", bound="ResolveTikTokShortLinkResponse")


@_attrs_define
class ResolveTikTokShortLinkResponse:
    """
    Attributes:
        code (float):
        message (str | Unset):
        url (str | Unset): The TikTok URL the short link points at, without the share's tracking parameters. A URL that
            is not a TikTok short link is returned as it was sent.
        detail (TikTokShortLinkDetail | Unset):
    """

    code: float
    message: str | Unset = UNSET
    url: str | Unset = UNSET
    detail: TikTokShortLinkDetail | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        message = self.message

        url = self.url

        detail: dict[str, Any] | Unset = UNSET
        if not isinstance(self.detail, Unset):
            detail = self.detail.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
            }
        )
        if message is not UNSET:
            field_dict["message"] = message
        if url is not UNSET:
            field_dict["url"] = url
        if detail is not UNSET:
            field_dict["detail"] = detail

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tik_tok_short_link_detail import TikTokShortLinkDetail  # noqa: PLC0415

        d = dict(src_dict)
        code = d.pop("code")

        message = d.pop("message", UNSET)

        url = d.pop("url", UNSET)

        _detail = d.pop("detail", UNSET)
        detail: TikTokShortLinkDetail | Unset
        if isinstance(_detail, Unset):
            detail = UNSET
        else:
            detail = TikTokShortLinkDetail.from_dict(_detail)

        resolve_tik_tok_short_link_response = cls(
            code=code,
            message=message,
            url=url,
            detail=detail,
        )

        resolve_tik_tok_short_link_response.additional_properties = d
        return resolve_tik_tok_short_link_response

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
