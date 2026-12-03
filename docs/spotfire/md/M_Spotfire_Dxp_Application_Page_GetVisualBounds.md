# PageGetVisualBounds Method (Visual)

| PageGetVisualBounds Method (Visual) | Spotfire 15.1 API Reference |
| --- | --- |
Gets the bounds of a visual in the user interface.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Rectangle GetVisualBounds( Visual visual )
```

##### Parameters
visualType:[Spotfire.Dxp.ApplicationVisual](T_Spotfire_Dxp_Application_Visual.md)The[Visual](T_Spotfire_Dxp_Application_Visual.md)to get the bounds for.
##### Return Value
Type:RectangleCurrent bounds.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifvisualisnull. |
| ArgumentException | Ifvisualis not part of the Visuals collection on this page. |

## Remarks

---
This methods gets the current bounds of a visual in the user interface.

            In order to get a reliable and up to date result from this method, the user 

            interface must be allowed to run its layout code. This can be forced 

            by setting the ActivePageReference property on the[document](T_Spotfire_Dxp_Application_Document.md).
If no user interface is present, or if the user interface has not displayed this visual yet, the method returns Rectangle.Empty.

The rectangle is relative to the visualization area of a page. It is not adjusted for margins.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Page Class](T_Spotfire_Dxp_Application_Page.md)GetVisualBounds Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)