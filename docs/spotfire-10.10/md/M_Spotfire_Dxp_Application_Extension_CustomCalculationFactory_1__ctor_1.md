# CustomCalculationFactoryTCalculation Constructor (TypeIdentifier, LicensedFunction)

| CustomCalculationFactoryTCalculation Constructor (TypeIdentifier, LicensedFunction) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of type CustomCalculationFactory.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CustomCalculationFactoryTCalculation Class](T_Spotfire_Dxp_Application_Extension_CustomCalculationFactory_1.md)CustomCalculationFactoryTCalculation Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)