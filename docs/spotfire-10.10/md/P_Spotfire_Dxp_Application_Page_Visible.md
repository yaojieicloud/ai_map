# PageVisible Property

| PageVisible Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets a value indicating whether this[Page](T_Spotfire_Dxp_Application_Page.md)is visible.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool Visible { get; set; }
```

##### Property Value
Type:Boolean
## Remarks

---

Only pages that are visible are shown when a Spotfire analysis is used in "Viewing" mode and only the visible pages are included by default when exporting to PDF. An IronPython script or action can still be used to navigate to a hidden (the Visible property set to false) page in "Viewing" mode.

When a Spotfire analysis is used in "Editing" mode all pages are shown in the page navigation, but pages with the Visible property set to false are indicated.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7
## See Also

---

##### Reference
[Page Class](T_Spotfire_Dxp_Application_Page.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)