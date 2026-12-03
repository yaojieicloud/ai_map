# PivotTransformationValueColumns Property

| PivotTransformationValueColumns Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Each value column data is aggregated over identity columns and category columns 

            and stored into the result data columns.

            See[ColumnAggregation](T_Spotfire_Dxp_Data_Transformations_ColumnAggregation.md).Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PivotTransformation Class](T_Spotfire_Dxp_Data_Transformations_PivotTransformation.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)