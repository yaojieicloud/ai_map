# DataRelationGetRelatedTable Method

| DataRelationGetRelatedTable Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Get the data table that the given data table relates to

            in the relation.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public DataTable GetRelatedTable( DataTable dataTable )
```

##### Parameters
dataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)A data table which is either the

            right or the left table.
##### Return Value
Type:[DataTable](T_Spotfire_Dxp_Data_DataTable.md)The other table that the relation refers to.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if thedataTableis not part of this relation. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataRelation Class](T_Spotfire_Dxp_Data_DataRelation.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)