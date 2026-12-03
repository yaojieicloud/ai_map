# CalculationSettingsValidationResult Class

| CalculationSettingsValidationResult Class | Spotfire 15.1 API Reference |
| --- | --- |
Report from the[CalculationSettings](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)validation. Contains any errors or warnings that this resulted in. These can then be displayed
            to the user or added to if the implementation wants to do additional checks.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.CalculationsCalculationSettingsValidationResultNamespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)