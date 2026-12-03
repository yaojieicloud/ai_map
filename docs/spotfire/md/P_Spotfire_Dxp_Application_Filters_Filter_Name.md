# FilterName Property

| FilterName Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the name of this filter. The filter name is the same as the name of the referenced data column.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Filter Class](T_Spotfire_Dxp_Application_Filters_Filter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)