# DataRelationGetRelatedTable Method

| DataRelationGetRelatedTable Method | Spotfire 15.1 API Reference |
| --- | --- |
Get the data table that the given data table relates to

            in the relation.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataRelation Class](T_Spotfire_Dxp_Data_DataRelation.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)