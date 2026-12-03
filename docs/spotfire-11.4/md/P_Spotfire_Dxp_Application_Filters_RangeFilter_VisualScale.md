# RangeFilterVisualScale Property

| RangeFilterVisualScale Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the current scale transformation of the filter.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[RangeFilter Class](T_Spotfire_Dxp_Application_Filters_RangeFilter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)