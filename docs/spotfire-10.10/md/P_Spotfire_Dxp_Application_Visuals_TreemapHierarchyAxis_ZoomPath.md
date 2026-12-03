# TreemapHierarchyAxisZoomPath Property

| TreemapHierarchyAxisZoomPath Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Set of gets the zoom path.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[TreemapHierarchyAxis Class](T_Spotfire_Dxp_Application_Visuals_TreemapHierarchyAxis.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)