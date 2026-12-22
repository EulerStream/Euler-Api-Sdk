from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_tik_tok_user_stories_response import RetrieveTikTokUserStoriesResponse
from ...models.retrieve_tik_tok_user_stories_response_429 import RetrieveTikTokUserStoriesResponse429
from ...models.retrieve_tik_tok_user_stories_response_500 import RetrieveTikTokUserStoriesResponse500
from ...models.retrieve_tik_tok_user_stories_x_caption_source import RetrieveTikTokUserStoriesXCaptionSource
from ...models.route_image_source import RouteImageSource
from ...types import UNSET, Response, Unset


def _get_kwargs(
    unique_id: str,
    *,
    cursor: str | Unset = UNSET,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokUserStoriesXCaptionSource | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_image_source, Unset):
        headers["x-image-source"] = str(x_image_source)

    if not isinstance(x_caption_source, Unset):
        headers["x-caption-source"] = str(x_caption_source)

    params: dict[str, Any] = {}

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/users/{unique_id}/profile/stories".format(
            unique_id=quote(str(unique_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    RetrieveTikTokUserStoriesResponse
    | RetrieveTikTokUserStoriesResponse429
    | RetrieveTikTokUserStoriesResponse500
    | None
):
    if response.status_code == 200:
        response_200 = RetrieveTikTokUserStoriesResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveTikTokUserStoriesResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveTikTokUserStoriesResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RetrieveTikTokUserStoriesResponse | RetrieveTikTokUserStoriesResponse429 | RetrieveTikTokUserStoriesResponse500
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    unique_id: str,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokUserStoriesXCaptionSource | Unset = UNSET,
) -> Response[
    RetrieveTikTokUserStoriesResponse | RetrieveTikTokUserStoriesResponse429 | RetrieveTikTokUserStoriesResponse500
]:
    """Retrieve a TikTok user's current stories by their unique ID (handle). Each story is a video with
    `story_expires_at` set. Omit `cursor` for the first page; while `has_more` is true, pass the
    returned `cursor` back for the next. The first page is open to any API key; later pages require the
    Business plan.

    Args:
        unique_id (str):
        cursor (str | Unset):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (RetrieveTikTokUserStoriesXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokUserStoriesResponse | RetrieveTikTokUserStoriesResponse429 | RetrieveTikTokUserStoriesResponse500]
    """

    kwargs = _get_kwargs(
        unique_id=unique_id,
        cursor=cursor,
        x_image_source=x_image_source,
        x_caption_source=x_caption_source,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    unique_id: str,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokUserStoriesXCaptionSource | Unset = UNSET,
) -> (
    RetrieveTikTokUserStoriesResponse
    | RetrieveTikTokUserStoriesResponse429
    | RetrieveTikTokUserStoriesResponse500
    | None
):
    """Retrieve a TikTok user's current stories by their unique ID (handle). Each story is a video with
    `story_expires_at` set. Omit `cursor` for the first page; while `has_more` is true, pass the
    returned `cursor` back for the next. The first page is open to any API key; later pages require the
    Business plan.

    Args:
        unique_id (str):
        cursor (str | Unset):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (RetrieveTikTokUserStoriesXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokUserStoriesResponse | RetrieveTikTokUserStoriesResponse429 | RetrieveTikTokUserStoriesResponse500
    """

    return sync_detailed(
        unique_id=unique_id,
        client=client,
        cursor=cursor,
        x_image_source=x_image_source,
        x_caption_source=x_caption_source,
    ).parsed


async def asyncio_detailed(
    unique_id: str,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokUserStoriesXCaptionSource | Unset = UNSET,
) -> Response[
    RetrieveTikTokUserStoriesResponse | RetrieveTikTokUserStoriesResponse429 | RetrieveTikTokUserStoriesResponse500
]:
    """Retrieve a TikTok user's current stories by their unique ID (handle). Each story is a video with
    `story_expires_at` set. Omit `cursor` for the first page; while `has_more` is true, pass the
    returned `cursor` back for the next. The first page is open to any API key; later pages require the
    Business plan.

    Args:
        unique_id (str):
        cursor (str | Unset):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (RetrieveTikTokUserStoriesXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokUserStoriesResponse | RetrieveTikTokUserStoriesResponse429 | RetrieveTikTokUserStoriesResponse500]
    """

    kwargs = _get_kwargs(
        unique_id=unique_id,
        cursor=cursor,
        x_image_source=x_image_source,
        x_caption_source=x_caption_source,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    unique_id: str,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    x_image_source: RouteImageSource | Unset = UNSET,
    x_caption_source: RetrieveTikTokUserStoriesXCaptionSource | Unset = UNSET,
) -> (
    RetrieveTikTokUserStoriesResponse
    | RetrieveTikTokUserStoriesResponse429
    | RetrieveTikTokUserStoriesResponse500
    | None
):
    """Retrieve a TikTok user's current stories by their unique ID (handle). Each story is a video with
    `story_expires_at` set. Omit `cursor` for the first page; while `has_more` is true, pass the
    returned `cursor` back for the next. The first page is open to any API key; later pages require the
    Business plan.

    Args:
        unique_id (str):
        cursor (str | Unset):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.
        x_caption_source (RetrieveTikTokUserStoriesXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokUserStoriesResponse | RetrieveTikTokUserStoriesResponse429 | RetrieveTikTokUserStoriesResponse500
    """

    return (
        await asyncio_detailed(
            unique_id=unique_id,
            client=client,
            cursor=cursor,
            x_image_source=x_image_source,
            x_caption_source=x_caption_source,
        )
    ).parsed
