# PivotTransformationCategoryColumns Property

| PivotTransformationCategoryColumns Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Category columns values are used for grouping data into result columns.

            There will be an aggregated result data column for each distinct combined value of the Category columns.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PivotTransformation Class](T_Spotfire_Dxp_Data_Transformations_PivotTransformation.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)