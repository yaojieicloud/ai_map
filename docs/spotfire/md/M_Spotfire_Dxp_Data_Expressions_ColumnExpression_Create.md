# ColumnExpressionCreate Method

| ColumnExpressionCreate Method | Spotfire 15.1 API Reference |
| --- | --- |
Parse a column expression and return aColumnExpression.Namespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static ColumnExpression Create( string expression )
```

##### Parameters
expressionType:SystemStringThe column expression.
##### Return Value
Type:[ColumnExpression](T_Spotfire_Dxp_Data_Expressions_ColumnExpression.md)A handle to the parsed column expression. Even if it was

            not possible to parse the expression aColumnExpressionwill still be returned

            but it will be invalid.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColumnExpression Class](T_Spotfire_Dxp_Data_Expressions_ColumnExpression.md)[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)