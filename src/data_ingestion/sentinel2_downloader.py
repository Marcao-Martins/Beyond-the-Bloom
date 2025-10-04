from typing import Optional

def download_sentinel2(aoi_geojson_path: str, start_date: str, end_date: str, output_dir: str, 
                       max_cloud: int = 20, tiles: Optional[list[str]] = None) -> None:
    """Stub para download de imagens Sentinel-2.

    Este stub documenta a interface; a implementação real pode usar APIs como Google Cloud Public Datasets,
    sentinelhub-py, Earth Engine, ou STAC (pystac-client). O objetivo é manter a assinatura estável
    para integração no pipeline (DVC).
    """
    raise NotImplementedError("Implementar integração com provedor de dados Sentinel-2/STAC")


