# ILegendOwner Interface

| ILegendOwner Interface | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Interface used for legend integration in the TIBCO Spotfire Web Player.
            If a[CustomVisualization](T_Spotfire_Dxp_Application_Extension_CustomVisualization.md)or a[CustomVisual](T_Spotfire_Dxp_Application_Extension_CustomVisual.md)implements this interface,
            the Web Player will display a button in the visualization title bar to show or hide the legend.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public interface ILegendOwner
```

The ILegendOwner type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [LegendVisible](P_Spotfire_Dxp_Application_Extension_ILegendOwner_LegendVisible.md) | Gets or sets a value indicating whether the legend should be visible or not. |
|   | [LegendVisibleTrigger](P_Spotfire_Dxp_Application_Extension_ILegendOwner_LegendVisibleTrigger.md) | Gets a trigger that fires when legend visibility changes. |
Top
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)