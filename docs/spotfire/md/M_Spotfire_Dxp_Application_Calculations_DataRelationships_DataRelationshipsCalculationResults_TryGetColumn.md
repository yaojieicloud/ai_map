# DataRelationshipsCalculationResultsTryGetColumn Method

| DataRelationshipsCalculationResultsTryGetColumn Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get the resulting[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)specified bycolumnNamespace:[Spotfire.Dxp.Application.Calculations.DataRelationships](N_Spotfire_Dxp_Application_Calculations_DataRelationships.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetColumn( Measure measure, out DataColumn column )
```

##### Parameters
measureType:[Spotfire.Dxp.Application.Calculations.DataRelationshipsMeasure](T_Spotfire_Dxp_Application_Calculations_DataRelationships_Measure.md)Specifies which measure to get.columnType:[Spotfire.Dxp.DataDataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)in the result,nullif it cannot be found.
##### Return Value
Type:BooleanTrueif the column was found,falseotherwise.
## Remarks

---

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataRelationshipsCalculationResults Class](T_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsCalculationResults.md)[Spotfire.Dxp.Application.Calculations.DataRelationships Namespace](N_Spotfire_Dxp_Application_Calculations_DataRelationships.md)