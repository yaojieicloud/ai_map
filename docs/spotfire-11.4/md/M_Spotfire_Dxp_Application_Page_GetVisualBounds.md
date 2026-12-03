# PageGetVisualBounds Method (Visual)

| PageGetVisualBounds Method (Visual) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the bounds of a visual in the user interface.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Page Class](T_Spotfire_Dxp_Application_Page.md)GetVisualBounds Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)