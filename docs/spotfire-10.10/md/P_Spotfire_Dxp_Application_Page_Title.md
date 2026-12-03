# PageTitle Property

| PageTitle Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the page title. If set to a title that is not

            unique, the provided title will be modified in such a way that it

            becomes unique.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Page Class](T_Spotfire_Dxp_Application_Page.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)