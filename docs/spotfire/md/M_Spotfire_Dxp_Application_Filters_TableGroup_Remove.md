# TableGroupRemove Method (FilterSubGroup)

| TableGroupRemove Method (FilterSubGroup) | Spotfire 15.1 API Reference |
| --- | --- |
Removes the specified subgroup from this group. If the filter is not a member of this

            group, it will not be removed.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Remove( FilterSubGroup subGroup )
```

##### Parameters
subGroupType:[Spotfire.Dxp.Application.FiltersFilterSubGroup](T_Spotfire_Dxp_Application_Filters_FilterSubGroup.md)The sub group to remove.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | subGroupis not empty (that is, it contains one or more filters or ifsubGroupis the current object. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TableGroup Class](T_Spotfire_Dxp_Application_Filters_TableGroup.md)Remove Overload[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)