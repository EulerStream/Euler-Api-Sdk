from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tik_tok_account_restriction_detail import TikTokAccountRestrictionDetail
    from ..models.tik_tok_user_profile import TikTokUserProfile


T = TypeVar("T", bound="RetrieveTikTokUserProfileCrawledResponse")


@_attrs_define
class RetrieveTikTokUserProfileCrawledResponse:
    """
    Attributes:
        code (float):
        message (str | Unset):
        user (TikTokUserProfile | Unset):
        detail (TikTokAccountRestrictionDetail | Unset):
    """

    code: float
    message: str | Unset = UNSET
    user: TikTokUserProfile | Unset = UNSET
    detail: TikTokAccountRestrictionDetail | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        message = self.message

        user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.user, Unset):
            user = self.user.to_dict()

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
        if user is not UNSET:
            field_dict["user"] = user
        if detail is not UNSET:
            field_dict["detail"] = detail

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tik_tok_account_restriction_detail import TikTokAccountRestrictionDetail  # noqa: PLC0415
        from ..models.tik_tok_user_profile import TikTokUserProfile  # noqa: PLC0415

        d = dict(src_dict)
        code = d.pop("code")

        message = d.pop("message", UNSET)

        _user = d.pop("user", UNSET)
        user: TikTokUserProfile | Unset
        if isinstance(_user, Unset):
            user = UNSET
        else:
            user = TikTokUserProfile.from_dict(_user)

        _detail = d.pop("detail", UNSET)
        detail: TikTokAccountRestrictionDetail | Unset
        if isinstance(_detail, Unset):
            detail = UNSET
        else:
            detail = TikTokAccountRestrictionDetail.from_dict(_detail)

        retrieve_tik_tok_user_profile_crawled_response = cls(
            code=code,
            message=message,
            user=user,
            detail=detail,
        )

        retrieve_tik_tok_user_profile_crawled_response.additional_properties = d
        return retrieve_tik_tok_user_profile_crawled_response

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
