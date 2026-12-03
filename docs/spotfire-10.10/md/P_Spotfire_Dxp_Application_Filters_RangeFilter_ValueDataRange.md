# RangeFilterValueDataRange Property

| RangeFilterValueDataRange Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets this range filter's min and max value.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public ValueRange ValueDataRange { get; set; }
```

##### Property Value
Type:[ValueRange](T_Spotfire_Dxp_Application_Filters_ValueRange.md)A[ValueRange](P_Spotfire_Dxp_Application_Filters_RangeFilter_ValueRange.md)that defines the range within which the

            filter operates. Defaults to the full range.
When set to an invalid range, this property defaults to the full range.

## Remarks

---
When the ValueDataRange is tightened, the[ValueRange](P_Spotfire_Dxp_Application_Filters_RangeFilter_ValueRange.md)is tightened equally to match the ValueDataRange. The ValueRange is

            however not set to the High and Low end-point values.
The Range Filter visually represents custom value ranges that are less/greater that the default range with three dots.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[RangeFilter Class](T_Spotfire_Dxp_Application_Filters_RangeFilter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)