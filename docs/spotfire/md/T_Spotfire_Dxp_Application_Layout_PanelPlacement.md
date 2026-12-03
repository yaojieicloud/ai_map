# PanelPlacement Class

| PanelPlacement Class | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
The docking placement of a[Panel](T_Spotfire_Dxp_Application_Panel.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.LayoutPanelPlacementNamespace:[Spotfire.Dxp.Application.Layout](N_Spotfire_Dxp_Application_Layout.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(3, 0)] [ObsoleteAttribute("Use DockingPlacement(PanelRegion, int) and PanelState instead.")] public sealed class PanelPlacement : ISerializable
```

The PanelPlacement type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [PanelPlacement](M_Spotfire_Dxp_Application_Layout_PanelPlacement__ctor.md) | Initializes a new instance of the PanelPlacement class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Index](P_Spotfire_Dxp_Application_Layout_PanelPlacement_Index.md) | Gets the index of the Panel instance in the PanelRegion. An index of 0 indicates the topmost panel in Left and Right regions, and the leftmost panel in the Bottom region. |
|   | [IsDocked](P_Spotfire_Dxp_Application_Layout_PanelPlacement_IsDocked.md) | Gets a value indicating whether this Panel is docked. |
|   | [Region](P_Spotfire_Dxp_Application_Layout_PanelPlacement_Region.md) | Gets the region. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Application_Layout_PanelPlacement_GetObjectData.md) | Implements ISerializable. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Layout Namespace](N_Spotfire_Dxp_Application_Layout.md)