# CalculationCollectionTryGetCalculation Method

| CalculationCollectionTryGetCalculation Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get a[Calculation](T_Spotfire_Dxp_Data_Calculation.md)instance by name.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CalculationCollection Class](T_Spotfire_Dxp_Application_Calculations_CalculationCollection.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)