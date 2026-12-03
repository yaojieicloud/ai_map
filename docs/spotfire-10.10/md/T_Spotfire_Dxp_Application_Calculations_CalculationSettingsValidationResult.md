# CalculationSettingsValidationResult Class

| CalculationSettingsValidationResult Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Report from the[CalculationSettings](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)validation. Contains any errors or warnings that this resulted in. These can then be displayed
            to the user or added to if the implementation wants to do additional checks.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.CalculationsCalculationSettingsValidationResultNamespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public class CalculationSettingsValidationResult
```

The CalculationSettingsValidationResult type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Errors](P_Spotfire_Dxp_Application_Calculations_CalculationSettingsValidationResult_Errors.md) | Errors found |
|   | [IsValid](P_Spotfire_Dxp_Application_Calculations_CalculationSettingsValidationResult_IsValid.md) | If the settings are valid input to run a calculation on. |
|   | [Warnings](P_Spotfire_Dxp_Application_Calculations_CalculationSettingsValidationResult_Warnings.md) | Warnings given |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddError](M_Spotfire_Dxp_Application_Calculations_CalculationSettingsValidationResult_AddError.md) | Add new error |
|   | [AddWarning](M_Spotfire_Dxp_Application_Calculations_CalculationSettingsValidationResult_AddWarning.md) | Add new warning |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)