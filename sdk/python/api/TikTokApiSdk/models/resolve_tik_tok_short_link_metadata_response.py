from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tik_tok_share_user import TikTokShareUser


T = TypeVar("T", bound="ResolveTikTokShortLinkMetadataResponse")


@_attrs_define
class ResolveTikTokShortLinkMetadataResponse:
    """
    Attributes:
        code (float):
        message (str | Unset):
        share_user (TikTokShareUser | Unset):
        video_id (None | str | Unset): The ID of the video the link was made for.
        share_id (None | str | Unset): The ID of the share: one per link the share panel generated.
        shared_at (None | str | Unset): When the link was shared, as an ISO-8601 timestamp (UTC).
        source (None | str | Unset): How the link was shared, e.g. `app_panel_share`.
        device (None | str | Unset): The device the link was shared from, e.g. `ios` or `android`.
        language (None | str | Unset): The device language of the account that shared the link, e.g. `en`.
        region (None | str | Unset): The region of the account that shared the link, an ISO 3166-1 alpha-2 code.
    """

    code: float
    message: str | Unset = UNSET
    share_user: TikTokShareUser | Unset = UNSET
    video_id: None | str | Unset = UNSET
    share_id: None | str | Unset = UNSET
    shared_at: None | str | Unset = UNSET
    source: None | str | Unset = UNSET
    device: None | str | Unset = UNSET
    language: None | str | Unset = UNSET
    region: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        message = self.message

        share_user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.share_user, Unset):
            share_user = self.share_user.to_dict()

        video_id: None | str | Unset
        if isinstance(self.video_id, Unset):
            video_id = UNSET
        else:
            video_id = self.video_id

        share_id: None | str | Unset
        if isinstance(self.share_id, Unset):
            share_id = UNSET
        else:
            share_id = self.share_id

        shared_at: None | str | Unset
        if isinstance(self.shared_at, Unset):
            shared_at = UNSET
        else:
            shared_at = self.shared_at

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        device: None | str | Unset
        if isinstance(self.device, Unset):
            device = UNSET
        else:
            device = self.device

        language: None | str | Unset
        if isinstance(self.language, Unset):
            language = UNSET
        else:
            language = self.language

        region: None | str | Unset
        if isinstance(self.region, Unset):
            region = UNSET
        else:
            region = self.region

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
            }
        )
        if message is not UNSET:
            field_dict["message"] = message
        if share_user is not UNSET:
            field_dict["share_user"] = share_user
        if video_id is not UNSET:
            field_dict["video_id"] = video_id
        if share_id is not UNSET:
            field_dict["share_id"] = share_id
        if shared_at is not UNSET:
            field_dict["shared_at"] = shared_at
        if source is not UNSET:
            field_dict["source"] = source
        if device is not UNSET:
            field_dict["device"] = device
        if language is not UNSET:
            field_dict["language"] = language
        if region is not UNSET:
            field_dict["region"] = region

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tik_tok_share_user import TikTokShareUser  # noqa: PLC0415

        d = dict(src_dict)
        code = d.pop("code")

        message = d.pop("message", UNSET)

        _share_user = d.pop("share_user", UNSET)
        share_user: TikTokShareUser | Unset
        if isinstance(_share_user, Unset):
            share_user = UNSET
        else:
            share_user = TikTokShareUser.from_dict(_share_user)

        def _parse_video_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        video_id = _parse_video_id(d.pop("video_id", UNSET))

        def _parse_share_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        share_id = _parse_share_id(d.pop("share_id", UNSET))

        def _parse_shared_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shared_at = _parse_shared_at(d.pop("shared_at", UNSET))

        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))

        def _parse_device(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device = _parse_device(d.pop("device", UNSET))

        def _parse_language(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        language = _parse_language(d.pop("language", UNSET))

        def _parse_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region = _parse_region(d.pop("region", UNSET))

        resolve_tik_tok_short_link_metadata_response = cls(
            code=code,
            message=message,
            share_user=share_user,
            video_id=video_id,
            share_id=share_id,
            shared_at=shared_at,
            source=source,
            device=device,
            language=language,
            region=region,
        )

        resolve_tik_tok_short_link_metadata_response.additional_properties = d
        return resolve_tik_tok_short_link_metadata_response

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
