# CalculatedColumnExpression Property

| CalculatedColumnExpression Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the expression of this calculated column. See the[ColumnExpression](T_Spotfire_Dxp_Data_Expressions_ColumnExpression.md)class

            for utility methods.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CalculatedColumn Class](T_Spotfire_Dxp_Data_CalculatedColumn.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)