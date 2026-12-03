# DockingPlacement Class

| DockingPlacement Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
The docking placement of a[Panel](T_Spotfire_Dxp_Application_Panel.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.LayoutDockingPlacementNamespace:[Spotfire.Dxp.Application.Layout](N_Spotfire_Dxp_Application_Layout.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Layout Namespace](N_Spotfire_Dxp_Application_Layout.md)