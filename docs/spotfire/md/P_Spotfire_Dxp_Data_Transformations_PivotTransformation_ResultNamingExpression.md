# PivotTransformationResultNamingExpression Property

| PivotTransformationResultNamingExpression Property | Spotfire 15.1 API Reference |
| --- | --- |
Naming expression for the aggregated result data columns.

            This naming expression is a string containing a placeholder to be 

            replaced with values during Pivot as follows:%M is replaced with the aggregation method name (empty string for None).%V is replaced with the value column name.%C is replaced with a concatenated list of category values separated by Category separator.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public string ResultNamingExpression { get; set; }
```

##### Property Value
Type:StringDefault is: %M(%V) for %C
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PivotTransformation Class](T_Spotfire_Dxp_Data_Transformations_PivotTransformation.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)