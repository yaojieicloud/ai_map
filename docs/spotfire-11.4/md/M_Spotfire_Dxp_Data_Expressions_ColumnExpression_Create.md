# ColumnExpressionCreate Method

| ColumnExpressionCreate Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Parse a column expression and return aColumnExpression.Namespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColumnExpression Class](T_Spotfire_Dxp_Data_Expressions_ColumnExpression.md)[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)