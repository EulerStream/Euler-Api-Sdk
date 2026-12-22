from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_tik_tok_sound_response import RetrieveTikTokSoundResponse
from ...models.retrieve_tik_tok_sound_response_429 import RetrieveTikTokSoundResponse429
from ...models.retrieve_tik_tok_sound_response_500 import RetrieveTikTokSoundResponse500
from ...models.route_image_source import RouteImageSource
from ...types import UNSET, Response, Unset


def _get_kwargs(
    sound_id: str,
    *,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_image_source, Unset):
        headers["x-image-source"] = str(x_image_source)

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/sounds/{sound_id}".format(
            sound_id=quote(str(sound_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RetrieveTikTokSoundResponse | RetrieveTikTokSoundResponse429 | RetrieveTikTokSoundResponse500 | None:
    if response.status_code == 200:
        response_200 = RetrieveTikTokSoundResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveTikTokSoundResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveTikTokSoundResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RetrieveTikTokSoundResponse | RetrieveTikTokSoundResponse429 | RetrieveTikTokSoundResponse500]:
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
    x_image_source: RouteImageSource | Unset = UNSET,
) -> Response[RetrieveTikTokSoundResponse | RetrieveTikTokSoundResponse429 | RetrieveTikTokSoundResponse500]:
    """Retrieve a TikTok sound by its numeric sound ID: title, author, duration, covers, audio URL and how
    many videos use it.

    Args:
        sound_id (str):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokSoundResponse | RetrieveTikTokSoundResponse429 | RetrieveTikTokSoundResponse500]
    """

    kwargs = _get_kwargs(
        sound_id=sound_id,
        x_image_source=x_image_source,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sound_id: str,
    *,
    client: AuthenticatedClient,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> RetrieveTikTokSoundResponse | RetrieveTikTokSoundResponse429 | RetrieveTikTokSoundResponse500 | None:
    """Retrieve a TikTok sound by its numeric sound ID: title, author, duration, covers, audio URL and how
    many videos use it.

    Args:
        sound_id (str):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokSoundResponse | RetrieveTikTokSoundResponse429 | RetrieveTikTokSoundResponse500
    """

    return sync_detailed(
        sound_id=sound_id,
        client=client,
        x_image_source=x_image_source,
    ).parsed


async def asyncio_detailed(
    sound_id: str,
    *,
    client: AuthenticatedClient,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> Response[RetrieveTikTokSoundResponse | RetrieveTikTokSoundResponse429 | RetrieveTikTokSoundResponse500]:
    """Retrieve a TikTok sound by its numeric sound ID: title, author, duration, covers, audio URL and how
    many videos use it.

    Args:
        sound_id (str):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokSoundResponse | RetrieveTikTokSoundResponse429 | RetrieveTikTokSoundResponse500]
    """

    kwargs = _get_kwargs(
        sound_id=sound_id,
        x_image_source=x_image_source,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sound_id: str,
    *,
    client: AuthenticatedClient,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> RetrieveTikTokSoundResponse | RetrieveTikTokSoundResponse429 | RetrieveTikTokSoundResponse500 | None:
    """Retrieve a TikTok sound by its numeric sound ID: title, author, duration, covers, audio URL and how
    many videos use it.

    Args:
        sound_id (str):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokSoundResponse | RetrieveTikTokSoundResponse429 | RetrieveTikTokSoundResponse500
    """

    return (
        await asyncio_detailed(
            sound_id=sound_id,
            client=client,
            x_image_source=x_image_source,
        )
    ).parsed
