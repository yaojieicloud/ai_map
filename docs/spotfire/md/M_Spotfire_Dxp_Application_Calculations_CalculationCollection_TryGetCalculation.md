# CalculationCollectionTryGetCalculation Method

| CalculationCollectionTryGetCalculation Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get a[Calculation](T_Spotfire_Dxp_Data_Calculation.md)instance by name.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetCalculation( string calculationName, out Calculation calculation )
```

##### Parameters
calculationNameType:SystemStringThe[name](P_Spotfire_Dxp_Data_Calculation_Name.md)of the calculation.calculationType:[Spotfire.Dxp.DataCalculation](T_Spotfire_Dxp_Data_Calculation.md)The[Calculation](T_Spotfire_Dxp_Data_Calculation.md)to fill in.
##### Return Value
Type:BooleanTrueif a calculation withcalculationNamewas found,falseotherwise.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CalculationCollection Class](T_Spotfire_Dxp_Application_Calculations_CalculationCollection.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)