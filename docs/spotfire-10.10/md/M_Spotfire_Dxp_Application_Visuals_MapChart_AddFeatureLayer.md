# MapChartAddFeatureLayer Method

| MapChartAddFeatureLayer Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a feature layer from a table.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public FeatureLayer AddFeatureLayer( DataTable featureTable )
```

##### Parameters
featureTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)A data table containing map data.
##### Return Value
Type:[FeatureLayer](T_Spotfire_Dxp_Application_Visuals_FeatureLayer.md)A newly created feature layer.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If the map chart already contains a[FeatureLayer](T_Spotfire_Dxp_Application_Visuals_FeatureLayer.md)or a[PictureLayer](T_Spotfire_Dxp_Application_Visuals_PictureLayer.md) |

## Remarks

---
The returned layer is one of[PolygonLayer](T_Spotfire_Dxp_Application_Visuals_PolygonLayer.md),[LineLayer](T_Spotfire_Dxp_Application_Visuals_LineLayer.md)and[PointLayer](T_Spotfire_Dxp_Application_Visuals_PointLayer.md)depending on the table content. 

            It is not possible to add more than one feature layer.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[MapChart Class](T_Spotfire_Dxp_Application_Visuals_MapChart.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)