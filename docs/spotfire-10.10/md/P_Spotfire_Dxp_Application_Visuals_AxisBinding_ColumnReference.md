# AxisBindingColumnReference Property

| AxisBindingColumnReference Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the data column containing the values used to control the expression on an axis.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AxisBinding Class](T_Spotfire_Dxp_Application_Visuals_AxisBinding.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)