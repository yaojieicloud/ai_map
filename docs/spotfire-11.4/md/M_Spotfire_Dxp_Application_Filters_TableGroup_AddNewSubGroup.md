# TableGroupAddNewSubGroup Method

| TableGroupAddNewSubGroup Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a new filter group with the given name as a subgroup of this

            group. The new group is added to the end of the list of members of

            this group.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TableGroup Class](T_Spotfire_Dxp_Application_Filters_TableGroup.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)