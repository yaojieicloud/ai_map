# ColumnExpressionCreateFromPlotExpression Method

| ColumnExpressionCreateFromPlotExpression Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Parse a custom expression that can be used on plots and return a list ofColumnExpressions.Namespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static IList<ColumnExpression> CreateFromPlotExpression( string expression, DataManager dataManager )
```

##### Parameters
expressionType:SystemStringThe plot expression to parse.dataManagerType:[Spotfire.Dxp.DataDataManager](T_Spotfire_Dxp_Data_DataManager.md)The data manager.
##### Return Value
Type:IList[ColumnExpression](T_Spotfire_Dxp_Data_Expressions_ColumnExpression.md)A list of handles to the parsed expressions if it was not possible to parse the expression

            an empty list will be returned.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the data manager is null. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColumnExpression Class](T_Spotfire_Dxp_Data_Expressions_ColumnExpression.md)[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)