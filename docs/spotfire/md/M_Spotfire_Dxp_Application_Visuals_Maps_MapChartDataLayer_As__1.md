# MapChartDataLayerAsT Method

| MapChartDataLayerAsT Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the layer visualization as the specified type, ornullif the layer visualization is of another type.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[MapChartDataLayer Class](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartDataLayer.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)