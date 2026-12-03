# TableGroupInsertNewSubGroup Method

| TableGroupInsertNewSubGroup Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a new filter group with the given name and inserts it as a 

            subgroup of this group at the given position.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public FilterSubGroup InsertNewSubGroup( string name, int index )
```

##### Parameters
nameType:SystemStringThe name of the new group to create. Note that

            this name must be unique within the[TableGroup](T_Spotfire_Dxp_Application_Filters_TableGroup.md).indexType:SystemInt32The index at which the new group is inserted

            after being created. The valid range for this parameter is[0, number of existing members].
##### Return Value
Type:[FilterSubGroup](T_Spotfire_Dxp_Application_Filters_FilterSubGroup.md)The newly created group.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | nameisnull. |
| ArgumentException | nameis an empty string or it is not unique. |
| ArgumentOutOfRangeException | indexis outside of the range[0, number of existing members]. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[TableGroup Class](T_Spotfire_Dxp_Application_Filters_TableGroup.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)