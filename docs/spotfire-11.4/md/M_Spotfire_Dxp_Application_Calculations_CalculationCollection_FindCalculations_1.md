# CalculationCollectionFindCalculations Method (Type)

| CalculationCollectionFindCalculations Method (Type) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Finds all Calculations of typecalculationTypeNamespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CalculationCollection Class](T_Spotfire_Dxp_Application_Calculations_CalculationCollection.md)FindCalculations Overload[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)