# RangeFilterVisualScale Property

| RangeFilterVisualScale Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the current scale transformation of the filter.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public VisualScale VisualScale { get; set; }
```

##### Property Value
Type:[VisualScale](T_Spotfire_Dxp_Application_Filters_VisualScale.md)The current scale transformation of the filter. Defaults to[Linear](T_Spotfire_Dxp_Application_Filters_VisualScale.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | the property is set to a value that is not part of theVisualScaleenumeration. |
| ArgumentOutOfRangeException | the property is set to a value that is not valid for this filter. Query[ValidVisualScales](P_Spotfire_Dxp_Application_Filters_RangeFilter_ValidVisualScales.md)for valid scales. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[RangeFilter Class](T_Spotfire_Dxp_Application_Filters_RangeFilter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)