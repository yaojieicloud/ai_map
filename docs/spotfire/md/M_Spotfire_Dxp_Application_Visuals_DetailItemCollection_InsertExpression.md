# DetailItemCollectionInsertExpression Method

| DetailItemCollectionInsertExpression Method | Spotfire 15.1 API Reference |
| --- | --- |
Inserts a detail item based on an expression.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ExpressionDetailItem InsertExpression( int index, string expression )
```

##### Parameters
indexType:SystemInt32Index to insert at.expressionType:SystemStringThe expression.
##### Return Value
Type:[ExpressionDetailItem](T_Spotfire_Dxp_Application_Visuals_ExpressionDetailItem.md)An[ExpressionDetailItem](T_Spotfire_Dxp_Application_Visuals_ExpressionDetailItem.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | The index value is less than zero or is greater than or equal to the number of items in the collection. |
| ArgumentNullException | The expression value is null. |

## Examples

---
This example shows how to insert a detail that will display something

            like "Total Sales: 500" in the tooltip for a marker.C#
```csharp
plot.Details.Items.InsertExpression(0, "SUM([Sales]) as Total Sales");
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DetailItemCollection Class](T_Spotfire_Dxp_Application_Visuals_DetailItemCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)