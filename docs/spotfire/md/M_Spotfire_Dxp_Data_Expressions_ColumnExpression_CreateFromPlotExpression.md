# ColumnExpressionCreateFromPlotExpression Method

| ColumnExpressionCreateFromPlotExpression Method | Spotfire 15.1 API Reference |
| --- | --- |
Parse a custom expression that can be used on plots and return a list ofColumnExpressions.Namespace:[Spotfire.Dxp.Data.Expressions](N_Spotfire_Dxp_Data_Expressions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColumnExpression Class](T_Spotfire_Dxp_Data_Expressions_ColumnExpression.md)[Spotfire.Dxp.Data.Expressions Namespace](N_Spotfire_Dxp_Data_Expressions.md)