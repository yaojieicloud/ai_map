# BasemapLayerConfigurationVisualizationReference Property

| BasemapLayerConfigurationVisualizationReference Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a layer to retrieve the configuration from.

            In order for this property to be used, the[ConfigurationSourceType](P_Spotfire_Dxp_Application_Visuals_WaferMap_BasemapLayer_ConfigurationSourceType.md)property must

            be set to[Visualization](T_Spotfire_Dxp_Application_Visuals_WaferMap_ConfigurationSourceType.md).Namespace:[Spotfire.Dxp.Application.Visuals.WaferMap](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public WaferMapLayerVisualization ConfigurationVisualizationReference { get; set; }
```

##### Property Value
Type:[WaferMapLayerVisualization](T_Spotfire_Dxp_Application_Visuals_WaferMap_WaferMapLayerVisualization.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown when the visualization does not belong to the same[WaferMap](T_Spotfire_Dxp_Application_Visuals_WaferMap_WaferMap.md)as this layer, or if the layer is of an unsupported type. |

## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[BasemapLayer Class](T_Spotfire_Dxp_Application_Visuals_WaferMap_BasemapLayer.md)[Spotfire.Dxp.Application.Visuals.WaferMap Namespace](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)