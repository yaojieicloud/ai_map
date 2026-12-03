# CalculationResultsGetColumnsResult Method

| CalculationResultsGetColumnsResult Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the[ColumnsCalculationResult](T_Spotfire_Dxp_Application_Calculations_ColumnsCalculationResult.md)for a specific[CalculationResultsIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationResultsIdentifier.md). This class

            may then be used to get the[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)objects that were the result.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CalculationResults Class](T_Spotfire_Dxp_Application_Calculations_CalculationResults.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)