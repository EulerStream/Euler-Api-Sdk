from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_room_rankings_response_429 import RetrieveRoomRankingsResponse429
from ...models.retrieve_room_rankings_response_500 import RetrieveRoomRankingsResponse500
from ...models.retrieve_room_rankings_response_503 import RetrieveRoomRankingsResponse503
from ...models.route_image_source import RouteImageSource
from ...models.webcast_room_rankings_response import WebcastRoomRankingsResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    room_id: str,
    *,
    anchor_id: str,
    x_oauth_token: str | Unset = UNSET,
    x_cookie_header: str | Unset = UNSET,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_oauth_token, Unset):
        headers["x-oauth-token"] = x_oauth_token

    if not isinstance(x_cookie_header, Unset):
        headers["x-cookie-header"] = x_cookie_header

    if not isinstance(x_image_source, Unset):
        headers["x-image-source"] = str(x_image_source)

    params: dict[str, Any] = {}

    params["anchor_id"] = anchor_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/live/rooms/{room_id}/rankings".format(
            room_id=quote(str(room_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    RetrieveRoomRankingsResponse429
    | RetrieveRoomRankingsResponse500
    | RetrieveRoomRankingsResponse503
    | WebcastRoomRankingsResponse
    | None
):
    if response.status_code == 200:
        response_200 = WebcastRoomRankingsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveRoomRankingsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveRoomRankingsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = RetrieveRoomRankingsResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RetrieveRoomRankingsResponse429
    | RetrieveRoomRankingsResponse500
    | RetrieveRoomRankingsResponse503
    | WebcastRoomRankingsResponse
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
    anchor_id: str,
    x_oauth_token: str | Unset = UNSET,
    x_cookie_header: str | Unset = UNSET,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> Response[
    RetrieveRoomRankingsResponse429
    | RetrieveRoomRankingsResponse500
    | RetrieveRoomRankingsResponse503
    | WebcastRoomRankingsResponse
]:
    """Retrieve the top viewers of a TikTok LIVE room: who is watching and how many coins each has given
    this LIVE, ranked. `total` is the audience count TikTok reports; `ranks` lists only the viewers it
    ranks.

    **Authentication:** Provide exactly one of the following headers:
    - `x-oauth-token`: An OAuth access token. The sessionId and ttTargetIdc are resolved from the stored
    OAuth session. [Read More](https://www.eulerstream.com/docs/oauth)
    - `x-cookie-header`: A cookie header string containing `sessionid` and `tt-target-idc` cookies from
    TikTok.

    Args:
        room_id (str):
        anchor_id (str):
        x_oauth_token (str | Unset):
        x_cookie_header (str | Unset):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveRoomRankingsResponse429 | RetrieveRoomRankingsResponse500 | RetrieveRoomRankingsResponse503 | WebcastRoomRankingsResponse]
    """

    kwargs = _get_kwargs(
        room_id=room_id,
        anchor_id=anchor_id,
        x_oauth_token=x_oauth_token,
        x_cookie_header=x_cookie_header,
        x_image_source=x_image_source,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    room_id: str,
    *,
    client: AuthenticatedClient,
    anchor_id: str,
    x_oauth_token: str | Unset = UNSET,
    x_cookie_header: str | Unset = UNSET,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> (
    RetrieveRoomRankingsResponse429
    | RetrieveRoomRankingsResponse500
    | RetrieveRoomRankingsResponse503
    | WebcastRoomRankingsResponse
    | None
):
    """Retrieve the top viewers of a TikTok LIVE room: who is watching and how many coins each has given
    this LIVE, ranked. `total` is the audience count TikTok reports; `ranks` lists only the viewers it
    ranks.

    **Authentication:** Provide exactly one of the following headers:
    - `x-oauth-token`: An OAuth access token. The sessionId and ttTargetIdc are resolved from the stored
    OAuth session. [Read More](https://www.eulerstream.com/docs/oauth)
    - `x-cookie-header`: A cookie header string containing `sessionid` and `tt-target-idc` cookies from
    TikTok.

    Args:
        room_id (str):
        anchor_id (str):
        x_oauth_token (str | Unset):
        x_cookie_header (str | Unset):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveRoomRankingsResponse429 | RetrieveRoomRankingsResponse500 | RetrieveRoomRankingsResponse503 | WebcastRoomRankingsResponse
    """

    return sync_detailed(
        room_id=room_id,
        client=client,
        anchor_id=anchor_id,
        x_oauth_token=x_oauth_token,
        x_cookie_header=x_cookie_header,
        x_image_source=x_image_source,
    ).parsed


async def asyncio_detailed(
    room_id: str,
    *,
    client: AuthenticatedClient,
    anchor_id: str,
    x_oauth_token: str | Unset = UNSET,
    x_cookie_header: str | Unset = UNSET,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> Response[
    RetrieveRoomRankingsResponse429
    | RetrieveRoomRankingsResponse500
    | RetrieveRoomRankingsResponse503
    | WebcastRoomRankingsResponse
]:
    """Retrieve the top viewers of a TikTok LIVE room: who is watching and how many coins each has given
    this LIVE, ranked. `total` is the audience count TikTok reports; `ranks` lists only the viewers it
    ranks.

    **Authentication:** Provide exactly one of the following headers:
    - `x-oauth-token`: An OAuth access token. The sessionId and ttTargetIdc are resolved from the stored
    OAuth session. [Read More](https://www.eulerstream.com/docs/oauth)
    - `x-cookie-header`: A cookie header string containing `sessionid` and `tt-target-idc` cookies from
    TikTok.

    Args:
        room_id (str):
        anchor_id (str):
        x_oauth_token (str | Unset):
        x_cookie_header (str | Unset):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveRoomRankingsResponse429 | RetrieveRoomRankingsResponse500 | RetrieveRoomRankingsResponse503 | WebcastRoomRankingsResponse]
    """

    kwargs = _get_kwargs(
        room_id=room_id,
        anchor_id=anchor_id,
        x_oauth_token=x_oauth_token,
        x_cookie_header=x_cookie_header,
        x_image_source=x_image_source,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    room_id: str,
    *,
    client: AuthenticatedClient,
    anchor_id: str,
    x_oauth_token: str | Unset = UNSET,
    x_cookie_header: str | Unset = UNSET,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> (
    RetrieveRoomRankingsResponse429
    | RetrieveRoomRankingsResponse500
    | RetrieveRoomRankingsResponse503
    | WebcastRoomRankingsResponse
    | None
):
    """Retrieve the top viewers of a TikTok LIVE room: who is watching and how many coins each has given
    this LIVE, ranked. `total` is the audience count TikTok reports; `ranks` lists only the viewers it
    ranks.

    **Authentication:** Provide exactly one of the following headers:
    - `x-oauth-token`: An OAuth access token. The sessionId and ttTargetIdc are resolved from the stored
    OAuth session. [Read More](https://www.eulerstream.com/docs/oauth)
    - `x-cookie-header`: A cookie header string containing `sessionid` and `tt-target-idc` cookies from
    TikTok.

    Args:
        room_id (str):
        anchor_id (str):
        x_oauth_token (str | Unset):
        x_cookie_header (str | Unset):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveRoomRankingsResponse429 | RetrieveRoomRankingsResponse500 | RetrieveRoomRankingsResponse503 | WebcastRoomRankingsResponse
    """

    return (
        await asyncio_detailed(
            room_id=room_id,
            client=client,
            anchor_id=anchor_id,
            x_oauth_token=x_oauth_token,
            x_cookie_header=x_cookie_header,
            x_image_source=x_image_source,
        )
    ).parsed
