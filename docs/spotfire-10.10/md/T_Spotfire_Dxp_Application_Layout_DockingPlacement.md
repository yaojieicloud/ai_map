# DockingPlacement Class

| DockingPlacement Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
The docking placement of a[Panel](T_Spotfire_Dxp_Application_Panel.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.LayoutDockingPlacementNamespace:[Spotfire.Dxp.Application.Layout](N_Spotfire_Dxp_Application_Layout.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(9, 0)] public sealed class DockingPlacement : ISerializable
```

The DockingPlacement type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DockingPlacement](M_Spotfire_Dxp_Application_Layout_DockingPlacement__ctor.md) | Initializes a new instance of the DockingPlacement class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Index](P_Spotfire_Dxp_Application_Layout_DockingPlacement_Index.md) | Gets the index of the Panel instance in the PanelRegion. An index of 0 indicates the topmost panel in Left and Right regions, and the leftmost panel in the Bottom region. |
|   | [Region](P_Spotfire_Dxp_Application_Layout_DockingPlacement_Region.md) | Gets the region. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Application_Layout_DockingPlacement_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Implements ISerializable. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Layout Namespace](N_Spotfire_Dxp_Application_Layout.md)