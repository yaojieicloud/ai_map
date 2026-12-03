# CalculationResultsCalculationResultsIdentifiersCreateIdentifier Method

| CalculationResultsCalculationResultsIdentifiersCreateIdentifier Method | Spotfire 15.1 API Reference |
| --- | --- |
Use this to create a[CalculationResultsIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationResultsIdentifier.md).Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected static CalculationResultsIdentifier CreateIdentifier( string identifier )
```

##### Parameters
identifierType:SystemStringAn identifierstring unique within this[CalculationResultsCalculationResultsIdentifiers](T_Spotfire_Dxp_Application_Calculations_CalculationResults_CalculationResultsIdentifiers.md)
##### Return Value
Type:[CalculationResultsIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationResultsIdentifier.md)The created[CalculationResultsIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationResultsIdentifier.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifidentifieris null. |
| ArgumentException | Ifidentifieris the empty string. |

## Remarks

---
See the example in the documentation of[CalculationResultsCalculationResultsIdentifiers](T_Spotfire_Dxp_Application_Calculations_CalculationResults_CalculationResultsIdentifiers.md)for the pattern forusing this method.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CalculationResultsCalculationResultsIdentifiers Class](T_Spotfire_Dxp_Application_Calculations_CalculationResults_CalculationResultsIdentifiers.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)