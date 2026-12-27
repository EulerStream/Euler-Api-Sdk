from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_tik_tok_users_catalog_numeric_id_response import RetrieveTikTokUsersCatalogNumericIdResponse
from ...models.retrieve_tik_tok_users_catalog_numeric_id_response_429 import (
    RetrieveTikTokUsersCatalogNumericIdResponse429,
)
from ...models.retrieve_tik_tok_users_catalog_numeric_id_response_500 import (
    RetrieveTikTokUsersCatalogNumericIdResponse500,
)
from ...types import Response


def _get_kwargs(
    numeric_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/users/catalog/numeric_ids/{numeric_id}".format(
            numeric_id=quote(str(numeric_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    RetrieveTikTokUsersCatalogNumericIdResponse
    | RetrieveTikTokUsersCatalogNumericIdResponse429
    | RetrieveTikTokUsersCatalogNumericIdResponse500
    | None
):
    if response.status_code == 200:
        response_200 = RetrieveTikTokUsersCatalogNumericIdResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveTikTokUsersCatalogNumericIdResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveTikTokUsersCatalogNumericIdResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RetrieveTikTokUsersCatalogNumericIdResponse
    | RetrieveTikTokUsersCatalogNumericIdResponse429
    | RetrieveTikTokUsersCatalogNumericIdResponse500
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    numeric_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    RetrieveTikTokUsersCatalogNumericIdResponse
    | RetrieveTikTokUsersCatalogNumericIdResponse429
    | RetrieveTikTokUsersCatalogNumericIdResponse500
]:
    """Look a numeric TikTok user ID up in the TikTok users catalog, from any record our pipelines have
    stored, however old.

    An ID the catalog has never seen answers 404; use the live user routes to resolve it from TikTok.

    This is a special route, it does NOT fetch data live, and therefore does not count to your
    hourly/daily rate limits.

    Args:
        numeric_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokUsersCatalogNumericIdResponse | RetrieveTikTokUsersCatalogNumericIdResponse429 | RetrieveTikTokUsersCatalogNumericIdResponse500]
    """

    kwargs = _get_kwargs(
        numeric_id=numeric_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    numeric_id: str,
    *,
    client: AuthenticatedClient,
) -> (
    RetrieveTikTokUsersCatalogNumericIdResponse
    | RetrieveTikTokUsersCatalogNumericIdResponse429
    | RetrieveTikTokUsersCatalogNumericIdResponse500
    | None
):
    """Look a numeric TikTok user ID up in the TikTok users catalog, from any record our pipelines have
    stored, however old.

    An ID the catalog has never seen answers 404; use the live user routes to resolve it from TikTok.

    This is a special route, it does NOT fetch data live, and therefore does not count to your
    hourly/daily rate limits.

    Args:
        numeric_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokUsersCatalogNumericIdResponse | RetrieveTikTokUsersCatalogNumericIdResponse429 | RetrieveTikTokUsersCatalogNumericIdResponse500
    """

    return sync_detailed(
        numeric_id=numeric_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    numeric_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    RetrieveTikTokUsersCatalogNumericIdResponse
    | RetrieveTikTokUsersCatalogNumericIdResponse429
    | RetrieveTikTokUsersCatalogNumericIdResponse500
]:
    """Look a numeric TikTok user ID up in the TikTok users catalog, from any record our pipelines have
    stored, however old.

    An ID the catalog has never seen answers 404; use the live user routes to resolve it from TikTok.

    This is a special route, it does NOT fetch data live, and therefore does not count to your
    hourly/daily rate limits.

    Args:
        numeric_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokUsersCatalogNumericIdResponse | RetrieveTikTokUsersCatalogNumericIdResponse429 | RetrieveTikTokUsersCatalogNumericIdResponse500]
    """

    kwargs = _get_kwargs(
        numeric_id=numeric_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    numeric_id: str,
    *,
    client: AuthenticatedClient,
) -> (
    RetrieveTikTokUsersCatalogNumericIdResponse
    | RetrieveTikTokUsersCatalogNumericIdResponse429
    | RetrieveTikTokUsersCatalogNumericIdResponse500
    | None
):
    """Look a numeric TikTok user ID up in the TikTok users catalog, from any record our pipelines have
    stored, however old.

    An ID the catalog has never seen answers 404; use the live user routes to resolve it from TikTok.

    This is a special route, it does NOT fetch data live, and therefore does not count to your
    hourly/daily rate limits.

    Args:
        numeric_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokUsersCatalogNumericIdResponse | RetrieveTikTokUsersCatalogNumericIdResponse429 | RetrieveTikTokUsersCatalogNumericIdResponse500
    """

    return (
        await asyncio_detailed(
            numeric_id=numeric_id,
            client=client,
        )
    ).parsed
