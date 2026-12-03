# PageGetVisualBounds Method (Visual)

| PageGetVisualBounds Method (Visual) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the bounds of a visual in the user interface.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Page Class](T_Spotfire_Dxp_Application_Page.md)GetVisualBounds Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)