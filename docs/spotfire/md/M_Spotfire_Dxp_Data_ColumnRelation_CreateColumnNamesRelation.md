# ColumnRelationCreateColumnNamesRelation Method

| ColumnRelationCreateColumnNamesRelation Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a relation from the column names in the specifiedfromTableto a column in the specifiedtoTable.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static ColumnRelation CreateColumnNamesRelation( DataTable fromTable, string fromTransform, DataTable toTable, string toExpression, string toTransform )
```

##### Parameters
fromTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The table with column names.fromTransformType:SystemStringThe transform applied to the column names.toTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The target table of the relation.toExpressionType:SystemStringThe expression identifying a column in the target table.toTransformType:SystemStringThe transform applied to the values in the target table.
##### Return Value
Type:[ColumnRelation](T_Spotfire_Dxp_Data_ColumnRelation.md)A new[ColumnRelation](T_Spotfire_Dxp_Data_ColumnRelation.md)instance.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6
## See Also

---

##### Reference
[ColumnRelation Class](T_Spotfire_Dxp_Data_ColumnRelation.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)