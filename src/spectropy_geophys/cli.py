"""CLI entry point for spectropy-geophys."""

from __future__ import annotations
import click


@click.group()
def cli() -> None:
    """Spectropy geophysics."""


@cli.command("pull-bhukosh")
@click.option("--aoi", default="marlagalla")
@click.option("--layer", required=True)
def pull_bhukosh(aoi: str, layer: str) -> None:
    """Scrape a Bhukosh WMS layer for AOI."""
    click.echo(f"[stub] would pull {layer} for {aoi}")


@cli.command("rtp")
@click.option("--input", "in_tif", required=True)
@click.option("--output", "out_tif", required=True)
@click.option("--inclination", type=float, default=15.0)
@click.option("--declination", type=float, default=-1.0)
def rtp(in_tif: str, out_tif: str, inclination: float, declination: float) -> None:
    """Reduce-to-pole a magnetic anomaly grid."""
    click.echo(f"[stub] would RTP {in_tif} -> {out_tif} with I={inclination} D={declination}")


if __name__ == "__main__":
    cli()
