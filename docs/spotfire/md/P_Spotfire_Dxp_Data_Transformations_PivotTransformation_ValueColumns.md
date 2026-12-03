# PivotTransformationValueColumns Property

| PivotTransformationValueColumns Property | Spotfire 15.1 API Reference |
| --- | --- |
Each value column data is aggregated over identity columns and category columns 

            and stored into the result data columns.

            See[ColumnAggregation](T_Spotfire_Dxp_Data_Transformations_ColumnAggregation.md).Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IEnumerable<ColumnAggregation> ValueColumns { get; set; }
```

##### Property Value
Type:IEnumerable[ColumnAggregation](T_Spotfire_Dxp_Data_Transformations_ColumnAggregation.md)
## Remarks

---
This property is ignored if CategoryColumns property is null or empty
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PivotTransformation Class](T_Spotfire_Dxp_Data_Transformations_PivotTransformation.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)