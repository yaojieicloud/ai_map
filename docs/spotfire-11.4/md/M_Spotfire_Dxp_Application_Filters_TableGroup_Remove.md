# TableGroupRemove Method (FilterSubGroup)

| TableGroupRemove Method (FilterSubGroup) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes the specified subgroup from this group. If the filter is not a member of this

            group, it will not be removed.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TableGroup Class](T_Spotfire_Dxp_Application_Filters_TableGroup.md)Remove Overload[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)