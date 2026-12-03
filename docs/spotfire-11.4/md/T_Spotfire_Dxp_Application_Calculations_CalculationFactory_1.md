# CalculationFactoryTCalculation Class

| CalculationFactoryTCalculation Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Abstract typed base class for CalculationFactories.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.CalculationsCalculationFactory](T_Spotfire_Dxp_Application_Calculations_CalculationFactory.md)Spotfire.Dxp.Application.CalculationsCalculationFactoryTCalculation[Spotfire.Dxp.Application.ExtensionCustomCalculationFactoryTCalculation](T_Spotfire_Dxp_Application_Extension_CustomCalculationFactory_1.md)Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public class CalculationFactory<TCalculation> : CalculationFactory where TCalculation : Calculation
```

##### Type Parameters
TCalculationThe[Calculation](T_Spotfire_Dxp_Data_Calculation.md)type that this factory works on.
The CalculationFactoryTCalculation type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
CalculationFactories are used to register a[Calculation](T_Spotfire_Dxp_Data_Calculation.md)in an[AddIn](T_Spotfire_Dxp_Application_Extension_AddIn.md)with a[AddInCalculationRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_CalculationRegistrar.md)
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)