from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.route_image_source import RouteImageSource
from ...models.search_tik_tok_general_response import SearchTikTokGeneralResponse
from ...models.search_tik_tok_general_response_429 import SearchTikTokGeneralResponse429
from ...models.search_tik_tok_general_response_500 import SearchTikTokGeneralResponse500
from ...models.search_tik_tok_general_x_caption_source import SearchTikTokGeneralXCaptionSource
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    keyword: str,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: SearchTikTokGeneralXCaptionSource | Unset = UNSET,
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
        "url": "/tiktok/search/general",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> SearchTikTokGeneralResponse | SearchTikTokGeneralResponse429 | SearchTikTokGeneralResponse500 | None:
    if response.status_code == 200:
        response_200 = SearchTikTokGeneralResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = SearchTikTokGeneralResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = SearchTikTokGeneralResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[SearchTikTokGeneralResponse | SearchTikTokGeneralResponse429 | SearchTikTokGeneralResponse500]:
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
    x_caption_source: SearchTikTokGeneralXCaptionSource | Unset = UNSET,
) -> Response[SearchTikTokGeneralResponse | SearchTikTokGeneralResponse429 | SearchTikTokGeneralResponse500]:
    """Search TikTok across users and videos by keyword, as its Top tab does. Each result says what it is
    in `type`. Requires the Business plan.

    Args:
        keyword (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (SearchTikTokGeneralXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SearchTikTokGeneralResponse | SearchTikTokGeneralResponse429 | SearchTikTokGeneralResponse500]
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
    x_caption_source: SearchTikTokGeneralXCaptionSource | Unset = UNSET,
) -> SearchTikTokGeneralResponse | SearchTikTokGeneralResponse429 | SearchTikTokGeneralResponse500 | None:
    """Search TikTok across users and videos by keyword, as its Top tab does. Each result says what it is
    in `type`. Requires the Business plan.

    Args:
        keyword (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (SearchTikTokGeneralXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SearchTikTokGeneralResponse | SearchTikTokGeneralResponse429 | SearchTikTokGeneralResponse500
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
    x_caption_source: SearchTikTokGeneralXCaptionSource | Unset = UNSET,
) -> Response[SearchTikTokGeneralResponse | SearchTikTokGeneralResponse429 | SearchTikTokGeneralResponse500]:
    """Search TikTok across users and videos by keyword, as its Top tab does. Each result says what it is
    in `type`. Requires the Business plan.

    Args:
        keyword (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (SearchTikTokGeneralXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SearchTikTokGeneralResponse | SearchTikTokGeneralResponse429 | SearchTikTokGeneralResponse500]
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
    x_caption_source: SearchTikTokGeneralXCaptionSource | Unset = UNSET,
) -> SearchTikTokGeneralResponse | SearchTikTokGeneralResponse429 | SearchTikTokGeneralResponse500 | None:
    """Search TikTok across users and videos by keyword, as its Top tab does. Each result says what it is
    in `type`. Requires the Business plan.

    Args:
        keyword (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (SearchTikTokGeneralXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SearchTikTokGeneralResponse | SearchTikTokGeneralResponse429 | SearchTikTokGeneralResponse500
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
