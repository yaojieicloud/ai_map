from pydantic import BaseModel, ConfigDict


class LoginIn(BaseModel):
    token: str


class VisitOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    spot_id: int
    visited_on: str
    distance: float | None = None
    weather: str = ""
    note: str = ""
    created_at: str | None = None


class SpotOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    lat: float
    lng: float
    province: str
    category: str
    description: str
    addr: str
    verified: bool
    favorited: bool
    created_at: str | None = None
    updated_at: str | None = None
    visit_count: int = 0
    last_visit: str | None = None
    visits: list[VisitOut] = []


class VisitIn(BaseModel):
    visited_on: str
    distance: float | None = None
    weather: str = ""
    note: str = ""


class FavoriteIn(BaseModel):
    favorited: bool


class BanZoneOut(BaseModel):
    id: int
    name: str
    type: str
    boundary: list = []
    desc: str = ""


class RouteIn(BaseModel):
    name: str = "未命名路线"
    origin: object | None = None
    destination: object | None = None
    waypoints: list = []
    navWaypoints: list = []
    mode: str = "风景优先"


class RouteUpdate(RouteIn):
    pass


class RouteListItem(BaseModel):
    id: int
    name: str
    mode: str
    created_at: str | None = None
    wp_count: int = 0


class RouteDetail(BaseModel):
    id: int
    name: str
    mode: str
    created_at: str | None = None
    updated_at: str | None = None
    origin: object | None = None
    destination: object | None = None
    waypoints: list = []


class GeoPoint(BaseModel):
    name: str | None = None
    lng: float
    lat: float


class PlanRequest(BaseModel):
    mode: str = "风景优先"
    text: str = ""
    origin: GeoPoint | None = None
    destination: GeoPoint | None = None
    waypoints: list = []


class PlanJobOut(BaseModel):
    id: int
    status: str
    step: str = ""
    error: str = ""
    created_at: str | None = None
    updated_at: str | None = None
    request: object = {}
    result: object | None = None


class StatsOut(BaseModel):
    total: int
    favorited: int
    visitedSpots: int
    visitCount: int
    totalKm: float
