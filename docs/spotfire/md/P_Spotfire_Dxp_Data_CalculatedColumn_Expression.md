# CalculatedColumnExpression Property

| CalculatedColumnExpression Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the expression of this calculated column. See the[ColumnExpression](T_Spotfire_Dxp_Data_Expressions_ColumnExpression.md)class

            for utility methods.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public string Expression { get; set; }
```

##### Property Value
Type:String
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the column is not a calculated column anymore. |
| [ExpressionException](T_Spotfire_Dxp_Data_Exceptions_ExpressionException.md) | Thrown if the expression was not valid. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CalculatedColumn Class](T_Spotfire_Dxp_Data_CalculatedColumn.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)