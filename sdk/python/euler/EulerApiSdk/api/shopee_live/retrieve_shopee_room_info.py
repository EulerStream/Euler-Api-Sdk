from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_shopee_room_info_response import RetrieveShopeeRoomInfoResponse
from ...models.retrieve_shopee_room_info_response_429 import RetrieveShopeeRoomInfoResponse429
from ...models.retrieve_shopee_room_info_response_500 import RetrieveShopeeRoomInfoResponse500
from ...models.shopee_region import ShopeeRegion
from ...types import Response


def _get_kwargs(
    region: ShopeeRegion,
    unique_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/shopee/{region}/live/sellers/{unique_id}/room_info".format(
            region=quote(str(region), safe=""),
            unique_id=quote(str(unique_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RetrieveShopeeRoomInfoResponse | RetrieveShopeeRoomInfoResponse429 | RetrieveShopeeRoomInfoResponse500 | None:
    if response.status_code == 200:
        response_200 = RetrieveShopeeRoomInfoResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveShopeeRoomInfoResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveShopeeRoomInfoResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RetrieveShopeeRoomInfoResponse | RetrieveShopeeRoomInfoResponse429 | RetrieveShopeeRoomInfoResponse500]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    region: ShopeeRegion,
    unique_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[RetrieveShopeeRoomInfoResponse | RetrieveShopeeRoomInfoResponse429 | RetrieveShopeeRoomInfoResponse500]:
    """Retrieve a Shopee seller's live room by their username: whether it is live, its title, cover, viewer
    and item counts and stream URLs, with the user's profile. An offline user answers 200 with `is_live`
    false.

    Args:
        region (ShopeeRegion): Two-letter marketplace code in uppercase, such as `TH` for Thailand
            or `SG` for Singapore. Use the seller's marketplace for seller and room lookups.
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveShopeeRoomInfoResponse | RetrieveShopeeRoomInfoResponse429 | RetrieveShopeeRoomInfoResponse500]
    """

    kwargs = _get_kwargs(
        region=region,
        unique_id=unique_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    region: ShopeeRegion,
    unique_id: str,
    *,
    client: AuthenticatedClient,
) -> RetrieveShopeeRoomInfoResponse | RetrieveShopeeRoomInfoResponse429 | RetrieveShopeeRoomInfoResponse500 | None:
    """Retrieve a Shopee seller's live room by their username: whether it is live, its title, cover, viewer
    and item counts and stream URLs, with the user's profile. An offline user answers 200 with `is_live`
    false.

    Args:
        region (ShopeeRegion): Two-letter marketplace code in uppercase, such as `TH` for Thailand
            or `SG` for Singapore. Use the seller's marketplace for seller and room lookups.
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveShopeeRoomInfoResponse | RetrieveShopeeRoomInfoResponse429 | RetrieveShopeeRoomInfoResponse500
    """

    return sync_detailed(
        region=region,
        unique_id=unique_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    region: ShopeeRegion,
    unique_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[RetrieveShopeeRoomInfoResponse | RetrieveShopeeRoomInfoResponse429 | RetrieveShopeeRoomInfoResponse500]:
    """Retrieve a Shopee seller's live room by their username: whether it is live, its title, cover, viewer
    and item counts and stream URLs, with the user's profile. An offline user answers 200 with `is_live`
    false.

    Args:
        region (ShopeeRegion): Two-letter marketplace code in uppercase, such as `TH` for Thailand
            or `SG` for Singapore. Use the seller's marketplace for seller and room lookups.
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveShopeeRoomInfoResponse | RetrieveShopeeRoomInfoResponse429 | RetrieveShopeeRoomInfoResponse500]
    """

    kwargs = _get_kwargs(
        region=region,
        unique_id=unique_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    region: ShopeeRegion,
    unique_id: str,
    *,
    client: AuthenticatedClient,
) -> RetrieveShopeeRoomInfoResponse | RetrieveShopeeRoomInfoResponse429 | RetrieveShopeeRoomInfoResponse500 | None:
    """Retrieve a Shopee seller's live room by their username: whether it is live, its title, cover, viewer
    and item counts and stream URLs, with the user's profile. An offline user answers 200 with `is_live`
    false.

    Args:
        region (ShopeeRegion): Two-letter marketplace code in uppercase, such as `TH` for Thailand
            or `SG` for Singapore. Use the seller's marketplace for seller and room lookups.
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveShopeeRoomInfoResponse | RetrieveShopeeRoomInfoResponse429 | RetrieveShopeeRoomInfoResponse500
    """

    return (
        await asyncio_detailed(
            region=region,
            unique_id=unique_id,
            client=client,
        )
    ).parsed
