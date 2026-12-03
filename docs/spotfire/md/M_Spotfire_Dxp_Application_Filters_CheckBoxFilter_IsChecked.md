# CheckBoxFilterIsChecked Method

| CheckBoxFilterIsChecked Method | Spotfire 15.1 API Reference |
| --- | --- |
Determines whether the specified value is checked.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool IsChecked( Object value )
```

##### Parameters
valueType:SystemObjectThe value.
##### Return Value
Type:Booleantrueif the specified value is checked; otherwise,false.

            If the specified value is not among the available[Values](P_Spotfire_Dxp_Application_Filters_CheckBoxFilter_Values.md)of this filter,falseis returned.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If thevaluehas a type different from the[Values](P_Spotfire_Dxp_Application_Filters_CheckBoxFilter_Values.md)of this filter. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CheckBoxFilter Class](T_Spotfire_Dxp_Application_Filters_CheckBoxFilter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)