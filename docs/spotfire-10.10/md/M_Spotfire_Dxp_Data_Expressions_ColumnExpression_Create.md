# ColumnExpressionCreate Method

| ColumnExpressionCreate Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Parse a column expression and return aColumnExpression.Namespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColumnExpression Class](T_Spotfire_Dxp_Data_Expressions_ColumnExpression.md)[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)