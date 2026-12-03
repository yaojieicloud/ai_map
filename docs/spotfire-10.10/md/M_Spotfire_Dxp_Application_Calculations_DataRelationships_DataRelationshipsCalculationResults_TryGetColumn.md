# DataRelationshipsCalculationResultsTryGetColumn Method

| DataRelationshipsCalculationResultsTryGetColumn Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get the resulting[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)specified bycolumnNamespace:[Spotfire.Dxp.Application.Calculations.DataRelationships](N_Spotfire_Dxp_Application_Calculations_DataRelationships.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataRelationshipsCalculationResults Class](T_Spotfire_Dxp_Application_Calculations_DataRelationships_DataRelationshipsCalculationResults.md)[Spotfire.Dxp.Application.Calculations.DataRelationships Namespace](N_Spotfire_Dxp_Application_Calculations_DataRelationships.md)