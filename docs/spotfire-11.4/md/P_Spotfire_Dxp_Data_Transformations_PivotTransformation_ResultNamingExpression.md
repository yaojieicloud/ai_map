# PivotTransformationResultNamingExpression Property

| PivotTransformationResultNamingExpression Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Naming expression for the aggregated result data columns.

            This naming expression is a string containing a placeholder to be 

            replaced with values during Pivot as follows:%M is replaced with the aggregation method name (empty string for None).%V is replaced with the value column name.%C is replaced with a concatenated list of category values separated by Category separator.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PivotTransformation Class](T_Spotfire_Dxp_Data_Transformations_PivotTransformation.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)