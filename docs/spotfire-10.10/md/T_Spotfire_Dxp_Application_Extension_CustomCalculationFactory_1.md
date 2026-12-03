# CustomCalculationFactoryTCalculation Class

| CustomCalculationFactoryTCalculation Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Use to register a[CustomCalculationTSettings, TResults](T_Spotfire_Dxp_Application_Extension_CustomCalculation_2.md)with a[AddInCalculationRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_CalculationRegistrar.md)in an[AddIn](T_Spotfire_Dxp_Application_Extension_AddIn.md)
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Application.CalculationsCalculationFactory](T_Spotfire_Dxp_Application_Calculations_CalculationFactory.md)[Spotfire.Dxp.Application.CalculationsCalculationFactory](T_Spotfire_Dxp_Application_Calculations_CalculationFactory_1.md)TCalculationSpotfire.Dxp.Application.ExtensionCustomCalculationFactoryTCalculationNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)