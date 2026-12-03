# WaferMapTrellisLayerReference Property

| WaferMapTrellisLayerReference Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the trellis layer, that is, the layer that will control trellising.Namespace:[Spotfire.Dxp.Application.Visuals.WaferMap](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public VisualizationLayer TrellisLayerReference { get; set; }
```

##### Property Value
Type:[VisualizationLayer](T_Spotfire_Dxp_Application_Visuals_Layers_VisualizationLayer.md)The trellis layer, ornullif none has been set.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown when the layer is not a descendant of this wafer map, or is not a supported wafer map layer type. |

## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[WaferMap Class](T_Spotfire_Dxp_Application_Visuals_WaferMap_WaferMap.md)[Spotfire.Dxp.Application.Visuals.WaferMap Namespace](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)