# ShapeMap Class

| ShapeMap Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Class used to map data values to[shapes](T_Spotfire_Dxp_Application_Visuals_MarkerShape.md)in a[scatter plot](T_Spotfire_Dxp_Application_Visuals_ScatterPlot.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsShapeMapNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class ShapeMap
```

The ShapeMap type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Application_Visuals_ShapeMap_Count.md) | Gets the number of categories. |
|   | [ItemObject](P_Spotfire_Dxp_Application_Visuals_ShapeMap_Item_1.md) | Gets or sets the shape for a category. |
|   | [ItemCategoryKey](P_Spotfire_Dxp_Application_Visuals_ShapeMap_Item.md) | Gets or sets the shape for a category. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Contains](M_Spotfire_Dxp_Application_Visuals_ShapeMap_Contains.md) | Determines whether the ShapeMap contains a shape for a specific category. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [GetCategories](M_Spotfire_Dxp_Application_Visuals_ShapeMap_GetCategories.md) | Gets all categories, sorted according to the category. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetShape](M_Spotfire_Dxp_Application_Visuals_ShapeMap_TryGetShape.md) | Tries to get the shape for a given category, returning true upon success. |
Top
## Remarks

---
This class is basically a dictionary that maps data values, or categories, to specific shapes.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)