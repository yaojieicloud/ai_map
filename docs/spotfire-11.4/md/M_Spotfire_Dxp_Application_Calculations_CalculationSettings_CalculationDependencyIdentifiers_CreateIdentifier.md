# CalculationSettingsCalculationDependencyIdentifiersCreateIdentifier Method

| CalculationSettingsCalculationDependencyIdentifiersCreateIdentifier Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Use this to create a new[CalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CalculationSettingsCalculationDependencyIdentifiers Class](T_Spotfire_Dxp_Application_Calculations_CalculationSettings_CalculationDependencyIdentifiers.md)[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)