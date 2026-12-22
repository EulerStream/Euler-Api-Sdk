from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_tik_tok_user_playlists_response import RetrieveTikTokUserPlaylistsResponse
from ...models.retrieve_tik_tok_user_playlists_response_429 import RetrieveTikTokUserPlaylistsResponse429
from ...models.retrieve_tik_tok_user_playlists_response_500 import RetrieveTikTokUserPlaylistsResponse500
from ...models.route_image_source import RouteImageSource
from ...types import UNSET, Response, Unset


def _get_kwargs(
    unique_id: str,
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
        "url": "/tiktok/users/{unique_id}/profile/playlists".format(
            unique_id=quote(str(unique_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    RetrieveTikTokUserPlaylistsResponse
    | RetrieveTikTokUserPlaylistsResponse429
    | RetrieveTikTokUserPlaylistsResponse500
    | None
):
    if response.status_code == 200:
        response_200 = RetrieveTikTokUserPlaylistsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveTikTokUserPlaylistsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveTikTokUserPlaylistsResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RetrieveTikTokUserPlaylistsResponse
    | RetrieveTikTokUserPlaylistsResponse429
    | RetrieveTikTokUserPlaylistsResponse500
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
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> Response[
    RetrieveTikTokUserPlaylistsResponse
    | RetrieveTikTokUserPlaylistsResponse429
    | RetrieveTikTokUserPlaylistsResponse500
]:
    """Retrieve the playlists on a TikTok user's profile by their unique ID (handle).

    Args:
        unique_id (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokUserPlaylistsResponse | RetrieveTikTokUserPlaylistsResponse429 | RetrieveTikTokUserPlaylistsResponse500]
    """

    kwargs = _get_kwargs(
        unique_id=unique_id,
        page=page,
        x_image_source=x_image_source,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    unique_id: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> (
    RetrieveTikTokUserPlaylistsResponse
    | RetrieveTikTokUserPlaylistsResponse429
    | RetrieveTikTokUserPlaylistsResponse500
    | None
):
    """Retrieve the playlists on a TikTok user's profile by their unique ID (handle).

    Args:
        unique_id (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokUserPlaylistsResponse | RetrieveTikTokUserPlaylistsResponse429 | RetrieveTikTokUserPlaylistsResponse500
    """

    return sync_detailed(
        unique_id=unique_id,
        client=client,
        page=page,
        x_image_source=x_image_source,
    ).parsed


async def asyncio_detailed(
    unique_id: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> Response[
    RetrieveTikTokUserPlaylistsResponse
    | RetrieveTikTokUserPlaylistsResponse429
    | RetrieveTikTokUserPlaylistsResponse500
]:
    """Retrieve the playlists on a TikTok user's profile by their unique ID (handle).

    Args:
        unique_id (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokUserPlaylistsResponse | RetrieveTikTokUserPlaylistsResponse429 | RetrieveTikTokUserPlaylistsResponse500]
    """

    kwargs = _get_kwargs(
        unique_id=unique_id,
        page=page,
        x_image_source=x_image_source,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    unique_id: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = 0,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> (
    RetrieveTikTokUserPlaylistsResponse
    | RetrieveTikTokUserPlaylistsResponse429
    | RetrieveTikTokUserPlaylistsResponse500
    | None
):
    """Retrieve the playlists on a TikTok user's profile by their unique ID (handle).

    Args:
        unique_id (str):
        page (int | Unset):  Default: 0.
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokUserPlaylistsResponse | RetrieveTikTokUserPlaylistsResponse429 | RetrieveTikTokUserPlaylistsResponse500
    """

    return (
        await asyncio_detailed(
            unique_id=unique_id,
            client=client,
            page=page,
            x_image_source=x_image_source,
        )
    ).parsed
