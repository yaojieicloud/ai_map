# MapChartLayerIncludeInResetViewExtent Property

| MapChartLayerIncludeInResetViewExtent Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets a value indicating whether this layer's extent should be taken into account when resetting view extent.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[MapChartLayer Class](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)