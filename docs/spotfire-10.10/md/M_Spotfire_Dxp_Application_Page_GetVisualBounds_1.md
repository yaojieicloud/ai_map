# PageGetVisualBounds Method (Visual, Rectangle)

| PageGetVisualBounds Method (Visual, Rectangle) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the bounds of a visual given a rectangle defining a visualization area.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public Rectangle GetVisualBounds( Visual visual, Rectangle visualizationAreaBounds )
```

##### Parameters
visualType:[Spotfire.Dxp.ApplicationVisual](T_Spotfire_Dxp_Application_Visual.md)A visual.visualizationAreaBoundsType:System.DrawingRectangleA rectangle defining a visualization area.
##### Return Value
Type:RectangleThe bounds the visual would have, given the bounds of a visualization area.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifvisualisnull. |
| ArgumentException | Ifvisualis not part of the Visuals collection on this page, orvisualizationAreaBoundsdoes not have positive width or height. |

## Remarks

---
This method can be used together with the[Visual.Render](M_Spotfire_Dxp_Application_Visual_RenderAsync.md)method to render the visuals 

            on a page using the current page layout, but with a different visualization area size.
The returned rectangle is not adjusted for margins.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Page Class](T_Spotfire_Dxp_Application_Page.md)GetVisualBounds Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)