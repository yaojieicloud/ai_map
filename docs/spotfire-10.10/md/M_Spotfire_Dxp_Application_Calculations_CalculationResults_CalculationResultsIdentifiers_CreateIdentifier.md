# CalculationResultsCalculationResultsIdentifiersCreateIdentifier Method

| CalculationResultsCalculationResultsIdentifiersCreateIdentifier Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Use this to create a[CalculationResultsIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationResultsIdentifier.md).Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CalculationResultsCalculationResultsIdentifiers Class](T_Spotfire_Dxp_Application_Calculations_CalculationResults_CalculationResultsIdentifiers.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)