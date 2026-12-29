# Processing Methodology: Kanha National Park

1. Retrieved the NTCA KML archive from the public NTCA DSS page.
2. Selected the source feature named `Kanha` and preserved the original ZIP archive.
3. Converted the source polygon coordinates to GeoJSON and a coordinate CSV without changing the coordinates.
4. Preserved the KML representation for Google Earth compatibility.
5. Checked that the polygon ring is closed and all coordinates fall within longitude/latitude ranges.
6. Estimated area and perimeter from the source EPSG:4326 coordinates using spherical geodesic calculations.

No topological repair, simplification, or reprojection was applied. Area comparison is a screening check, not final validation. Final approval requires review against current Madhya Pradesh Forest Department boundary data and a GIS topology check.
