# MapChartLayerIncludeInResetViewExtent Property

| MapChartLayerIncludeInResetViewExtent Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets a value indicating whether this layer's extent should be taken into account when resetting view extent.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[MapChartLayer Class](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)