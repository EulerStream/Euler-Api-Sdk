from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.tik_tok_image_post import TikTokImagePost
    from ..models.tik_tok_video_detailed_music import TikTokVideoDetailedMusic
    from ..models.tik_tok_video_detailed_statistics import TikTokVideoDetailedStatistics
    from ..models.tik_tok_video_detailed_video_data import TikTokVideoDetailedVideoData
    from ..models.tik_tok_video_location import TikTokVideoLocation
    from ..models.tik_tok_video_mention import TikTokVideoMention
    from ..models.tik_tok_video_subtitle import TikTokVideoSubtitle


T = TypeVar("T", bound="TikTokVideoDetailedVideo")


@_attrs_define
class TikTokVideoDetailedVideo:
    """
    Attributes:
        id (str):
        thumbnail (str):
        description (str):
        hashtags (list[str]):
        music (TikTokVideoDetailedMusic):
        cover_urls (list[str]):
        origin_cover_urls (list[str]):
        dynamic_cover_url (None | str): The animated cover.
        video_data (TikTokVideoDetailedVideoData):
        duration (float): The video's length in seconds.
        width (float):
        height (float):
        bitrate (float):
        format_ (str):
        ratio (float): The default rendition's vertical resolution, e.g. 540.
        statistics (TikTokVideoDetailedStatistics):
        allow_download (bool):
        is_ad (bool):
        is_story (bool):
        created_at (None | str): When the video was posted (ISO 8601).
        language (None | str): The language of the description.
        subtitles (list[TikTokVideoSubtitle]): The captions TikTok has for the video, in every language it has them in.
        closed_caption (TikTokVideoSubtitle):
        image_post (TikTokImagePost):
        mentions (list[TikTokVideoMention]): The users the description mentions.
        location (TikTokVideoLocation):
        is_ai_generated (bool | None):
    """

    id: str
    thumbnail: str
    description: str
    hashtags: list[str]
    music: TikTokVideoDetailedMusic
    cover_urls: list[str]
    origin_cover_urls: list[str]
    dynamic_cover_url: None | str
    video_data: TikTokVideoDetailedVideoData
    duration: float
    width: float
    height: float
    bitrate: float
    format_: str
    ratio: float
    statistics: TikTokVideoDetailedStatistics
    allow_download: bool
    is_ad: bool
    is_story: bool
    created_at: None | str
    language: None | str
    subtitles: list[TikTokVideoSubtitle]
    closed_caption: TikTokVideoSubtitle
    image_post: TikTokImagePost
    mentions: list[TikTokVideoMention]
    location: TikTokVideoLocation
    is_ai_generated: bool | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        thumbnail = self.thumbnail

        description = self.description

        hashtags = self.hashtags

        music = self.music.to_dict()

        cover_urls = self.cover_urls

        origin_cover_urls = self.origin_cover_urls

        dynamic_cover_url: None | str
        dynamic_cover_url = self.dynamic_cover_url

        video_data = self.video_data.to_dict()

        duration = self.duration

        width = self.width

        height = self.height

        bitrate = self.bitrate

        format_ = self.format_

        ratio = self.ratio

        statistics = self.statistics.to_dict()

        allow_download = self.allow_download

        is_ad = self.is_ad

        is_story = self.is_story

        created_at: None | str
        created_at = self.created_at

        language: None | str
        language = self.language

        subtitles = []
        for subtitles_item_data in self.subtitles:
            subtitles_item = subtitles_item_data.to_dict()
            subtitles.append(subtitles_item)

        closed_caption = self.closed_caption.to_dict()

        image_post = self.image_post.to_dict()

        mentions = []
        for mentions_item_data in self.mentions:
            mentions_item = mentions_item_data.to_dict()
            mentions.append(mentions_item)

        location = self.location.to_dict()

        is_ai_generated: bool | None
        is_ai_generated = self.is_ai_generated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "thumbnail": thumbnail,
                "description": description,
                "hashtags": hashtags,
                "music": music,
                "cover_urls": cover_urls,
                "origin_cover_urls": origin_cover_urls,
                "dynamic_cover_url": dynamic_cover_url,
                "video_data": video_data,
                "duration": duration,
                "width": width,
                "height": height,
                "bitrate": bitrate,
                "format": format_,
                "ratio": ratio,
                "statistics": statistics,
                "allow_download": allow_download,
                "is_ad": is_ad,
                "is_story": is_story,
                "created_at": created_at,
                "language": language,
                "subtitles": subtitles,
                "closed_caption": closed_caption,
                "image_post": image_post,
                "mentions": mentions,
                "location": location,
                "is_ai_generated": is_ai_generated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tik_tok_image_post import TikTokImagePost  # noqa: PLC0415
        from ..models.tik_tok_video_detailed_music import TikTokVideoDetailedMusic  # noqa: PLC0415
        from ..models.tik_tok_video_detailed_statistics import TikTokVideoDetailedStatistics  # noqa: PLC0415
        from ..models.tik_tok_video_detailed_video_data import TikTokVideoDetailedVideoData  # noqa: PLC0415
        from ..models.tik_tok_video_location import TikTokVideoLocation  # noqa: PLC0415
        from ..models.tik_tok_video_mention import TikTokVideoMention  # noqa: PLC0415
        from ..models.tik_tok_video_subtitle import TikTokVideoSubtitle  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        thumbnail = d.pop("thumbnail")

        description = d.pop("description")

        hashtags = cast(list[str], d.pop("hashtags"))

        music = TikTokVideoDetailedMusic.from_dict(d.pop("music"))

        cover_urls = cast(list[str], d.pop("cover_urls"))

        origin_cover_urls = cast(list[str], d.pop("origin_cover_urls"))

        def _parse_dynamic_cover_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        dynamic_cover_url = _parse_dynamic_cover_url(d.pop("dynamic_cover_url"))

        video_data = TikTokVideoDetailedVideoData.from_dict(d.pop("video_data"))

        duration = d.pop("duration")

        width = d.pop("width")

        height = d.pop("height")

        bitrate = d.pop("bitrate")

        format_ = d.pop("format")

        ratio = d.pop("ratio")

        statistics = TikTokVideoDetailedStatistics.from_dict(d.pop("statistics"))

        allow_download = d.pop("allow_download")

        is_ad = d.pop("is_ad")

        is_story = d.pop("is_story")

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

        subtitles = []
        _subtitles = d.pop("subtitles")
        for subtitles_item_data in _subtitles:
            subtitles_item = TikTokVideoSubtitle.from_dict(subtitles_item_data)

            subtitles.append(subtitles_item)

        closed_caption = TikTokVideoSubtitle.from_dict(d.pop("closed_caption"))

        image_post = TikTokImagePost.from_dict(d.pop("image_post"))

        mentions = []
        _mentions = d.pop("mentions")
        for mentions_item_data in _mentions:
            mentions_item = TikTokVideoMention.from_dict(mentions_item_data)

            mentions.append(mentions_item)

        location = TikTokVideoLocation.from_dict(d.pop("location"))

        def _parse_is_ai_generated(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_ai_generated = _parse_is_ai_generated(d.pop("is_ai_generated"))

        tik_tok_video_detailed_video = cls(
            id=id,
            thumbnail=thumbnail,
            description=description,
            hashtags=hashtags,
            music=music,
            cover_urls=cover_urls,
            origin_cover_urls=origin_cover_urls,
            dynamic_cover_url=dynamic_cover_url,
            video_data=video_data,
            duration=duration,
            width=width,
            height=height,
            bitrate=bitrate,
            format_=format_,
            ratio=ratio,
            statistics=statistics,
            allow_download=allow_download,
            is_ad=is_ad,
            is_story=is_story,
            created_at=created_at,
            language=language,
            subtitles=subtitles,
            closed_caption=closed_caption,
            image_post=image_post,
            mentions=mentions,
            location=location,
            is_ai_generated=is_ai_generated,
        )

        tik_tok_video_detailed_video.additional_properties = d
        return tik_tok_video_detailed_video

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
