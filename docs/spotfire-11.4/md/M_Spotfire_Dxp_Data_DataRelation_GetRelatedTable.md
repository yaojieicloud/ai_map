# DataRelationGetRelatedTable Method

| DataRelationGetRelatedTable Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Get the data table that the given data table relates to

            in the relation.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataRelation Class](T_Spotfire_Dxp_Data_DataRelation.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)