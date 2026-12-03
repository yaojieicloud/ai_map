# ColorMap Class

| ColorMap Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Class used to map data values to colors in plots.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsColorMapNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [GetCategories](M_Spotfire_Dxp_Application_Visuals_ColorMap_GetCategories.md) | Gets all categories, sorted according to the category. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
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
Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)