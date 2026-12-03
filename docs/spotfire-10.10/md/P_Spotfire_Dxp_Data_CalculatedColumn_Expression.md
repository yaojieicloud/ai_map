# CalculatedColumnExpression Property

| CalculatedColumnExpression Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the expression of this calculated column. See the[ColumnExpression](T_Spotfire_Dxp_Data_Expressions_ColumnExpression.md)class

            for utility methods.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CalculatedColumn Class](T_Spotfire_Dxp_Data_CalculatedColumn.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)