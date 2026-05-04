"""
GSI Bhukosh WMS scraper.

Bhukosh is not an API — we issue WMS GetMap requests against the public
endpoint, georeference the returned PNGs, and mosaic them into a COG.

Layer names live in docs/BHUKOSH_LAYERS.md and must be filled in by
inspection of the WMS GetCapabilities document.
"""

from __future__ import annotations

from dataclasses import dataclass

BHUKOSH_WMS_ENDPOINT = "https://bhukoshmaps.gsi.gov.in/bhukosh/wms"


@dataclass
class BhukoshLayer:
    name: str  # WMS layer name
    description: str
    units: str | None = None


KNOWN_LAYERS: dict[str, BhukoshLayer] = {
    "magnetic": BhukoshLayer(
        name="GSI:total_field_magnetic",  # placeholder — verify in GetCapabilities
        description="Total field magnetic anomaly (national compilation)",
        units="nT",
    ),
    "gravity": BhukoshLayer(
        name="GSI:bouguer_anomaly",
        description="Bouguer gravity anomaly",
        units="mGal",
    ),
    "radiometric_k": BhukoshLayer(
        name="GSI:radiometric_K",
        description="Airborne K (potassium) radiometric channel",
    ),
}


def fetch_layer_to_cog(layer_key: str, bbox_wgs84: tuple[float, float, float, float], out_path: str) -> str:
    """Fetch a Bhukosh WMS layer over `bbox_wgs84` and write a georeferenced COG."""
    raise NotImplementedError("Implement in Week 5")
