# DataFilteringSelectionSetRelationPropagationBehavior Method

| DataFilteringSelectionSetRelationPropagationBehavior Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
When two tables are related the filtering in one table may affect

            the other table. This propagation of filtering between related tables are

            modified by this method. Note that this is a property that is set in one

            direction only, filtering in one table may affect the filtering in another table

            while the filtering in that table may or may not affect the first table.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void SetRelationPropagationBehavior( DataTable toTable, DataTable fromTable, RelatedRowsPropagation relationPropagationBehavior )
```

##### Parameters
toTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The table to propagate to.fromTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The table to propagate from.relationPropagationBehaviorType:[Spotfire.Dxp.DataRelatedRowsPropagation](T_Spotfire_Dxp_Data_RelatedRowsPropagation.md)The requested behavior.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the tables are not related. |

## Remarks

---
If propagation of filtering in both directions between the two tables

            are needed then call this method twice with thetoTableandfromTableswitched.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFilteringSelection Class](T_Spotfire_Dxp_Data_DataFilteringSelection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)