from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.tik_tok_search_result_type import TikTokSearchResultType

if TYPE_CHECKING:
    from ..models.tik_tok_search_user import TikTokSearchUser
    from ..models.tik_tok_video import TikTokVideo


T = TypeVar("T", bound="TikTokSearchResult")


@_attrs_define
class TikTokSearchResult:
    """
    Attributes:
        type_ (TikTokSearchResultType): What a search result is: `video` (a video or photo post, in `video`) or `users`
            (a block of matching users, in `users`).
        video (TikTokVideo):
        users (list[TikTokSearchUser] | None): Set on a users result.
    """

    type_: TikTokSearchResultType
    video: TikTokVideo
    users: list[TikTokSearchUser] | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        video = self.video.to_dict()

        users: list[dict[str, Any]] | None
        if isinstance(self.users, list):
            users = []
            for users_type_0_item_data in self.users:
                users_type_0_item = users_type_0_item_data.to_dict()
                users.append(users_type_0_item)

        else:
            users = self.users

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "video": video,
                "users": users,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tik_tok_search_user import TikTokSearchUser  # noqa: PLC0415
        from ..models.tik_tok_video import TikTokVideo  # noqa: PLC0415

        d = dict(src_dict)
        type_ = TikTokSearchResultType(d.pop("type"))

        video = TikTokVideo.from_dict(d.pop("video"))

        def _parse_users(data: object) -> list[TikTokSearchUser] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                users_type_0 = []
                _users_type_0 = data
                for users_type_0_item_data in _users_type_0:
                    users_type_0_item = TikTokSearchUser.from_dict(users_type_0_item_data)

                    users_type_0.append(users_type_0_item)

                return users_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TikTokSearchUser] | None, data)

        users = _parse_users(d.pop("users"))

        tik_tok_search_result = cls(
            type_=type_,
            video=video,
            users=users,
        )

        tik_tok_search_result.additional_properties = d
        return tik_tok_search_result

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
