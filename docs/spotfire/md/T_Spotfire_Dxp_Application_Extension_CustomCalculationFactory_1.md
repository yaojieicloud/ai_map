# CustomCalculationFactoryTCalculation Class

| CustomCalculationFactoryTCalculation Class | Spotfire 15.1 API Reference |
| --- | --- |
Use to register a[CustomCalculationTSettings, TResults](T_Spotfire_Dxp_Application_Extension_CustomCalculation_2.md)with a[AddInCalculationRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_CalculationRegistrar.md)in an[AddIn](T_Spotfire_Dxp_Application_Extension_AddIn.md)
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.CalculationsCalculationFactory](T_Spotfire_Dxp_Application_Calculations_CalculationFactory.md)[Spotfire.Dxp.Application.CalculationsCalculationFactory](T_Spotfire_Dxp_Application_Calculations_CalculationFactory_1.md)TCalculationSpotfire.Dxp.Application.ExtensionCustomCalculationFactoryTCalculationNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class CustomCalculationFactory<TCalculation> : CalculationFactory<TCalculation> where TCalculation : new(), Calculation
```

##### Type Parameters
TCalculationThe type of the[CustomCalculationTSettings, TResults](T_Spotfire_Dxp_Application_Extension_CustomCalculation_2.md)this factory works on.
The CustomCalculationFactoryTCalculation type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomCalculationFactoryTCalculation(TypeIdentifier)](M_Spotfire_Dxp_Application_Extension_CustomCalculationFactory_1__ctor.md) | Initializes a new instance of type CustomCalculationFactoryTCalculation. |
|   | [CustomCalculationFactoryTCalculation(TypeIdentifier, LicensedFunction)](M_Spotfire_Dxp_Application_Extension_CustomCalculationFactory_1__ctor_1.md) | Initializes a new instance of type CustomCalculationFactory. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)