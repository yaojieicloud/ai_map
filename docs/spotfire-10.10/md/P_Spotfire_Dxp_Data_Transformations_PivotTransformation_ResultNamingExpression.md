# PivotTransformationResultNamingExpression Property

| PivotTransformationResultNamingExpression Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Naming expression for the aggregated result data columns.

            This naming expression is a string containing a placeholder to be 

            replaced with values during Pivot as follows:%M is replaced with the aggregation method name (empty string for None).%V is replaced with the value column name.%C is replaced with a concatenated list of category values separated by Category separator.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PivotTransformation Class](T_Spotfire_Dxp_Data_Transformations_PivotTransformation.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)