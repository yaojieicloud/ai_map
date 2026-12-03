# PivotTransformationTransferNamingExpression Property

| PivotTransformationTransferNamingExpression Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Naming expression for the aggregated transfer result columns.

            This naming expression is a string containing a placeholder to be 

            replaced with values during Pivot as follows:%A is replaced with the aggregation method name (empty string for None).%T is replaced with the transfer value column name.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public string TransferNamingExpression { get; set; }
```

##### Property Value
Type:StringDefault is: %A(%T)
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PivotTransformation Class](T_Spotfire_Dxp_Data_Transformations_PivotTransformation.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)