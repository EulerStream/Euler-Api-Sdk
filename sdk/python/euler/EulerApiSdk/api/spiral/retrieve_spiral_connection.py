from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_spiral_connection_response import RetrieveSpiralConnectionResponse
from ...models.retrieve_spiral_connection_response_429 import RetrieveSpiralConnectionResponse429
from ...models.retrieve_spiral_connection_response_500 import RetrieveSpiralConnectionResponse500
from ...types import Response


def _get_kwargs(
    account_id: float,
    connection_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_id}/spiral/connections/{connection_id}".format(
            account_id=quote(str(account_id), safe=""),
            connection_id=quote(str(connection_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    RetrieveSpiralConnectionResponse | RetrieveSpiralConnectionResponse429 | RetrieveSpiralConnectionResponse500 | None
):
    if response.status_code == 200:
        response_200 = RetrieveSpiralConnectionResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveSpiralConnectionResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveSpiralConnectionResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RetrieveSpiralConnectionResponse | RetrieveSpiralConnectionResponse429 | RetrieveSpiralConnectionResponse500
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_id: float,
    connection_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    RetrieveSpiralConnectionResponse | RetrieveSpiralConnectionResponse429 | RetrieveSpiralConnectionResponse500
]:
    """Retrieve one Spiral connection of your account, with its rooms and each room's status.

    Args:
        account_id (float):
        connection_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveSpiralConnectionResponse | RetrieveSpiralConnectionResponse429 | RetrieveSpiralConnectionResponse500]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        connection_id=connection_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_id: float,
    connection_id: str,
    *,
    client: AuthenticatedClient,
) -> (
    RetrieveSpiralConnectionResponse | RetrieveSpiralConnectionResponse429 | RetrieveSpiralConnectionResponse500 | None
):
    """Retrieve one Spiral connection of your account, with its rooms and each room's status.

    Args:
        account_id (float):
        connection_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveSpiralConnectionResponse | RetrieveSpiralConnectionResponse429 | RetrieveSpiralConnectionResponse500
    """

    return sync_detailed(
        account_id=account_id,
        connection_id=connection_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    account_id: float,
    connection_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    RetrieveSpiralConnectionResponse | RetrieveSpiralConnectionResponse429 | RetrieveSpiralConnectionResponse500
]:
    """Retrieve one Spiral connection of your account, with its rooms and each room's status.

    Args:
        account_id (float):
        connection_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveSpiralConnectionResponse | RetrieveSpiralConnectionResponse429 | RetrieveSpiralConnectionResponse500]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        connection_id=connection_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: float,
    connection_id: str,
    *,
    client: AuthenticatedClient,
) -> (
    RetrieveSpiralConnectionResponse | RetrieveSpiralConnectionResponse429 | RetrieveSpiralConnectionResponse500 | None
):
    """Retrieve one Spiral connection of your account, with its rooms and each room's status.

    Args:
        account_id (float):
        connection_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveSpiralConnectionResponse | RetrieveSpiralConnectionResponse429 | RetrieveSpiralConnectionResponse500
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            connection_id=connection_id,
            client=client,
        )
    ).parsed
