# IndexedLabelOrientation Class

| IndexedLabelOrientation Class | Spotfire 15.1 API Reference |
| --- | --- |
Indexed property of the type[LabelOrientation](T_Spotfire_Dxp_Application_Visuals_LabelOrientation.md).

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
SystemObjectSpotfire.Dxp.Application.VisualsIndexedLabelOrientationNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public class IndexedLabelOrientation
```

The IndexedLabelOrientation type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ItemObject](P_Spotfire_Dxp_Application_Visuals_IndexedLabelOrientation_Item_1.md) | Gets or sets the value corresponding to the key. |
|   | [ItemCategoryKey](P_Spotfire_Dxp_Application_Visuals_IndexedLabelOrientation_Item.md) | Gets or sets the value corresponding to the key. |
|   | [RootValue](P_Spotfire_Dxp_Application_Visuals_IndexedLabelOrientation_RootValue.md) | Get or sets the root value. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Clear](M_Spotfire_Dxp_Application_Visuals_IndexedLabelOrientation_Clear.md) | Clears all values except the root value. |
|   | [Contains(Object)](M_Spotfire_Dxp_Application_Visuals_IndexedLabelOrientation_Contains_1.md) | Check if the dictionary for the indexed property contains a key. |
|   | [Contains(CategoryKey)](M_Spotfire_Dxp_Application_Visuals_IndexedLabelOrientation_Contains.md) | Check if the dictionary for the indexed property contains a key. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)