# ILegendOwner Interface

| ILegendOwner Interface | Spotfire 15.1 API Reference |
| --- | --- |
Interface used for legend integration in the Spotfire Web Player.
            If a[CustomVisualization](T_Spotfire_Dxp_Application_Extension_CustomVisualization.md)or a[CustomVisual](T_Spotfire_Dxp_Application_Extension_CustomVisual.md)implements this interface,
            the Web Player will display a button in the visualization title bar to show or hide the legend.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)