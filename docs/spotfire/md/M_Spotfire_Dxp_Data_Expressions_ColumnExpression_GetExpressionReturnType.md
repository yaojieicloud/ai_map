# ColumnExpressionGetExpressionReturnType Method

| ColumnExpressionGetExpressionReturnType Method | Spotfire 15.1 API Reference |
| --- | --- |
Get the result type for the given expression using the columns

            in the specifiedtable.Namespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColumnExpression Class](T_Spotfire_Dxp_Data_Expressions_ColumnExpression.md)[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)