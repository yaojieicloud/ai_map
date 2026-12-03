# AxisBindingColumnReference Property

| AxisBindingColumnReference Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the data column containing the values used to control the expression on an axis.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AxisBinding Class](T_Spotfire_Dxp_Application_Visuals_AxisBinding.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)