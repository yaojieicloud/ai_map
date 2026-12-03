# CheckBoxFilterUncheck Method

| CheckBoxFilterUncheck Method | Spotfire 15.1 API Reference |
| --- | --- |
Unchecks the checkbox forvalue.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Uncheck( Object value )
```

##### Parameters
valueType:SystemObjectThe value to uncheck.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If thevaluehas a type different from the[Values](P_Spotfire_Dxp_Application_Filters_CheckBoxFilter_Values.md)of this filter. |

## Remarks

---
To uncheck all values, use the[UncheckAll](M_Spotfire_Dxp_Application_Filters_CheckBoxFilter_UncheckAll.md)method. It has better performance than a large number

            of consecutive calls to this method.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CheckBoxFilter Class](T_Spotfire_Dxp_Application_Filters_CheckBoxFilter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)