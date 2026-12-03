# PivotTransformationCategoryColumns Property

| PivotTransformationCategoryColumns Property | Spotfire 15.1 API Reference |
| --- | --- |
Category columns values are used for grouping data into result columns.

            There will be an aggregated result data column for each distinct combined value of the Category columns.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IEnumerable<DataColumnSignature> CategoryColumns { get; set; }
```

##### Property Value
Type:IEnumerable[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)Default is null
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PivotTransformation Class](T_Spotfire_Dxp_Data_Transformations_PivotTransformation.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)