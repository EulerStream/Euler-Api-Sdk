from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ebay_region import EbayRegion
from ...models.retrieve_ebay_user_room_info_response import RetrieveEbayUserRoomInfoResponse
from ...models.retrieve_ebay_user_room_info_response_429 import RetrieveEbayUserRoomInfoResponse429
from ...models.retrieve_ebay_user_room_info_response_500 import RetrieveEbayUserRoomInfoResponse500
from ...types import Response


def _get_kwargs(
    region: EbayRegion,
    unique_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/ebay/{region}/live/users/{unique_id}/room_info".format(
            region=quote(str(region), safe=""),
            unique_id=quote(str(unique_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    RetrieveEbayUserRoomInfoResponse | RetrieveEbayUserRoomInfoResponse429 | RetrieveEbayUserRoomInfoResponse500 | None
):
    if response.status_code == 200:
        response_200 = RetrieveEbayUserRoomInfoResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveEbayUserRoomInfoResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveEbayUserRoomInfoResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RetrieveEbayUserRoomInfoResponse | RetrieveEbayUserRoomInfoResponse429 | RetrieveEbayUserRoomInfoResponse500
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    region: EbayRegion,
    unique_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    RetrieveEbayUserRoomInfoResponse | RetrieveEbayUserRoomInfoResponse429 | RetrieveEbayUserRoomInfoResponse500
]:
    """Retrieve an eBay seller's currently live eBay Live event in a marketplace by their username: the
    event's room info and the seller's profile. Scans that marketplace's live events, so it answers 404
    when the seller has no live event (whether offline or unknown).

    Args:
        region (EbayRegion):
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveEbayUserRoomInfoResponse | RetrieveEbayUserRoomInfoResponse429 | RetrieveEbayUserRoomInfoResponse500]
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
    region: EbayRegion,
    unique_id: str,
    *,
    client: AuthenticatedClient,
) -> (
    RetrieveEbayUserRoomInfoResponse | RetrieveEbayUserRoomInfoResponse429 | RetrieveEbayUserRoomInfoResponse500 | None
):
    """Retrieve an eBay seller's currently live eBay Live event in a marketplace by their username: the
    event's room info and the seller's profile. Scans that marketplace's live events, so it answers 404
    when the seller has no live event (whether offline or unknown).

    Args:
        region (EbayRegion):
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveEbayUserRoomInfoResponse | RetrieveEbayUserRoomInfoResponse429 | RetrieveEbayUserRoomInfoResponse500
    """

    return sync_detailed(
        region=region,
        unique_id=unique_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    region: EbayRegion,
    unique_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    RetrieveEbayUserRoomInfoResponse | RetrieveEbayUserRoomInfoResponse429 | RetrieveEbayUserRoomInfoResponse500
]:
    """Retrieve an eBay seller's currently live eBay Live event in a marketplace by their username: the
    event's room info and the seller's profile. Scans that marketplace's live events, so it answers 404
    when the seller has no live event (whether offline or unknown).

    Args:
        region (EbayRegion):
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveEbayUserRoomInfoResponse | RetrieveEbayUserRoomInfoResponse429 | RetrieveEbayUserRoomInfoResponse500]
    """

    kwargs = _get_kwargs(
        region=region,
        unique_id=unique_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    region: EbayRegion,
    unique_id: str,
    *,
    client: AuthenticatedClient,
) -> (
    RetrieveEbayUserRoomInfoResponse | RetrieveEbayUserRoomInfoResponse429 | RetrieveEbayUserRoomInfoResponse500 | None
):
    """Retrieve an eBay seller's currently live eBay Live event in a marketplace by their username: the
    event's room info and the seller's profile. Scans that marketplace's live events, so it answers 404
    when the seller has no live event (whether offline or unknown).

    Args:
        region (EbayRegion):
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveEbayUserRoomInfoResponse | RetrieveEbayUserRoomInfoResponse429 | RetrieveEbayUserRoomInfoResponse500
    """

    return (
        await asyncio_detailed(
            region=region,
            unique_id=unique_id,
            client=client,
        )
    ).parsed
