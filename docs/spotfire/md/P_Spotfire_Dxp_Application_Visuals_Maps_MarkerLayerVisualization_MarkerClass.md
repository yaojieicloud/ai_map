# MarkerLayerVisualizationMarkerClass Property

| MarkerLayerVisualizationMarkerClass Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the class type of the markers in this marker layer visualization.

            Using this property the markers can be switched between simple 

            markers, tiled markers and separate charts (for example pies).Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[MarkerLayerVisualization Class](T_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)