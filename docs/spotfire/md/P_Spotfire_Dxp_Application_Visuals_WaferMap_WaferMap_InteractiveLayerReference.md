# WaferMapInteractiveLayerReference Property

| WaferMapInteractiveLayerReference Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the interactive layer, that is, the layer that will respond to user interaction like highlight.Namespace:[Spotfire.Dxp.Application.Visuals.WaferMap](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Layer InteractiveLayerReference { get; set; }
```

##### Property Value
Type:[Layer](T_Spotfire_Dxp_Application_Visuals_Layers_Layer.md)The interactive layer, ornullif none has been set.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown when the layer is not a descendant of this wafer map or cannot be set as interactive. |

## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[WaferMap Class](T_Spotfire_Dxp_Application_Visuals_WaferMap_WaferMap.md)[Spotfire.Dxp.Application.Visuals.WaferMap Namespace](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)