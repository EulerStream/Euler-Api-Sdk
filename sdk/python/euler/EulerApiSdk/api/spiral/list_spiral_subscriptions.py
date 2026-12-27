import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_spiral_subscriptions_response import ListSpiralSubscriptionsResponse
from ...models.list_spiral_subscriptions_response_429 import ListSpiralSubscriptionsResponse429
from ...models.list_spiral_subscriptions_response_500 import ListSpiralSubscriptionsResponse500
from ...models.spiral_platform import SpiralPlatform
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_id: float,
    *,
    platform: SpiralPlatform | Unset = UNSET,
    channel: str | Unset = UNSET,
    connection_id: str | Unset = UNSET,
    jwt_id: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    page: int | Unset = 1,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_platform: str | Unset = UNSET
    if not isinstance(platform, Unset):
        json_platform = platform.value

    params["platform"] = json_platform

    params["channel"] = channel

    params["connection_id"] = connection_id

    params["jwt_id"] = jwt_id

    json_created_after: str | Unset = UNSET
    if not isinstance(created_after, Unset):
        json_created_after = created_after.isoformat()
    params["created_after"] = json_created_after

    json_created_before: str | Unset = UNSET
    if not isinstance(created_before, Unset):
        json_created_before = created_before.isoformat()
    params["created_before"] = json_created_before

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_id}/spiral/subscriptions".format(
            account_id=quote(str(account_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListSpiralSubscriptionsResponse | ListSpiralSubscriptionsResponse429 | ListSpiralSubscriptionsResponse500 | None:
    if response.status_code == 200:
        response_200 = ListSpiralSubscriptionsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = ListSpiralSubscriptionsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ListSpiralSubscriptionsResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    ListSpiralSubscriptionsResponse | ListSpiralSubscriptionsResponse429 | ListSpiralSubscriptionsResponse500
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_id: float,
    *,
    client: AuthenticatedClient,
    platform: SpiralPlatform | Unset = UNSET,
    channel: str | Unset = UNSET,
    connection_id: str | Unset = UNSET,
    jwt_id: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    page: int | Unset = 1,
) -> Response[
    ListSpiralSubscriptionsResponse | ListSpiralSubscriptionsResponse429 | ListSpiralSubscriptionsResponse500
]:
    """List the rooms your account's Spiral connections are in, one row per connection in a room, oldest
    first, 100 to a page.

    Args:
        account_id (float):
        platform (SpiralPlatform | Unset):
        channel (str | Unset):
        connection_id (str | Unset):
        jwt_id (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListSpiralSubscriptionsResponse | ListSpiralSubscriptionsResponse429 | ListSpiralSubscriptionsResponse500]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        platform=platform,
        channel=channel,
        connection_id=connection_id,
        jwt_id=jwt_id,
        created_after=created_after,
        created_before=created_before,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_id: float,
    *,
    client: AuthenticatedClient,
    platform: SpiralPlatform | Unset = UNSET,
    channel: str | Unset = UNSET,
    connection_id: str | Unset = UNSET,
    jwt_id: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    page: int | Unset = 1,
) -> ListSpiralSubscriptionsResponse | ListSpiralSubscriptionsResponse429 | ListSpiralSubscriptionsResponse500 | None:
    """List the rooms your account's Spiral connections are in, one row per connection in a room, oldest
    first, 100 to a page.

    Args:
        account_id (float):
        platform (SpiralPlatform | Unset):
        channel (str | Unset):
        connection_id (str | Unset):
        jwt_id (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListSpiralSubscriptionsResponse | ListSpiralSubscriptionsResponse429 | ListSpiralSubscriptionsResponse500
    """

    return sync_detailed(
        account_id=account_id,
        client=client,
        platform=platform,
        channel=channel,
        connection_id=connection_id,
        jwt_id=jwt_id,
        created_after=created_after,
        created_before=created_before,
        page=page,
    ).parsed


async def asyncio_detailed(
    account_id: float,
    *,
    client: AuthenticatedClient,
    platform: SpiralPlatform | Unset = UNSET,
    channel: str | Unset = UNSET,
    connection_id: str | Unset = UNSET,
    jwt_id: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    page: int | Unset = 1,
) -> Response[
    ListSpiralSubscriptionsResponse | ListSpiralSubscriptionsResponse429 | ListSpiralSubscriptionsResponse500
]:
    """List the rooms your account's Spiral connections are in, one row per connection in a room, oldest
    first, 100 to a page.

    Args:
        account_id (float):
        platform (SpiralPlatform | Unset):
        channel (str | Unset):
        connection_id (str | Unset):
        jwt_id (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListSpiralSubscriptionsResponse | ListSpiralSubscriptionsResponse429 | ListSpiralSubscriptionsResponse500]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        platform=platform,
        channel=channel,
        connection_id=connection_id,
        jwt_id=jwt_id,
        created_after=created_after,
        created_before=created_before,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: float,
    *,
    client: AuthenticatedClient,
    platform: SpiralPlatform | Unset = UNSET,
    channel: str | Unset = UNSET,
    connection_id: str | Unset = UNSET,
    jwt_id: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    page: int | Unset = 1,
) -> ListSpiralSubscriptionsResponse | ListSpiralSubscriptionsResponse429 | ListSpiralSubscriptionsResponse500 | None:
    """List the rooms your account's Spiral connections are in, one row per connection in a room, oldest
    first, 100 to a page.

    Args:
        account_id (float):
        platform (SpiralPlatform | Unset):
        channel (str | Unset):
        connection_id (str | Unset):
        jwt_id (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListSpiralSubscriptionsResponse | ListSpiralSubscriptionsResponse429 | ListSpiralSubscriptionsResponse500
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            platform=platform,
            channel=channel,
            connection_id=connection_id,
            jwt_id=jwt_id,
            created_after=created_after,
            created_before=created_before,
            page=page,
        )
    ).parsed
