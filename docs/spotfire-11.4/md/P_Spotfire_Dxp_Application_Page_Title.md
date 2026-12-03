# PageTitle Property

| PageTitle Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the page title. If set to a title that is not

            unique, the provided title will be modified in such a way that it

            becomes unique.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Page Class](T_Spotfire_Dxp_Application_Page.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)