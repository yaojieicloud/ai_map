# CalculationCollectionFindCalculations Method (Type)

| CalculationCollectionFindCalculations Method (Type) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Finds all Calculations of typecalculationTypeNamespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public IEnumerable<Calculation> FindCalculations( Type calculationType )
```

##### Parameters
calculationTypeType:SystemTypeThe type of the calculation to look for.
##### Return Value
Type:IEnumerable[Calculation](T_Spotfire_Dxp_Data_Calculation.md)All calculations of typecalculationType
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | IfcalculationTypeis null. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CalculationCollection Class](T_Spotfire_Dxp_Application_Calculations_CalculationCollection.md)FindCalculations Overload[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)