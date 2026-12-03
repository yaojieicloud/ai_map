# TableGroupGetSubGroup Method

| TableGroupGetSubGroup Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Finds a subgroup in this group, given its[Name](P_Spotfire_Dxp_Application_Filters_FilterGroup_Name.md).Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TableGroup Class](T_Spotfire_Dxp_Application_Filters_TableGroup.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)