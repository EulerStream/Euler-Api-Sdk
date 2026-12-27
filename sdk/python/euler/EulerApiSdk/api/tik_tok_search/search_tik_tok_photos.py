from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.route_image_source import RouteImageSource
from ...models.search_tik_tok_photos_response import SearchTikTokPhotosResponse
from ...models.search_tik_tok_photos_response_429 import SearchTikTokPhotosResponse429
from ...models.search_tik_tok_photos_response_500 import SearchTikTokPhotosResponse500
from ...models.search_tik_tok_photos_x_caption_source import SearchTikTokPhotosXCaptionSource
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    keyword: str,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: SearchTikTokPhotosXCaptionSource | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_image_source, Unset):
        headers["x-image-source"] = str(x_image_source)

    if not isinstance(x_caption_source, Unset):
        headers["x-caption-source"] = str(x_caption_source)

    params: dict[str, Any] = {}

    params["keyword"] = keyword

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/search/photos",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> SearchTikTokPhotosResponse | SearchTikTokPhotosResponse429 | SearchTikTokPhotosResponse500 | None:
    if response.status_code == 200:
        response_200 = SearchTikTokPhotosResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = SearchTikTokPhotosResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = SearchTikTokPhotosResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[SearchTikTokPhotosResponse | SearchTikTokPhotosResponse429 | SearchTikTokPhotosResponse500]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    keyword: str,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: SearchTikTokPhotosXCaptionSource | Unset = UNSET,
) -> Response[SearchTikTokPhotosResponse | SearchTikTokPhotosResponse429 | SearchTikTokPhotosResponse500]:
    """Search TikTok for photo posts by keyword. Each result is a video with `image_post` set. Requires the
    Business plan.

    Args:
        keyword (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (SearchTikTokPhotosXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SearchTikTokPhotosResponse | SearchTikTokPhotosResponse429 | SearchTikTokPhotosResponse500]
    """

    kwargs = _get_kwargs(
        keyword=keyword,
        page=page,
        x_image_source=x_image_source,
        x_caption_source=x_caption_source,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    keyword: str,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: SearchTikTokPhotosXCaptionSource | Unset = UNSET,
) -> SearchTikTokPhotosResponse | SearchTikTokPhotosResponse429 | SearchTikTokPhotosResponse500 | None:
    """Search TikTok for photo posts by keyword. Each result is a video with `image_post` set. Requires the
    Business plan.

    Args:
        keyword (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (SearchTikTokPhotosXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SearchTikTokPhotosResponse | SearchTikTokPhotosResponse429 | SearchTikTokPhotosResponse500
    """

    return sync_detailed(
        client=client,
        keyword=keyword,
        page=page,
        x_image_source=x_image_source,
        x_caption_source=x_caption_source,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    keyword: str,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: SearchTikTokPhotosXCaptionSource | Unset = UNSET,
) -> Response[SearchTikTokPhotosResponse | SearchTikTokPhotosResponse429 | SearchTikTokPhotosResponse500]:
    """Search TikTok for photo posts by keyword. Each result is a video with `image_post` set. Requires the
    Business plan.

    Args:
        keyword (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (SearchTikTokPhotosXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SearchTikTokPhotosResponse | SearchTikTokPhotosResponse429 | SearchTikTokPhotosResponse500]
    """

    kwargs = _get_kwargs(
        keyword=keyword,
        page=page,
        x_image_source=x_image_source,
        x_caption_source=x_caption_source,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    keyword: str,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: SearchTikTokPhotosXCaptionSource | Unset = UNSET,
) -> SearchTikTokPhotosResponse | SearchTikTokPhotosResponse429 | SearchTikTokPhotosResponse500 | None:
    """Search TikTok for photo posts by keyword. Each result is a video with `image_post` set. Requires the
    Business plan.

    Args:
        keyword (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (SearchTikTokPhotosXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SearchTikTokPhotosResponse | SearchTikTokPhotosResponse429 | SearchTikTokPhotosResponse500
    """

    return (
        await asyncio_detailed(
            client=client,
            keyword=keyword,
            page=page,
            x_image_source=x_image_source,
            x_caption_source=x_caption_source,
        )
    ).parsed
