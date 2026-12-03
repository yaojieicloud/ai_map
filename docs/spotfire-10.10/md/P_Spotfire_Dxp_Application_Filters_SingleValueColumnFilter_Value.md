# SingleValueColumnFilterValue Property

| SingleValueColumnFilterValue Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the filtered value.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public Object Value { get; set; }
```

##### Property Value
Type:Object
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | if set tonull. |
| ArgumentOutOfRangeException | if set to a new value not of the same type as the column. |

## Remarks

---
Setting this property to[Empty](T_Spotfire_Dxp_Application_Filters_ItemFiltering.md)when the filter column does not have empty values will have no effect.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[SingleValueColumnFilter Class](T_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)