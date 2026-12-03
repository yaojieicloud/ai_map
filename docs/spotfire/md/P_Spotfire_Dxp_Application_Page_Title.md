# PageTitle Property

| PageTitle Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the page title. If set to a title that is not

            unique, the provided title will be modified in such a way that it

            becomes unique.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public string Title { get; set; }
```

##### Property Value
Type:StringThe title of the page.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | when set tonull. |
| ArgumentException | when set to an empty string or a string that only contains whitespace characters. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Page Class](T_Spotfire_Dxp_Application_Page.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)