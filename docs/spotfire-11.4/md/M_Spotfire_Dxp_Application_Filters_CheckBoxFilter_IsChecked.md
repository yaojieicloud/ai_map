# CheckBoxFilterIsChecked Method

| CheckBoxFilterIsChecked Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Determines whether the specified value is checked.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CheckBoxFilter Class](T_Spotfire_Dxp_Application_Filters_CheckBoxFilter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)