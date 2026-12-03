# TableGroupAddNewSubGroup Method

| TableGroupAddNewSubGroup Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a new filter group with the given name as a subgroup of this

            group. The new group is added to the end of the list of members of

            this group.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public FilterSubGroup AddNewSubGroup( string name )
```

##### Parameters
nameType:SystemStringThe name of the new group to create. Note that

            this name must be unique within this[TableGroup](T_Spotfire_Dxp_Application_Filters_TableGroup.md).
##### Return Value
Type:[FilterSubGroup](T_Spotfire_Dxp_Application_Filters_FilterSubGroup.md)The newly created group.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | nameisnull. |
| ArgumentException | nameis an empty string or it is not unique. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TableGroup Class](T_Spotfire_Dxp_Application_Filters_TableGroup.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)