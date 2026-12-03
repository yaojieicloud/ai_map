# ShapeMap3D Class

| ShapeMap3D Class | Spotfire 15.1 API Reference |
| --- | --- |
Class used to map data values to shapes in a[3D scatter plot](T_Spotfire_Dxp_Application_Visuals_ScatterPlot3D.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsShapeMap3DNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class ShapeMap3D
```

The ShapeMap3D type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Categories](P_Spotfire_Dxp_Application_Visuals_ShapeMap3D_Categories.md) | Gets all categories. |
|   | [Count](P_Spotfire_Dxp_Application_Visuals_ShapeMap3D_Count.md) | Gets the number of categories. |
|   | [ItemObject](P_Spotfire_Dxp_Application_Visuals_ShapeMap3D_Item_1.md) | Gets or sets the shape for a category. |
|   | [ItemCategoryKey](P_Spotfire_Dxp_Application_Visuals_ShapeMap3D_Item.md) | Gets or sets the shape for a category. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Contains](M_Spotfire_Dxp_Application_Visuals_ShapeMap3D_Contains.md) | Determines whether the ShapeMap3D contains a shape for a specific category. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetShape](M_Spotfire_Dxp_Application_Visuals_ShapeMap3D_TryGetShape.md) | Tries to get the shape for a given category, returning true upon success. |
Top
## Remarks

---
This class is basically a dictionary that maps data values, or categories, to specific shapes.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)