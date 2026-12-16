# SpaceEstate original assets
The demonstration geometry implemented in source, concept render images, equirectangular interior visualization and reusable sample interior GLB were generated for this project. They are fictional design concepts; they do not represent actual marketed properties. No third-party real estate models, proprietary platform source, brand marks or copied interface designs are included. Third-party dependencies have their own licenses.

## Real terrain study (Kadiri / Oravoy)

`public/images/kadiri-aerial.webp` and `public/images/kadiri/tile-*.webp` are cropped, reprojected and compressed derivatives of
[OpenAerialMap: Kadiri_Grid_1_6](https://api.imagery.hotosm.org/stac/collections/openaerialmap/items/66a2243c908b0f0001cd94c8),
captured 11 January 2023. Attribution: PRASANNA / Gudala Laxmi Prasanna, contributor to the Open Imagery Network/OpenAerialMap.
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
The cropped bounds are 78.2268 E, 13.9672 N, 78.2286 E, 13.9687 N.
The source is a historical orthomosaic, not a property listing.

`src/kadiri-terrain.json` contains adapted elevation samples obtained from
[Copernicus DEM GLO-30](https://api.imagery.hotosm.org/stac/collections/cop-dem-glo-30/items/Copernicus_DSM_COG_10_N13_00_E078_00_DEM).
Produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.
The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30.
[Licence](https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf).
Resampled and rendered for visualization; no legal survey or property boundary is represented. No endorsement by any imagery or data provider is implied.
