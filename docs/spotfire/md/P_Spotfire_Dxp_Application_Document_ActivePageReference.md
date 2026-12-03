# DocumentActivePageReference Property

| DocumentActivePageReference Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the currently active[Page](T_Spotfire_Dxp_Application_Page.md).
Note: This property can return null, but cannot be set to null.
Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Document Class](T_Spotfire_Dxp_Application_Document.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)