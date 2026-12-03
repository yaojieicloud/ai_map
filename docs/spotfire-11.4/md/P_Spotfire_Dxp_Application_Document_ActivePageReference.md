# DocumentActivePageReference Property

| DocumentActivePageReference Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the currently active[Page](T_Spotfire_Dxp_Application_Page.md).
Note: This property can return null, but cannot be set to null.
Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public Page ActivePageReference { get; set; }
```

##### Property Value
Type:[Page](T_Spotfire_Dxp_Application_Page.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | the property is set to a[Page](T_Spotfire_Dxp_Application_Page.md)that currently does not exist in the[Pages](P_Spotfire_Dxp_Application_Document_Pages.md)collection. |
| ArgumentNullException | the property is set tonull. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Document Class](T_Spotfire_Dxp_Application_Document.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)