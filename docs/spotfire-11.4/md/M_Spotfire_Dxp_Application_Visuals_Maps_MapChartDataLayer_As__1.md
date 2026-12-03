# MapChartDataLayerAsT Method

| MapChartDataLayerAsT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the layer visualization as the specified type, ornullif the layer visualization is of another type.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public T As<T>() where T : LayerVisualization
```

##### Type Parameters
TThe layer visualization type. Must inherit from[LayerVisualization](T_Spotfire_Dxp_Application_Visuals_Maps_LayerVisualization.md).
##### Return Value
Type:TThe layer visualization as the specified type, ornullif the layer visualization is of another type.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[MapChartDataLayer Class](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartDataLayer.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)