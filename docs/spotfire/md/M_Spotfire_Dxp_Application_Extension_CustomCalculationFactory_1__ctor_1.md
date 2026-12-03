# CustomCalculationFactoryTCalculation Constructor (TypeIdentifier, LicensedFunction)

| CustomCalculationFactoryTCalculation Constructor (TypeIdentifier, LicensedFunction) | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of type CustomCalculationFactory.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public CustomCalculationFactory( TypeIdentifier typeId, LicensedFunction requiredLicense )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The type id of this factory.requiredLicenseType:[Spotfire.Dxp.Framework.LicenseLicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The license required for the calculation produced by this factory.Nullwill result in a calculation that is enabled at all times.
## Remarks

---
Note that the extension license is always required

            for custom calculations.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CustomCalculationFactoryTCalculation Class](T_Spotfire_Dxp_Application_Extension_CustomCalculationFactory_1.md)CustomCalculationFactoryTCalculation Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)