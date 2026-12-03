# PageGetVisualizationAreaSize Method

| PageGetVisualizationAreaSize Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the size of the visualization area in the user interface.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public Size GetVisualizationAreaSize()
```

##### Return Value
Type:SizeThe size of the visualization area in pixels.
## Remarks

---
All the visuals are displayed in the visualization area

            at the center of the page. The panels are docked to the sides around the visualization area.
The size of the visualization area is controlled by the user interface. In order to get a reliable and up to date result from this method, the user interface must be allowed to run its layout code. This can be forced by setting the ActivePageReference property on the document.

If the application has no running user interface, this method returns Size.Empty.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Page Class](T_Spotfire_Dxp_Application_Page.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)