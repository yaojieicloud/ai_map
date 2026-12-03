# TableGroupRemove Method (FilterSubGroup)

| TableGroupRemove Method (FilterSubGroup) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Removes the specified subgroup from this group. If the filter is not a member of this

            group, it will not be removed.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[TableGroup Class](T_Spotfire_Dxp_Application_Filters_TableGroup.md)Remove Overload[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)