# MarkerLayerVisualizationMarkerClass Property

| MarkerLayerVisualizationMarkerClass Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the class type of the markers in this marker layer visualization.

            Using this property the markers can be switched between simple 

            markers, tiled markers and separate charts (for example pies).Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public MarkerClass MarkerClass { get; set; }
```

##### Property Value
Type:[MarkerClass](T_Spotfire_Dxp_Application_Visuals_MarkerClass.md)The class for the markers in this marker layer visualization.

            Defaults to[Simple](T_Spotfire_Dxp_Application_Visuals_MarkerClass.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if set to a value that is not member of theMarkerClassenumeration. |

## Remarks

---
When set to[Tile](T_Spotfire_Dxp_Application_Visuals_MarkerClass.md)the[ShapeAxis](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_ShapeAxis.md)and the[SizeAxis](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_SizeAxis.md)will be ignored.

            When set to[Chart](T_Spotfire_Dxp_Application_Visuals_MarkerClass.md)the[ShapeAxis](P_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization_ShapeAxis.md)will be ignored.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[MarkerLayerVisualization Class](T_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)