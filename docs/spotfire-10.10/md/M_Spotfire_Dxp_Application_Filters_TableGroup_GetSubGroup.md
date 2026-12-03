# TableGroupGetSubGroup Method

| TableGroupGetSubGroup Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Finds a subgroup in this group, given its[Name](P_Spotfire_Dxp_Application_Filters_FilterGroup_Name.md).Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public FilterSubGroup GetSubGroup( string name )
```

##### Parameters
nameType:SystemStringThe name of the group to get.
##### Return Value
Type:[FilterSubGroup](T_Spotfire_Dxp_Application_Filters_FilterSubGroup.md)The group with specified name, 

            ornullif no such subgroup exists.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | nameisnull. |
| ArgumentException | nameis an empty string. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[TableGroup Class](T_Spotfire_Dxp_Application_Filters_TableGroup.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)