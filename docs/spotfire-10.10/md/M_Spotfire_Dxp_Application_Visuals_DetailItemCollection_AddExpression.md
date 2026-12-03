# DetailItemCollectionAddExpression Method

| DetailItemCollectionAddExpression Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a detail item based on an expression.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public ExpressionDetailItem AddExpression( string expression )
```

##### Parameters
expressionType:SystemStringThe expression.
##### Return Value
Type:[ExpressionDetailItem](T_Spotfire_Dxp_Application_Visuals_ExpressionDetailItem.md)An[ExpressionDetailItem](T_Spotfire_Dxp_Application_Visuals_ExpressionDetailItem.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | The expression value is null. |

## Examples

---
This example shows how to add a detail that will display something

            like "Total Sales: 500" in the tooltip for a marker.C#
```csharp
plot.Details.Items.AddExpression("SUM([Sales]) as Total Sales");
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DetailItemCollection Class](T_Spotfire_Dxp_Application_Visuals_DetailItemCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)