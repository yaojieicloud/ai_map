# CalculationSettingsCalculationDependencyIdentifiersCreateIdentifier Method

| CalculationSettingsCalculationDependencyIdentifiersCreateIdentifier Method | Spotfire 15.1 API Reference |
| --- | --- |
Use this to create a new[CalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected static CalculationDependencyIdentifier CreateIdentifier( string identifier )
```

##### Parameters
identifierType:SystemStringAn identifier string unique within the[CalculationSettingsCalculationDependencyIdentifiers](T_Spotfire_Dxp_Application_Calculations_CalculationSettings_CalculationDependencyIdentifiers.md)implementation.
##### Return Value
Type:[CalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)The newly created identifier.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifidentifieris null |
| ArgumentException | Ifidentifieris the empty string. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CalculationSettingsCalculationDependencyIdentifiers Class](T_Spotfire_Dxp_Application_Calculations_CalculationSettings_CalculationDependencyIdentifiers.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)