from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_tik_tok_video_detailed_response import RetrieveTikTokVideoDetailedResponse
from ...models.retrieve_tik_tok_video_detailed_response_429 import RetrieveTikTokVideoDetailedResponse429
from ...models.retrieve_tik_tok_video_detailed_response_500 import RetrieveTikTokVideoDetailedResponse500
from ...models.retrieve_tik_tok_video_detailed_x_caption_source import RetrieveTikTokVideoDetailedXCaptionSource
from ...models.route_image_source import RouteImageSource
from ...types import UNSET, Response, Unset


def _get_kwargs(
    video_id: str,
    *,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokVideoDetailedXCaptionSource | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_image_source, Unset):
        headers["x-image-source"] = str(x_image_source)

    if not isinstance(x_caption_source, Unset):
        headers["x-caption-source"] = str(x_caption_source)

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/videos/{video_id}".format(
            video_id=quote(str(video_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    RetrieveTikTokVideoDetailedResponse
    | RetrieveTikTokVideoDetailedResponse429
    | RetrieveTikTokVideoDetailedResponse500
    | None
):
    if response.status_code == 200:
        response_200 = RetrieveTikTokVideoDetailedResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveTikTokVideoDetailedResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveTikTokVideoDetailedResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RetrieveTikTokVideoDetailedResponse
    | RetrieveTikTokVideoDetailedResponse429
    | RetrieveTikTokVideoDetailedResponse500
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    video_id: str,
    *,
    client: AuthenticatedClient,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokVideoDetailedXCaptionSource | Unset = UNSET,
) -> Response[
    RetrieveTikTokVideoDetailedResponse
    | RetrieveTikTokVideoDetailedResponse429
    | RetrieveTikTokVideoDetailedResponse500
]:
    """Retrieve a TikTok video by its numeric video ID: description, hashtags, music, covers, the video
    URLs with the headers to fetch them and every rendition, captions, dimensions, duration, engagement
    counts and the author's profile. Requires the Business plan.

    Args:
        video_id (str):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (RetrieveTikTokVideoDetailedXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokVideoDetailedResponse | RetrieveTikTokVideoDetailedResponse429 | RetrieveTikTokVideoDetailedResponse500]
    """

    kwargs = _get_kwargs(
        video_id=video_id,
        x_image_source=x_image_source,
        x_caption_source=x_caption_source,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    video_id: str,
    *,
    client: AuthenticatedClient,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokVideoDetailedXCaptionSource | Unset = UNSET,
) -> (
    RetrieveTikTokVideoDetailedResponse
    | RetrieveTikTokVideoDetailedResponse429
    | RetrieveTikTokVideoDetailedResponse500
    | None
):
    """Retrieve a TikTok video by its numeric video ID: description, hashtags, music, covers, the video
    URLs with the headers to fetch them and every rendition, captions, dimensions, duration, engagement
    counts and the author's profile. Requires the Business plan.

    Args:
        video_id (str):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (RetrieveTikTokVideoDetailedXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokVideoDetailedResponse | RetrieveTikTokVideoDetailedResponse429 | RetrieveTikTokVideoDetailedResponse500
    """

    return sync_detailed(
        video_id=video_id,
        client=client,
        x_image_source=x_image_source,
        x_caption_source=x_caption_source,
    ).parsed


async def asyncio_detailed(
    video_id: str,
    *,
    client: AuthenticatedClient,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokVideoDetailedXCaptionSource | Unset = UNSET,
) -> Response[
    RetrieveTikTokVideoDetailedResponse
    | RetrieveTikTokVideoDetailedResponse429
    | RetrieveTikTokVideoDetailedResponse500
]:
    """Retrieve a TikTok video by its numeric video ID: description, hashtags, music, covers, the video
    URLs with the headers to fetch them and every rendition, captions, dimensions, duration, engagement
    counts and the author's profile. Requires the Business plan.

    Args:
        video_id (str):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (RetrieveTikTokVideoDetailedXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokVideoDetailedResponse | RetrieveTikTokVideoDetailedResponse429 | RetrieveTikTokVideoDetailedResponse500]
    """

    kwargs = _get_kwargs(
        video_id=video_id,
        x_image_source=x_image_source,
        x_caption_source=x_caption_source,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    video_id: str,
    *,
    client: AuthenticatedClient,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokVideoDetailedXCaptionSource | Unset = UNSET,
) -> (
    RetrieveTikTokVideoDetailedResponse
    | RetrieveTikTokVideoDetailedResponse429
    | RetrieveTikTokVideoDetailedResponse500
    | None
):
    """Retrieve a TikTok video by its numeric video ID: description, hashtags, music, covers, the video
    URLs with the headers to fetch them and every rendition, captions, dimensions, duration, engagement
    counts and the author's profile. Requires the Business plan.

    Args:
        video_id (str):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (RetrieveTikTokVideoDetailedXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokVideoDetailedResponse | RetrieveTikTokVideoDetailedResponse429 | RetrieveTikTokVideoDetailedResponse500
    """

    return (
        await asyncio_detailed(
            video_id=video_id,
            client=client,
            x_image_source=x_image_source,
            x_caption_source=x_caption_source,
        )
    ).parsed
