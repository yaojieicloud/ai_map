# MapChartLayerIncludeInResetViewExtent Property

| MapChartLayerIncludeInResetViewExtent Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a value indicating whether this layer's extent should be taken into account when resetting view extent.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public virtual bool IncludeInResetViewExtent { get; set; }
```

##### Property Value
Type:BooleanA value indicating whether this layer's extent should be taken into account when resetting view extent.
## Remarks

---
Tile and Wms layers are always false. Setting the property on these layers is always ignored.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[MapChartLayer Class](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)