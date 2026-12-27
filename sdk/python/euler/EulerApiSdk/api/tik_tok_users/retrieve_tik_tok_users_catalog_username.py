from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_tik_tok_users_catalog_username_response import RetrieveTikTokUsersCatalogUsernameResponse
from ...models.retrieve_tik_tok_users_catalog_username_response_429 import RetrieveTikTokUsersCatalogUsernameResponse429
from ...models.retrieve_tik_tok_users_catalog_username_response_500 import RetrieveTikTokUsersCatalogUsernameResponse500
from ...types import Response


def _get_kwargs(
    unique_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/users/catalog/usernames/{unique_id}".format(
            unique_id=quote(str(unique_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    RetrieveTikTokUsersCatalogUsernameResponse
    | RetrieveTikTokUsersCatalogUsernameResponse429
    | RetrieveTikTokUsersCatalogUsernameResponse500
    | None
):
    if response.status_code == 200:
        response_200 = RetrieveTikTokUsersCatalogUsernameResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveTikTokUsersCatalogUsernameResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveTikTokUsersCatalogUsernameResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RetrieveTikTokUsersCatalogUsernameResponse
    | RetrieveTikTokUsersCatalogUsernameResponse429
    | RetrieveTikTokUsersCatalogUsernameResponse500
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
    RetrieveTikTokUsersCatalogUsernameResponse
    | RetrieveTikTokUsersCatalogUsernameResponse429
    | RetrieveTikTokUsersCatalogUsernameResponse500
]:
    """Look a handle (unique_id) up in the TikTok users catalog: the user who most recently held it, from
    any record our pipelines have stored, however old.

    The handle is matched exactly after normalization (a leading @ and letter case are ignored). A
    handle the catalog has never seen answers 404; use the live user routes to resolve it from TikTok.

    This is a special route, it does NOT fetch data live, and therefore does not count to your
    hourly/daily rate limits.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokUsersCatalogUsernameResponse | RetrieveTikTokUsersCatalogUsernameResponse429 | RetrieveTikTokUsersCatalogUsernameResponse500]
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
    RetrieveTikTokUsersCatalogUsernameResponse
    | RetrieveTikTokUsersCatalogUsernameResponse429
    | RetrieveTikTokUsersCatalogUsernameResponse500
    | None
):
    """Look a handle (unique_id) up in the TikTok users catalog: the user who most recently held it, from
    any record our pipelines have stored, however old.

    The handle is matched exactly after normalization (a leading @ and letter case are ignored). A
    handle the catalog has never seen answers 404; use the live user routes to resolve it from TikTok.

    This is a special route, it does NOT fetch data live, and therefore does not count to your
    hourly/daily rate limits.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokUsersCatalogUsernameResponse | RetrieveTikTokUsersCatalogUsernameResponse429 | RetrieveTikTokUsersCatalogUsernameResponse500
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
    RetrieveTikTokUsersCatalogUsernameResponse
    | RetrieveTikTokUsersCatalogUsernameResponse429
    | RetrieveTikTokUsersCatalogUsernameResponse500
]:
    """Look a handle (unique_id) up in the TikTok users catalog: the user who most recently held it, from
    any record our pipelines have stored, however old.

    The handle is matched exactly after normalization (a leading @ and letter case are ignored). A
    handle the catalog has never seen answers 404; use the live user routes to resolve it from TikTok.

    This is a special route, it does NOT fetch data live, and therefore does not count to your
    hourly/daily rate limits.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokUsersCatalogUsernameResponse | RetrieveTikTokUsersCatalogUsernameResponse429 | RetrieveTikTokUsersCatalogUsernameResponse500]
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
    RetrieveTikTokUsersCatalogUsernameResponse
    | RetrieveTikTokUsersCatalogUsernameResponse429
    | RetrieveTikTokUsersCatalogUsernameResponse500
    | None
):
    """Look a handle (unique_id) up in the TikTok users catalog: the user who most recently held it, from
    any record our pipelines have stored, however old.

    The handle is matched exactly after normalization (a leading @ and letter case are ignored). A
    handle the catalog has never seen answers 404; use the live user routes to resolve it from TikTok.

    This is a special route, it does NOT fetch data live, and therefore does not count to your
    hourly/daily rate limits.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokUsersCatalogUsernameResponse | RetrieveTikTokUsersCatalogUsernameResponse429 | RetrieveTikTokUsersCatalogUsernameResponse500
    """

    return (
        await asyncio_detailed(
            unique_id=unique_id,
            client=client,
        )
    ).parsed
