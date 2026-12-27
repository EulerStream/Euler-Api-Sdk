from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_tik_tok_sound_videos_response import RetrieveTikTokSoundVideosResponse
from ...models.retrieve_tik_tok_sound_videos_response_429 import RetrieveTikTokSoundVideosResponse429
from ...models.retrieve_tik_tok_sound_videos_response_500 import RetrieveTikTokSoundVideosResponse500
from ...models.retrieve_tik_tok_sound_videos_x_caption_source import RetrieveTikTokSoundVideosXCaptionSource
from ...models.route_image_source import RouteImageSource
from ...types import UNSET, Response, Unset


def _get_kwargs(
    sound_id: str,
    *,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokSoundVideosXCaptionSource | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_image_source, Unset):
        headers["x-image-source"] = str(x_image_source)

    if not isinstance(x_caption_source, Unset):
        headers["x-caption-source"] = str(x_caption_source)

    params: dict[str, Any] = {}

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/sounds/{sound_id}/videos".format(
            sound_id=quote(str(sound_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    RetrieveTikTokSoundVideosResponse
    | RetrieveTikTokSoundVideosResponse429
    | RetrieveTikTokSoundVideosResponse500
    | None
):
    if response.status_code == 200:
        response_200 = RetrieveTikTokSoundVideosResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveTikTokSoundVideosResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveTikTokSoundVideosResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RetrieveTikTokSoundVideosResponse | RetrieveTikTokSoundVideosResponse429 | RetrieveTikTokSoundVideosResponse500
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    sound_id: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokSoundVideosXCaptionSource | Unset = UNSET,
) -> Response[
    RetrieveTikTokSoundVideosResponse | RetrieveTikTokSoundVideosResponse429 | RetrieveTikTokSoundVideosResponse500
]:
    """Retrieve the videos that use a TikTok sound, by its numeric sound ID. The first page is open to any
    API key; later pages require the Business plan.

    Args:
        sound_id (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (RetrieveTikTokSoundVideosXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokSoundVideosResponse | RetrieveTikTokSoundVideosResponse429 | RetrieveTikTokSoundVideosResponse500]
    """

    kwargs = _get_kwargs(
        sound_id=sound_id,
        page=page,
        x_image_source=x_image_source,
        x_caption_source=x_caption_source,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sound_id: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokSoundVideosXCaptionSource | Unset = UNSET,
) -> (
    RetrieveTikTokSoundVideosResponse
    | RetrieveTikTokSoundVideosResponse429
    | RetrieveTikTokSoundVideosResponse500
    | None
):
    """Retrieve the videos that use a TikTok sound, by its numeric sound ID. The first page is open to any
    API key; later pages require the Business plan.

    Args:
        sound_id (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (RetrieveTikTokSoundVideosXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokSoundVideosResponse | RetrieveTikTokSoundVideosResponse429 | RetrieveTikTokSoundVideosResponse500
    """

    return sync_detailed(
        sound_id=sound_id,
        client=client,
        page=page,
        x_image_source=x_image_source,
        x_caption_source=x_caption_source,
    ).parsed


async def asyncio_detailed(
    sound_id: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokSoundVideosXCaptionSource | Unset = UNSET,
) -> Response[
    RetrieveTikTokSoundVideosResponse | RetrieveTikTokSoundVideosResponse429 | RetrieveTikTokSoundVideosResponse500
]:
    """Retrieve the videos that use a TikTok sound, by its numeric sound ID. The first page is open to any
    API key; later pages require the Business plan.

    Args:
        sound_id (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (RetrieveTikTokSoundVideosXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokSoundVideosResponse | RetrieveTikTokSoundVideosResponse429 | RetrieveTikTokSoundVideosResponse500]
    """

    kwargs = _get_kwargs(
        sound_id=sound_id,
        page=page,
        x_image_source=x_image_source,
        x_caption_source=x_caption_source,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sound_id: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokSoundVideosXCaptionSource | Unset = UNSET,
) -> (
    RetrieveTikTokSoundVideosResponse
    | RetrieveTikTokSoundVideosResponse429
    | RetrieveTikTokSoundVideosResponse500
    | None
):
    """Retrieve the videos that use a TikTok sound, by its numeric sound ID. The first page is open to any
    API key; later pages require the Business plan.

    Args:
        sound_id (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (RetrieveTikTokSoundVideosXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokSoundVideosResponse | RetrieveTikTokSoundVideosResponse429 | RetrieveTikTokSoundVideosResponse500
    """

    return (
        await asyncio_detailed(
            sound_id=sound_id,
            client=client,
            page=page,
            x_image_source=x_image_source,
            x_caption_source=x_caption_source,
        )
    ).parsed
