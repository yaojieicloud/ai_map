# CheckBoxFilterUncheck Method

| CheckBoxFilterUncheck Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Unchecks the checkbox forvalue.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CheckBoxFilter Class](T_Spotfire_Dxp_Application_Filters_CheckBoxFilter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)