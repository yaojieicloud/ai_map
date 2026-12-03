# TreemapHierarchyAxisZoomPath Property

| TreemapHierarchyAxisZoomPath Property | Spotfire 15.1 API Reference |
| --- | --- |
Set of gets the zoom path.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public CategoryKey ZoomPath { get; set; }
```

##### Property Value
Type:[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | if trying to set this property tonull. |

## Remarks

---
The default value for this property is an empty[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md),

            which means there is no zooming. To zoom into the the treemap, set this property

            to a category key referring to values in the hierarchy.
## Examples

---
The following code snippet shows how to zoom into a hypothetical Country/State/City hierarchy.C#
```csharp
treemap.HierarchyAxis.ZoomPath = new CategoryKey("United States", "Florida");
```

Checking if the treemap is zooming.
C#
```csharp
bool isZooming = !treemap.HierarchyAxis.ZoomPath.Equals(new CategoryKey());
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TreemapHierarchyAxis Class](T_Spotfire_Dxp_Application_Visuals_TreemapHierarchyAxis.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)