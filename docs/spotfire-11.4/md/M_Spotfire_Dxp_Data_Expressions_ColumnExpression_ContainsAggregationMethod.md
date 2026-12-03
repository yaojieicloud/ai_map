# ColumnExpressionContainsAggregationMethod Method

| ColumnExpressionContainsAggregationMethod Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Checks if column expression contains an aggregation method.Namespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool ContainsAggregationMethod( DataTable table )
```

##### Parameters
tableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The[DataTable](T_Spotfire_Dxp_Data_DataTable.md)where the columns and hierarchies referenced

            in the expression are defined.
##### Return Value
Type:BooleanTrue if the column expression contained an aggregation method,

            false otherwise.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColumnExpression Class](T_Spotfire_Dxp_Data_Expressions_ColumnExpression.md)[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)