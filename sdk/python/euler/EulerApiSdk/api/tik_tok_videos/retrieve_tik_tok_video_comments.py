from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_tik_tok_video_comments_response import RetrieveTikTokVideoCommentsResponse
from ...models.retrieve_tik_tok_video_comments_response_429 import RetrieveTikTokVideoCommentsResponse429
from ...models.retrieve_tik_tok_video_comments_response_500 import RetrieveTikTokVideoCommentsResponse500
from ...models.route_image_source import RouteImageSource
from ...types import UNSET, Response, Unset


def _get_kwargs(
    video_id: str,
    *,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_image_source, Unset):
        headers["x-image-source"] = str(x_image_source)

    params: dict[str, Any] = {}

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/videos/{video_id}/comments".format(
            video_id=quote(str(video_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    RetrieveTikTokVideoCommentsResponse
    | RetrieveTikTokVideoCommentsResponse429
    | RetrieveTikTokVideoCommentsResponse500
    | None
):
    if response.status_code == 200:
        response_200 = RetrieveTikTokVideoCommentsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveTikTokVideoCommentsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveTikTokVideoCommentsResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RetrieveTikTokVideoCommentsResponse
    | RetrieveTikTokVideoCommentsResponse429
    | RetrieveTikTokVideoCommentsResponse500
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
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> Response[
    RetrieveTikTokVideoCommentsResponse
    | RetrieveTikTokVideoCommentsResponse429
    | RetrieveTikTokVideoCommentsResponse500
]:
    """Retrieve the comments on a TikTok video by its numeric video ID, in TikTok's own order. The first
    page is open to any API key; later pages require the Business plan.

    Args:
        video_id (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokVideoCommentsResponse | RetrieveTikTokVideoCommentsResponse429 | RetrieveTikTokVideoCommentsResponse500]
    """

    kwargs = _get_kwargs(
        video_id=video_id,
        page=page,
        x_image_source=x_image_source,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    video_id: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> (
    RetrieveTikTokVideoCommentsResponse
    | RetrieveTikTokVideoCommentsResponse429
    | RetrieveTikTokVideoCommentsResponse500
    | None
):
    """Retrieve the comments on a TikTok video by its numeric video ID, in TikTok's own order. The first
    page is open to any API key; later pages require the Business plan.

    Args:
        video_id (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokVideoCommentsResponse | RetrieveTikTokVideoCommentsResponse429 | RetrieveTikTokVideoCommentsResponse500
    """

    return sync_detailed(
        video_id=video_id,
        client=client,
        page=page,
        x_image_source=x_image_source,
    ).parsed


async def asyncio_detailed(
    video_id: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> Response[
    RetrieveTikTokVideoCommentsResponse
    | RetrieveTikTokVideoCommentsResponse429
    | RetrieveTikTokVideoCommentsResponse500
]:
    """Retrieve the comments on a TikTok video by its numeric video ID, in TikTok's own order. The first
    page is open to any API key; later pages require the Business plan.

    Args:
        video_id (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokVideoCommentsResponse | RetrieveTikTokVideoCommentsResponse429 | RetrieveTikTokVideoCommentsResponse500]
    """

    kwargs = _get_kwargs(
        video_id=video_id,
        page=page,
        x_image_source=x_image_source,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    video_id: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> (
    RetrieveTikTokVideoCommentsResponse
    | RetrieveTikTokVideoCommentsResponse429
    | RetrieveTikTokVideoCommentsResponse500
    | None
):
    """Retrieve the comments on a TikTok video by its numeric video ID, in TikTok's own order. The first
    page is open to any API key; later pages require the Business plan.

    Args:
        video_id (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokVideoCommentsResponse | RetrieveTikTokVideoCommentsResponse429 | RetrieveTikTokVideoCommentsResponse500
    """

    return (
        await asyncio_detailed(
            video_id=video_id,
            client=client,
            page=page,
            x_image_source=x_image_source,
        )
    ).parsed
