# CalculationResultsGetColumnsResult Method

| CalculationResultsGetColumnsResult Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the[ColumnsCalculationResult](T_Spotfire_Dxp_Application_Calculations_ColumnsCalculationResult.md)for a specific[CalculationResultsIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationResultsIdentifier.md). This class

            may then be used to get the[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)objects that were the result.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected ColumnsCalculationResult GetColumnsResult( CalculationResultsIdentifier id )
```

##### Parameters
idType:[Spotfire.Dxp.Application.CalculationsCalculationResultsIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationResultsIdentifier.md)The id that was given to the resultcolumns when they were added to the[ResultAccumulator](T_Spotfire_Dxp_Application_Calculations_ResultAccumulator.md)in the[CalculateCore(ResultAccumulator)](M_Spotfire_Dxp_Application_Calculations_Calculation_2_CalculateCore.md)implementation.
##### Return Value
Type:[ColumnsCalculationResult](T_Spotfire_Dxp_Application_Calculations_ColumnsCalculationResult.md)The[ColumnsCalculationResult](T_Spotfire_Dxp_Application_Calculations_ColumnsCalculationResult.md)if one with the ididcould be found,nullotherwise.
## Remarks

---
Aside from the obvious case of calling this method before the calculation has been run the result might be null for example 

            if the calculation creates two tables, the user deletes one of them and this method is called to get the deleted table. So always 

            assume the result of this call can be null due to events outside the callers direct control.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CalculationResults Class](T_Spotfire_Dxp_Application_Calculations_CalculationResults.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)