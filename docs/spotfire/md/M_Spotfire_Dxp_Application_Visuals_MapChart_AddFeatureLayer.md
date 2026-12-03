# MapChartAddFeatureLayer Method

| MapChartAddFeatureLayer Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a feature layer from a table.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[MapChart Class](T_Spotfire_Dxp_Application_Visuals_MapChart.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)