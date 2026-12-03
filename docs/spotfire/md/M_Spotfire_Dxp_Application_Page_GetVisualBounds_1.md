# PageGetVisualBounds Method (Visual, Rectangle)

| PageGetVisualBounds Method (Visual, Rectangle) | Spotfire 15.1 API Reference |
| --- | --- |
Gets the bounds of a visual given a rectangle defining a visualization area.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Page Class](T_Spotfire_Dxp_Application_Page.md)GetVisualBounds Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)