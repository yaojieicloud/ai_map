# MapChartTrellisLayerReference Property

| MapChartTrellisLayerReference Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the trellis layer, that is, the data layer that will control trellising.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public MapChartDataLayer TrellisLayerReference { get; set; }
```

##### Property Value
Type:[MapChartDataLayer](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartDataLayer.md)The trellis layer, ornullif none has been set.
## Remarks

---
Data layers can be configured to adapt to the trellising of the main trellis layer.

            To enable trellising on an additional layer set the[TrellisingFollowsMainLayer](P_Spotfire_Dxp_Application_Visuals_Maps_LayerVisualization_TrellisingFollowsMainLayer.md)property of the visualization associated with the layer.
## Examples

---
C#
```csharp
var dataLayer = mapChart.Layers[1] as MapChartDataLayer; dataLayer.Visualization.TrellisingFollowsMainLayer = true;
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[MapChart Class](T_Spotfire_Dxp_Application_Visuals_Maps_MapChart.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)