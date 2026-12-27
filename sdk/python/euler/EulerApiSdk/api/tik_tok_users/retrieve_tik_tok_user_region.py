from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_tik_tok_user_region_response import RetrieveTikTokUserRegionResponse
from ...models.retrieve_tik_tok_user_region_response_429 import RetrieveTikTokUserRegionResponse429
from ...models.retrieve_tik_tok_user_region_response_500 import RetrieveTikTokUserRegionResponse500
from ...types import Response


def _get_kwargs(
    unique_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/users/{unique_id}/profile/region".format(
            unique_id=quote(str(unique_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    RetrieveTikTokUserRegionResponse | RetrieveTikTokUserRegionResponse429 | RetrieveTikTokUserRegionResponse500 | None
):
    if response.status_code == 200:
        response_200 = RetrieveTikTokUserRegionResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveTikTokUserRegionResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveTikTokUserRegionResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RetrieveTikTokUserRegionResponse | RetrieveTikTokUserRegionResponse429 | RetrieveTikTokUserRegionResponse500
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
) -> Response[
    RetrieveTikTokUserRegionResponse | RetrieveTikTokUserRegionResponse429 | RetrieveTikTokUserRegionResponse500
]:
    """Find a TikTok user's region by their unique ID (handle). A user with public posts is answered with
    the country most of their latest posts were created in, which is where they post from and not
    necessarily where they signed up. A user without public posts, or with a private account, is
    answered with a region group instead: `US`, `EU` or `ROW` (rest of world). Requires the Business
    Premium Routes add-on.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokUserRegionResponse | RetrieveTikTokUserRegionResponse429 | RetrieveTikTokUserRegionResponse500]
    """

    kwargs = _get_kwargs(
        unique_id=unique_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    unique_id: str,
    *,
    client: AuthenticatedClient,
) -> (
    RetrieveTikTokUserRegionResponse | RetrieveTikTokUserRegionResponse429 | RetrieveTikTokUserRegionResponse500 | None
):
    """Find a TikTok user's region by their unique ID (handle). A user with public posts is answered with
    the country most of their latest posts were created in, which is where they post from and not
    necessarily where they signed up. A user without public posts, or with a private account, is
    answered with a region group instead: `US`, `EU` or `ROW` (rest of world). Requires the Business
    Premium Routes add-on.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokUserRegionResponse | RetrieveTikTokUserRegionResponse429 | RetrieveTikTokUserRegionResponse500
    """

    return sync_detailed(
        unique_id=unique_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    unique_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    RetrieveTikTokUserRegionResponse | RetrieveTikTokUserRegionResponse429 | RetrieveTikTokUserRegionResponse500
]:
    """Find a TikTok user's region by their unique ID (handle). A user with public posts is answered with
    the country most of their latest posts were created in, which is where they post from and not
    necessarily where they signed up. A user without public posts, or with a private account, is
    answered with a region group instead: `US`, `EU` or `ROW` (rest of world). Requires the Business
    Premium Routes add-on.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokUserRegionResponse | RetrieveTikTokUserRegionResponse429 | RetrieveTikTokUserRegionResponse500]
    """

    kwargs = _get_kwargs(
        unique_id=unique_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    unique_id: str,
    *,
    client: AuthenticatedClient,
) -> (
    RetrieveTikTokUserRegionResponse | RetrieveTikTokUserRegionResponse429 | RetrieveTikTokUserRegionResponse500 | None
):
    """Find a TikTok user's region by their unique ID (handle). A user with public posts is answered with
    the country most of their latest posts were created in, which is where they post from and not
    necessarily where they signed up. A user without public posts, or with a private account, is
    answered with a region group instead: `US`, `EU` or `ROW` (rest of world). Requires the Business
    Premium Routes add-on.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokUserRegionResponse | RetrieveTikTokUserRegionResponse429 | RetrieveTikTokUserRegionResponse500
    """

    return (
        await asyncio_detailed(
            unique_id=unique_id,
            client=client,
        )
    ).parsed
