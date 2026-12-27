from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_room_activities_response_429 import RetrieveRoomActivitiesResponse429
from ...models.retrieve_room_activities_response_500 import RetrieveRoomActivitiesResponse500
from ...models.retrieve_room_activities_response_503 import RetrieveRoomActivitiesResponse503
from ...models.webcast_room_activities_response import WebcastRoomActivitiesResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    room_id: str,
    *,
    x_oauth_token: str | Unset = UNSET,
    x_cookie_header: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_oauth_token, Unset):
        headers["x-oauth-token"] = x_oauth_token

    if not isinstance(x_cookie_header, Unset):
        headers["x-cookie-header"] = x_cookie_header

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/live/rooms/{room_id}/activities".format(
            room_id=quote(str(room_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    RetrieveRoomActivitiesResponse429
    | RetrieveRoomActivitiesResponse500
    | RetrieveRoomActivitiesResponse503
    | WebcastRoomActivitiesResponse
    | None
):
    if response.status_code == 200:
        response_200 = WebcastRoomActivitiesResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveRoomActivitiesResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveRoomActivitiesResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = RetrieveRoomActivitiesResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RetrieveRoomActivitiesResponse429
    | RetrieveRoomActivitiesResponse500
    | RetrieveRoomActivitiesResponse503
    | WebcastRoomActivitiesResponse
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    room_id: str,
    *,
    client: AuthenticatedClient,
    x_oauth_token: str | Unset = UNSET,
    x_cookie_header: str | Unset = UNSET,
) -> Response[
    RetrieveRoomActivitiesResponse429
    | RetrieveRoomActivitiesResponse500
    | RetrieveRoomActivitiesResponse503
    | WebcastRoomActivitiesResponse
]:
    """Retrieve the campaign banners TikTok shows in a LIVE room: each banner's title, the place of the
    room it sits in, where it leads, and TikTok's code for the campaign ("activity") behind it when the
    banner carries one. That code is what the activity routes take.

    TikTok shows banners only to a logged-in viewer, and answers a session it does not accept with no
    banners rather than an error: an empty list can mean either.

    **Authentication:** Provide exactly one of the following headers:
    - `x-oauth-token`: An OAuth access token. The sessionId and ttTargetIdc are resolved from the stored
    OAuth session. [Read More](https://www.eulerstream.com/docs/oauth)
    - `x-cookie-header`: A cookie header string containing `sessionid` and `tt-target-idc` cookies from
    TikTok.

    Args:
        room_id (str):
        x_oauth_token (str | Unset):
        x_cookie_header (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveRoomActivitiesResponse429 | RetrieveRoomActivitiesResponse500 | RetrieveRoomActivitiesResponse503 | WebcastRoomActivitiesResponse]
    """

    kwargs = _get_kwargs(
        room_id=room_id,
        x_oauth_token=x_oauth_token,
        x_cookie_header=x_cookie_header,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    room_id: str,
    *,
    client: AuthenticatedClient,
    x_oauth_token: str | Unset = UNSET,
    x_cookie_header: str | Unset = UNSET,
) -> (
    RetrieveRoomActivitiesResponse429
    | RetrieveRoomActivitiesResponse500
    | RetrieveRoomActivitiesResponse503
    | WebcastRoomActivitiesResponse
    | None
):
    """Retrieve the campaign banners TikTok shows in a LIVE room: each banner's title, the place of the
    room it sits in, where it leads, and TikTok's code for the campaign ("activity") behind it when the
    banner carries one. That code is what the activity routes take.

    TikTok shows banners only to a logged-in viewer, and answers a session it does not accept with no
    banners rather than an error: an empty list can mean either.

    **Authentication:** Provide exactly one of the following headers:
    - `x-oauth-token`: An OAuth access token. The sessionId and ttTargetIdc are resolved from the stored
    OAuth session. [Read More](https://www.eulerstream.com/docs/oauth)
    - `x-cookie-header`: A cookie header string containing `sessionid` and `tt-target-idc` cookies from
    TikTok.

    Args:
        room_id (str):
        x_oauth_token (str | Unset):
        x_cookie_header (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveRoomActivitiesResponse429 | RetrieveRoomActivitiesResponse500 | RetrieveRoomActivitiesResponse503 | WebcastRoomActivitiesResponse
    """

    return sync_detailed(
        room_id=room_id,
        client=client,
        x_oauth_token=x_oauth_token,
        x_cookie_header=x_cookie_header,
    ).parsed


async def asyncio_detailed(
    room_id: str,
    *,
    client: AuthenticatedClient,
    x_oauth_token: str | Unset = UNSET,
    x_cookie_header: str | Unset = UNSET,
) -> Response[
    RetrieveRoomActivitiesResponse429
    | RetrieveRoomActivitiesResponse500
    | RetrieveRoomActivitiesResponse503
    | WebcastRoomActivitiesResponse
]:
    """Retrieve the campaign banners TikTok shows in a LIVE room: each banner's title, the place of the
    room it sits in, where it leads, and TikTok's code for the campaign ("activity") behind it when the
    banner carries one. That code is what the activity routes take.

    TikTok shows banners only to a logged-in viewer, and answers a session it does not accept with no
    banners rather than an error: an empty list can mean either.

    **Authentication:** Provide exactly one of the following headers:
    - `x-oauth-token`: An OAuth access token. The sessionId and ttTargetIdc are resolved from the stored
    OAuth session. [Read More](https://www.eulerstream.com/docs/oauth)
    - `x-cookie-header`: A cookie header string containing `sessionid` and `tt-target-idc` cookies from
    TikTok.

    Args:
        room_id (str):
        x_oauth_token (str | Unset):
        x_cookie_header (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveRoomActivitiesResponse429 | RetrieveRoomActivitiesResponse500 | RetrieveRoomActivitiesResponse503 | WebcastRoomActivitiesResponse]
    """

    kwargs = _get_kwargs(
        room_id=room_id,
        x_oauth_token=x_oauth_token,
        x_cookie_header=x_cookie_header,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    room_id: str,
    *,
    client: AuthenticatedClient,
    x_oauth_token: str | Unset = UNSET,
    x_cookie_header: str | Unset = UNSET,
) -> (
    RetrieveRoomActivitiesResponse429
    | RetrieveRoomActivitiesResponse500
    | RetrieveRoomActivitiesResponse503
    | WebcastRoomActivitiesResponse
    | None
):
    """Retrieve the campaign banners TikTok shows in a LIVE room: each banner's title, the place of the
    room it sits in, where it leads, and TikTok's code for the campaign ("activity") behind it when the
    banner carries one. That code is what the activity routes take.

    TikTok shows banners only to a logged-in viewer, and answers a session it does not accept with no
    banners rather than an error: an empty list can mean either.

    **Authentication:** Provide exactly one of the following headers:
    - `x-oauth-token`: An OAuth access token. The sessionId and ttTargetIdc are resolved from the stored
    OAuth session. [Read More](https://www.eulerstream.com/docs/oauth)
    - `x-cookie-header`: A cookie header string containing `sessionid` and `tt-target-idc` cookies from
    TikTok.

    Args:
        room_id (str):
        x_oauth_token (str | Unset):
        x_cookie_header (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveRoomActivitiesResponse429 | RetrieveRoomActivitiesResponse500 | RetrieveRoomActivitiesResponse503 | WebcastRoomActivitiesResponse
    """

    return (
        await asyncio_detailed(
            room_id=room_id,
            client=client,
            x_oauth_token=x_oauth_token,
            x_cookie_header=x_cookie_header,
        )
    ).parsed
