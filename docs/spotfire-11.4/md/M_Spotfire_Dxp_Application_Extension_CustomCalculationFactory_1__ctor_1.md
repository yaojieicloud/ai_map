# CustomCalculationFactoryTCalculation Constructor (TypeIdentifier, LicensedFunction)

| CustomCalculationFactoryTCalculation Constructor (TypeIdentifier, LicensedFunction) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of type CustomCalculationFactory.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CustomCalculationFactoryTCalculation Class](T_Spotfire_Dxp_Application_Extension_CustomCalculationFactory_1.md)CustomCalculationFactoryTCalculation Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)