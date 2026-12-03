# CalculationSettingsCalculationDependencyIdentifiersCreateIdentifier Method

| CalculationSettingsCalculationDependencyIdentifiersCreateIdentifier Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Use this to create a new[CalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CalculationSettingsCalculationDependencyIdentifiers Class](T_Spotfire_Dxp_Application_Calculations_CalculationSettings_CalculationDependencyIdentifiers.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)