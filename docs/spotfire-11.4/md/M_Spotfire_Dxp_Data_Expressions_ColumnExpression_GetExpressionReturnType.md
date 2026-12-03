# ColumnExpressionGetExpressionReturnType Method

| ColumnExpressionGetExpressionReturnType Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Get the result type for the given expression using the columns

            in the specifiedtable.Namespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public DataType GetExpressionReturnType( DataTable table )
```

##### Parameters
tableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The[DataTable](T_Spotfire_Dxp_Data_DataTable.md)where the columns and hierarchies referenced

            in the expression are defined.
##### Return Value
Type:[DataType](T_Spotfire_Dxp_Data_DataType.md)The return type of the expression.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [ExpressionException](T_Spotfire_Dxp_Data_Exceptions_ExpressionException.md) | Thrown when there is a type error in the expression. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColumnExpression Class](T_Spotfire_Dxp_Data_Expressions_ColumnExpression.md)[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)