# AxisBindingColumnReference Property

| AxisBindingColumnReference Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the data column containing the values used to control the expression on an axis.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataColumn ColumnReference { get; set; }
```

##### Property Value
Type:[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The data column.
## Remarks

---
This column would typically contain names of columns in another table, or parts of

            names that can be combined with the[ExpressionTemplate](P_Spotfire_Dxp_Application_Visuals_AxisBinding_ExpressionTemplate.md)property to generate an expression.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AxisBinding Class](T_Spotfire_Dxp_Application_Visuals_AxisBinding.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)