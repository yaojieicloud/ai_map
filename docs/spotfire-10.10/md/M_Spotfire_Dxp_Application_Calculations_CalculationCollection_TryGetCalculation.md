# CalculationCollectionTryGetCalculation Method

| CalculationCollectionTryGetCalculation Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get a[Calculation](T_Spotfire_Dxp_Data_Calculation.md)instance by name.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CalculationCollection Class](T_Spotfire_Dxp_Application_Calculations_CalculationCollection.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)