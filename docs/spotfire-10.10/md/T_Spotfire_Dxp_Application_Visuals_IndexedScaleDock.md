# IndexedScaleDock Class

| IndexedScaleDock Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Controls where an individual scale is displayed.

            An indexed property gives finer grained control of some settings of a visualization

            when[IndividualScaling](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_IndividualScaling.md)is set totrue.

            How to index an indexed property depends on the value

            of[IndividualScalingMode](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_IndividualScalingMode.md).

            If[IndividualScalingMode](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_IndividualScalingMode.md)is set to[Color](T_Spotfire_Dxp_Application_Visuals_IndividualScalingMode.md)then indexed properties are indexed using values

            from the color axis. Some indexed properties cannot be indexed in this case and the root value

            should then be used.

            If[IndividualScalingMode](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_IndividualScalingMode.md)is set to[Trellis](T_Spotfire_Dxp_Application_Visuals_IndividualScalingMode.md)then indexed properties are indexed using values

            from the applicable trellis axis. Some indexed properties cannot be indexed in this case and the root value

            should then be used.

            If[IndividualScalingMode](P_Spotfire_Dxp_Application_Visuals_ScaleAxisBase_IndividualScalingMode.md)is set to[Dual](T_Spotfire_Dxp_Application_Visuals_IndividualScalingMode.md)then most indexed properties are indexed using values

            from[ScaleDock](T_Spotfire_Dxp_Application_Visuals_ScaleDock.md). However,[IndexedDock](P_Spotfire_Dxp_Application_Visuals_Scale_IndexedDock.md)is indexed using values from the color axis.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsIndexedScaleDockNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public class IndexedScaleDock
```

The IndexedScaleDock type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ItemObject](P_Spotfire_Dxp_Application_Visuals_IndexedScaleDock_Item_1.md) | Gets or sets the value corresponding to the key. |
|   | [ItemCategoryKey](P_Spotfire_Dxp_Application_Visuals_IndexedScaleDock_Item.md) | Gets or sets the value corresponding to the key. |
|   | [RootValue](P_Spotfire_Dxp_Application_Visuals_IndexedScaleDock_RootValue.md) | Gets or sets the root value for the indexed property. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Clear](M_Spotfire_Dxp_Application_Visuals_IndexedScaleDock_Clear.md) | Clears all values except the root value. |
|   | [Contains(Object)](M_Spotfire_Dxp_Application_Visuals_IndexedScaleDock_Contains_1.md) | Check if the dictionary for the indexed property contains a key. |
|   | [Contains(CategoryKey)](M_Spotfire_Dxp_Application_Visuals_IndexedScaleDock_Contains.md) | Check if the dictionary for the indexed property contains a key. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)