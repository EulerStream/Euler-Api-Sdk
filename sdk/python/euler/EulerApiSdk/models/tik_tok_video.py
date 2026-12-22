from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.tik_tok_hashtag import TikTokHashtag
    from ..models.tik_tok_image_post import TikTokImagePost
    from ..models.tik_tok_sound import TikTokSound
    from ..models.tik_tok_user_card import TikTokUserCard
    from ..models.tik_tok_user_stats import TikTokUserStats
    from ..models.tik_tok_video_location import TikTokVideoLocation
    from ..models.tik_tok_video_media import TikTokVideoMedia
    from ..models.tik_tok_video_mention import TikTokVideoMention
    from ..models.tik_tok_video_stats import TikTokVideoStats


T = TypeVar("T", bound="TikTokVideo")


@_attrs_define
class TikTokVideo:
    """
    Attributes:
        id (str):
        description (None | str):
        created_at (None | str): When the video was posted (ISO 8601).
        language (None | str): The language of the description.
        author (TikTokUserCard):
        author_stats (TikTokUserStats):
        sound (TikTokSound):
        stats (TikTokVideoStats):
        media (TikTokVideoMedia):
        image_post (TikTokImagePost):
        hashtags (list[TikTokHashtag]):
        mentions (list[TikTokVideoMention]):
        location (TikTokVideoLocation):
        playlist_id (None | str): The playlist the video belongs to.
        story_expires_at (None | str): When a story expires (ISO 8601); null on anything that is not a story.
        is_ad (bool | None):
        is_ai_generated (bool | None): Whether TikTok labels the video as AI-generated.
    """

    id: str
    description: None | str
    created_at: None | str
    language: None | str
    author: TikTokUserCard
    author_stats: TikTokUserStats
    sound: TikTokSound
    stats: TikTokVideoStats
    media: TikTokVideoMedia
    image_post: TikTokImagePost
    hashtags: list[TikTokHashtag]
    mentions: list[TikTokVideoMention]
    location: TikTokVideoLocation
    playlist_id: None | str
    story_expires_at: None | str
    is_ad: bool | None
    is_ai_generated: bool | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        description: None | str
        description = self.description

        created_at: None | str
        created_at = self.created_at

        language: None | str
        language = self.language

        author = self.author.to_dict()

        author_stats = self.author_stats.to_dict()

        sound = self.sound.to_dict()

        stats = self.stats.to_dict()

        media = self.media.to_dict()

        image_post = self.image_post.to_dict()

        hashtags = []
        for hashtags_item_data in self.hashtags:
            hashtags_item = hashtags_item_data.to_dict()
            hashtags.append(hashtags_item)

        mentions = []
        for mentions_item_data in self.mentions:
            mentions_item = mentions_item_data.to_dict()
            mentions.append(mentions_item)

        location = self.location.to_dict()

        playlist_id: None | str
        playlist_id = self.playlist_id

        story_expires_at: None | str
        story_expires_at = self.story_expires_at

        is_ad: bool | None
        is_ad = self.is_ad

        is_ai_generated: bool | None
        is_ai_generated = self.is_ai_generated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "description": description,
                "created_at": created_at,
                "language": language,
                "author": author,
                "author_stats": author_stats,
                "sound": sound,
                "stats": stats,
                "media": media,
                "image_post": image_post,
                "hashtags": hashtags,
                "mentions": mentions,
                "location": location,
                "playlist_id": playlist_id,
                "story_expires_at": story_expires_at,
                "is_ad": is_ad,
                "is_ai_generated": is_ai_generated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tik_tok_hashtag import TikTokHashtag  # noqa: PLC0415
        from ..models.tik_tok_image_post import TikTokImagePost  # noqa: PLC0415
        from ..models.tik_tok_sound import TikTokSound  # noqa: PLC0415
        from ..models.tik_tok_user_card import TikTokUserCard  # noqa: PLC0415
        from ..models.tik_tok_user_stats import TikTokUserStats  # noqa: PLC0415
        from ..models.tik_tok_video_location import TikTokVideoLocation  # noqa: PLC0415
        from ..models.tik_tok_video_media import TikTokVideoMedia  # noqa: PLC0415
        from ..models.tik_tok_video_mention import TikTokVideoMention  # noqa: PLC0415
        from ..models.tik_tok_video_stats import TikTokVideoStats  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        def _parse_created_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        created_at = _parse_created_at(d.pop("created_at"))

        def _parse_language(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        language = _parse_language(d.pop("language"))

        author = TikTokUserCard.from_dict(d.pop("author"))

        author_stats = TikTokUserStats.from_dict(d.pop("author_stats"))

        sound = TikTokSound.from_dict(d.pop("sound"))

        stats = TikTokVideoStats.from_dict(d.pop("stats"))

        media = TikTokVideoMedia.from_dict(d.pop("media"))

        image_post = TikTokImagePost.from_dict(d.pop("image_post"))

        hashtags = []
        _hashtags = d.pop("hashtags")
        for hashtags_item_data in _hashtags:
            hashtags_item = TikTokHashtag.from_dict(hashtags_item_data)

            hashtags.append(hashtags_item)

        mentions = []
        _mentions = d.pop("mentions")
        for mentions_item_data in _mentions:
            mentions_item = TikTokVideoMention.from_dict(mentions_item_data)

            mentions.append(mentions_item)

        location = TikTokVideoLocation.from_dict(d.pop("location"))

        def _parse_playlist_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        playlist_id = _parse_playlist_id(d.pop("playlist_id"))

        def _parse_story_expires_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        story_expires_at = _parse_story_expires_at(d.pop("story_expires_at"))

        def _parse_is_ad(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_ad = _parse_is_ad(d.pop("is_ad"))

        def _parse_is_ai_generated(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_ai_generated = _parse_is_ai_generated(d.pop("is_ai_generated"))

        tik_tok_video = cls(
            id=id,
            description=description,
            created_at=created_at,
            language=language,
            author=author,
            author_stats=author_stats,
            sound=sound,
            stats=stats,
            media=media,
            image_post=image_post,
            hashtags=hashtags,
            mentions=mentions,
            location=location,
            playlist_id=playlist_id,
            story_expires_at=story_expires_at,
            is_ad=is_ad,
            is_ai_generated=is_ai_generated,
        )

        tik_tok_video.additional_properties = d
        return tik_tok_video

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
