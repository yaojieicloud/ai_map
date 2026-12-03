# SingleValueColumnFilterValue Property

| SingleValueColumnFilterValue Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the filtered value.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[SingleValueColumnFilter Class](T_Spotfire_Dxp_Application_Filters_SingleValueColumnFilter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)