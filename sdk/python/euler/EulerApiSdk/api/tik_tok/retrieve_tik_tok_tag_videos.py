from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_tik_tok_tag_videos_response import RetrieveTikTokTagVideosResponse
from ...models.retrieve_tik_tok_tag_videos_response_429 import RetrieveTikTokTagVideosResponse429
from ...models.retrieve_tik_tok_tag_videos_response_500 import RetrieveTikTokTagVideosResponse500
from ...models.retrieve_tik_tok_tag_videos_x_caption_source import RetrieveTikTokTagVideosXCaptionSource
from ...models.route_image_source import RouteImageSource
from ...types import UNSET, Response, Unset


def _get_kwargs(
    hashtag: str,
    *,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokTagVideosXCaptionSource | Unset = UNSET,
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
        "url": "/tiktok/tags/{hashtag}/videos".format(
            hashtag=quote(str(hashtag), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RetrieveTikTokTagVideosResponse | RetrieveTikTokTagVideosResponse429 | RetrieveTikTokTagVideosResponse500 | None:
    if response.status_code == 200:
        response_200 = RetrieveTikTokTagVideosResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveTikTokTagVideosResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveTikTokTagVideosResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RetrieveTikTokTagVideosResponse | RetrieveTikTokTagVideosResponse429 | RetrieveTikTokTagVideosResponse500
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    hashtag: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokTagVideosXCaptionSource | Unset = UNSET,
) -> Response[
    RetrieveTikTokTagVideosResponse | RetrieveTikTokTagVideosResponse429 | RetrieveTikTokTagVideosResponse500
]:
    """Retrieve the videos under a TikTok hashtag, by the hashtag's name. The first page is open to any API
    key; later pages require the Business plan.

    Args:
        hashtag (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (RetrieveTikTokTagVideosXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokTagVideosResponse | RetrieveTikTokTagVideosResponse429 | RetrieveTikTokTagVideosResponse500]
    """

    kwargs = _get_kwargs(
        hashtag=hashtag,
        page=page,
        x_image_source=x_image_source,
        x_caption_source=x_caption_source,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    hashtag: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokTagVideosXCaptionSource | Unset = UNSET,
) -> RetrieveTikTokTagVideosResponse | RetrieveTikTokTagVideosResponse429 | RetrieveTikTokTagVideosResponse500 | None:
    """Retrieve the videos under a TikTok hashtag, by the hashtag's name. The first page is open to any API
    key; later pages require the Business plan.

    Args:
        hashtag (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (RetrieveTikTokTagVideosXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokTagVideosResponse | RetrieveTikTokTagVideosResponse429 | RetrieveTikTokTagVideosResponse500
    """

    return sync_detailed(
        hashtag=hashtag,
        client=client,
        page=page,
        x_image_source=x_image_source,
        x_caption_source=x_caption_source,
    ).parsed


async def asyncio_detailed(
    hashtag: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokTagVideosXCaptionSource | Unset = UNSET,
) -> Response[
    RetrieveTikTokTagVideosResponse | RetrieveTikTokTagVideosResponse429 | RetrieveTikTokTagVideosResponse500
]:
    """Retrieve the videos under a TikTok hashtag, by the hashtag's name. The first page is open to any API
    key; later pages require the Business plan.

    Args:
        hashtag (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (RetrieveTikTokTagVideosXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokTagVideosResponse | RetrieveTikTokTagVideosResponse429 | RetrieveTikTokTagVideosResponse500]
    """

    kwargs = _get_kwargs(
        hashtag=hashtag,
        page=page,
        x_image_source=x_image_source,
        x_caption_source=x_caption_source,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    hashtag: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokTagVideosXCaptionSource | Unset = UNSET,
) -> RetrieveTikTokTagVideosResponse | RetrieveTikTokTagVideosResponse429 | RetrieveTikTokTagVideosResponse500 | None:
    """Retrieve the videos under a TikTok hashtag, by the hashtag's name. The first page is open to any API
    key; later pages require the Business plan.

    Args:
        hashtag (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (RetrieveTikTokTagVideosXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokTagVideosResponse | RetrieveTikTokTagVideosResponse429 | RetrieveTikTokTagVideosResponse500
    """

    return (
        await asyncio_detailed(
            hashtag=hashtag,
            client=client,
            page=page,
            x_image_source=x_image_source,
            x_caption_source=x_caption_source,
        )
    ).parsed
