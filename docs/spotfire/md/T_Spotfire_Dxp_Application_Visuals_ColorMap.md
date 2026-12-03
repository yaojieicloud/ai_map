# ColorMap Class

| ColorMap Class | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Class used to map data values to colors in plots.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsColorMapNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use Coloring instead")] public sealed class ColorMap
```

The ColorMap type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Application_Visuals_ColorMap_Count.md) | Gets the number of categories. |
|   | [ItemObject](P_Spotfire_Dxp_Application_Visuals_ColorMap_Item_1.md) | Gets or sets the color for a category. |
|   | [ItemCategoryKey](P_Spotfire_Dxp_Application_Visuals_ColorMap_Item.md) | Gets or sets the color for a category. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Contains](M_Spotfire_Dxp_Application_Visuals_ColorMap_Contains.md) | Determines whether the ColorMap contains a color for a specific category. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [GetCategories](M_Spotfire_Dxp_Application_Visuals_ColorMap_GetCategories.md) | Gets all categories, sorted according to the category. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetColor](M_Spotfire_Dxp_Application_Visuals_ColorMap_TryGetColor.md) | Tries to get the color for a given category, returning true upon success. |
Top
## Remarks

---
This class is basically a dictionary that maps data values, or categories, to specific colors.
## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)