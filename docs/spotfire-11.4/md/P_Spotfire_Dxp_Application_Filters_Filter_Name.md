# FilterName Property

| FilterName Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the name of this filter. The filter name is the same as the name of the referenced data column.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public string Name { get; set; }
```

##### Property Value
Type:StringThe name of this filter which is unique among all filters.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | the property is set tonull. |
| ArgumentException | the property is set to an empty string or a string that contains whitespaces only. Also thrown if the property is set to a value that is not unique (that is, a value that is currently in use by another filter). |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Filter Class](T_Spotfire_Dxp_Application_Filters_Filter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)