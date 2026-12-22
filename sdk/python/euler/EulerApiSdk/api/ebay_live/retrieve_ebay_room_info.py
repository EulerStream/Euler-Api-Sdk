from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ebay_region import EbayRegion
from ...models.retrieve_ebay_room_info_response import RetrieveEbayRoomInfoResponse
from ...models.retrieve_ebay_room_info_response_429 import RetrieveEbayRoomInfoResponse429
from ...models.retrieve_ebay_room_info_response_500 import RetrieveEbayRoomInfoResponse500
from ...types import Response


def _get_kwargs(
    region: EbayRegion,
    room_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/ebay/{region}/live/rooms/{room_id}/room_info".format(
            region=quote(str(region), safe=""),
            room_id=quote(str(room_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RetrieveEbayRoomInfoResponse | RetrieveEbayRoomInfoResponse429 | RetrieveEbayRoomInfoResponse500 | None:
    if response.status_code == 200:
        response_200 = RetrieveEbayRoomInfoResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveEbayRoomInfoResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveEbayRoomInfoResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RetrieveEbayRoomInfoResponse | RetrieveEbayRoomInfoResponse429 | RetrieveEbayRoomInfoResponse500]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    region: EbayRegion,
    room_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[RetrieveEbayRoomInfoResponse | RetrieveEbayRoomInfoResponse429 | RetrieveEbayRoomInfoResponse500]:
    """Retrieve an eBay Live event's room by its event id (or /ebaylive/events/<id>/stream URL): whether it
    is live, its title, state, categories, viewer counts, playback endpoints and host profile. An event
    that is upcoming or recorded answers 200 with `is_live` false.

    Args:
        region (EbayRegion):
        room_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveEbayRoomInfoResponse | RetrieveEbayRoomInfoResponse429 | RetrieveEbayRoomInfoResponse500]
    """

    kwargs = _get_kwargs(
        region=region,
        room_id=room_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    region: EbayRegion,
    room_id: str,
    *,
    client: AuthenticatedClient,
) -> RetrieveEbayRoomInfoResponse | RetrieveEbayRoomInfoResponse429 | RetrieveEbayRoomInfoResponse500 | None:
    """Retrieve an eBay Live event's room by its event id (or /ebaylive/events/<id>/stream URL): whether it
    is live, its title, state, categories, viewer counts, playback endpoints and host profile. An event
    that is upcoming or recorded answers 200 with `is_live` false.

    Args:
        region (EbayRegion):
        room_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveEbayRoomInfoResponse | RetrieveEbayRoomInfoResponse429 | RetrieveEbayRoomInfoResponse500
    """

    return sync_detailed(
        region=region,
        room_id=room_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    region: EbayRegion,
    room_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[RetrieveEbayRoomInfoResponse | RetrieveEbayRoomInfoResponse429 | RetrieveEbayRoomInfoResponse500]:
    """Retrieve an eBay Live event's room by its event id (or /ebaylive/events/<id>/stream URL): whether it
    is live, its title, state, categories, viewer counts, playback endpoints and host profile. An event
    that is upcoming or recorded answers 200 with `is_live` false.

    Args:
        region (EbayRegion):
        room_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveEbayRoomInfoResponse | RetrieveEbayRoomInfoResponse429 | RetrieveEbayRoomInfoResponse500]
    """

    kwargs = _get_kwargs(
        region=region,
        room_id=room_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    region: EbayRegion,
    room_id: str,
    *,
    client: AuthenticatedClient,
) -> RetrieveEbayRoomInfoResponse | RetrieveEbayRoomInfoResponse429 | RetrieveEbayRoomInfoResponse500 | None:
    """Retrieve an eBay Live event's room by its event id (or /ebaylive/events/<id>/stream URL): whether it
    is live, its title, state, categories, viewer counts, playback endpoints and host profile. An event
    that is upcoming or recorded answers 200 with `is_live` false.

    Args:
        region (EbayRegion):
        room_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveEbayRoomInfoResponse | RetrieveEbayRoomInfoResponse429 | RetrieveEbayRoomInfoResponse500
    """

    return (
        await asyncio_detailed(
            region=region,
            room_id=room_id,
            client=client,
        )
    ).parsed
