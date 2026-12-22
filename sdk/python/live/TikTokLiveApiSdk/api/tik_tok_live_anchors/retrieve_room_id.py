from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.creator_id_type import CreatorIdType
from ...models.retrieve_room_id_response_429 import RetrieveRoomIdResponse429
from ...models.retrieve_room_id_response_500 import RetrieveRoomIdResponse500
from ...models.retrieve_room_id_response_503 import RetrieveRoomIdResponse503
from ...models.webcast_room_id_route_response import WebcastRoomIdRouteResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    creator_id: str,
    *,
    creator_id_type: CreatorIdType | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_creator_id_type: str | Unset = UNSET
    if not isinstance(creator_id_type, Unset):
        json_creator_id_type = creator_id_type.value

    params["creator_id_type"] = json_creator_id_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/live/anchors/{creator_id}/room_id".format(
            creator_id=quote(str(creator_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    RetrieveRoomIdResponse429
    | RetrieveRoomIdResponse500
    | RetrieveRoomIdResponse503
    | WebcastRoomIdRouteResponse
    | None
):
    if response.status_code == 200:
        response_200 = WebcastRoomIdRouteResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveRoomIdResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveRoomIdResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = RetrieveRoomIdResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RetrieveRoomIdResponse429 | RetrieveRoomIdResponse500 | RetrieveRoomIdResponse503 | WebcastRoomIdRouteResponse
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    creator_id: str,
    *,
    client: AuthenticatedClient,
    creator_id_type: CreatorIdType | Unset = UNSET,
) -> Response[
    RetrieveRoomIdResponse429 | RetrieveRoomIdResponse500 | RetrieveRoomIdResponse503 | WebcastRoomIdRouteResponse
]:
    """Fetch the Room ID for a creator, by handle or numeric user ID, and whether they are live.

    Args:
        creator_id (str):
        creator_id_type (CreatorIdType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveRoomIdResponse429 | RetrieveRoomIdResponse500 | RetrieveRoomIdResponse503 | WebcastRoomIdRouteResponse]
    """

    kwargs = _get_kwargs(
        creator_id=creator_id,
        creator_id_type=creator_id_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    creator_id: str,
    *,
    client: AuthenticatedClient,
    creator_id_type: CreatorIdType | Unset = UNSET,
) -> (
    RetrieveRoomIdResponse429
    | RetrieveRoomIdResponse500
    | RetrieveRoomIdResponse503
    | WebcastRoomIdRouteResponse
    | None
):
    """Fetch the Room ID for a creator, by handle or numeric user ID, and whether they are live.

    Args:
        creator_id (str):
        creator_id_type (CreatorIdType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveRoomIdResponse429 | RetrieveRoomIdResponse500 | RetrieveRoomIdResponse503 | WebcastRoomIdRouteResponse
    """

    return sync_detailed(
        creator_id=creator_id,
        client=client,
        creator_id_type=creator_id_type,
    ).parsed


async def asyncio_detailed(
    creator_id: str,
    *,
    client: AuthenticatedClient,
    creator_id_type: CreatorIdType | Unset = UNSET,
) -> Response[
    RetrieveRoomIdResponse429 | RetrieveRoomIdResponse500 | RetrieveRoomIdResponse503 | WebcastRoomIdRouteResponse
]:
    """Fetch the Room ID for a creator, by handle or numeric user ID, and whether they are live.

    Args:
        creator_id (str):
        creator_id_type (CreatorIdType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveRoomIdResponse429 | RetrieveRoomIdResponse500 | RetrieveRoomIdResponse503 | WebcastRoomIdRouteResponse]
    """

    kwargs = _get_kwargs(
        creator_id=creator_id,
        creator_id_type=creator_id_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    creator_id: str,
    *,
    client: AuthenticatedClient,
    creator_id_type: CreatorIdType | Unset = UNSET,
) -> (
    RetrieveRoomIdResponse429
    | RetrieveRoomIdResponse500
    | RetrieveRoomIdResponse503
    | WebcastRoomIdRouteResponse
    | None
):
    """Fetch the Room ID for a creator, by handle or numeric user ID, and whether they are live.

    Args:
        creator_id (str):
        creator_id_type (CreatorIdType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveRoomIdResponse429 | RetrieveRoomIdResponse500 | RetrieveRoomIdResponse503 | WebcastRoomIdRouteResponse
    """

    return (
        await asyncio_detailed(
            creator_id=creator_id,
            client=client,
            creator_id_type=creator_id_type,
        )
    ).parsed
