# DieLayerVisualizationConfigurationSourceType Property

| DieLayerVisualizationConfigurationSourceType Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the wafer configuration source type.

            When set to[Column](T_Spotfire_Dxp_Application_Visuals_WaferMap_ConfigurationSourceType.md), the[ConfigurationByAxis](P_Spotfire_Dxp_Application_Visuals_WaferMap_DieLayerVisualization_ConfigurationByAxis.md)will

            be used to look up names of wafer configurations.

            When set to[Predefined](T_Spotfire_Dxp_Application_Visuals_WaferMap_ConfigurationSourceType.md), the[ConfigurationId](P_Spotfire_Dxp_Application_Visuals_WaferMap_DieLayerVisualization_ConfigurationId.md)property

            will be used to look up a single wafer configuration.Namespace:[Spotfire.Dxp.Application.Visuals.WaferMap](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ConfigurationSourceType ConfigurationSourceType { get; set; }
```

##### Property Value
Type:[ConfigurationSourceType](T_Spotfire_Dxp_Application_Visuals_WaferMap_ConfigurationSourceType.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown when set to[Visualization](T_Spotfire_Dxp_Application_Visuals_WaferMap_ConfigurationSourceType.md). |

## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[DieLayerVisualization Class](T_Spotfire_Dxp_Application_Visuals_WaferMap_DieLayerVisualization.md)[Spotfire.Dxp.Application.Visuals.WaferMap Namespace](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)