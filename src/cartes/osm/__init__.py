from .nominatim import Nominatim
from .overpass import Overpass, relations  # noqa: F401

__all__ = ["Nominatim", "Overpass", "beacons"]


def beacons(area=None, bounds=None, date=None) -> Overpass:
    """Fetch ``airmark=beacon`` radio navigation beacons from OpenStreetMap.

    These are the OSM counterparts of VOR, DME, NDB and ILS beacons (including
    the localizer/glideslope split and the OM/MM/IM markers that other
    navaid databases tend to drop). See
    https://wiki.openstreetmap.org/wiki/Tag:airmark%3Dbeacon

    Parameters mirror :meth:`Overpass.request`:

    - ``area``: a Nominatim result, a place string (resolved via Nominatim),
      or a tag dict such as ``{"icao": "LFPG"}`` for a per-airport cluster;
    - ``bounds``: a shapely shape or ``(west, south, east, north)`` tuple;
    - ``date``: an Overpass snapshot date (handy for AIRAC-day views, and to
      bust the request cache).

    Results are cached by cartes like any Overpass request.

    ```pycon
    >>> from cartes.osm import beacons  # doctest: +SKIP
    >>> beacons(area={"icao": "LFPG"})  # doctest: +SKIP
    ```
    """
    return Overpass.request(
        area=area,
        bounds=bounds,
        date=date,
        nwr=[dict(airmark="beacon")],
    )
