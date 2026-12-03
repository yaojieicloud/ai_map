# CustomRowMethodT Constructor (String, String, DataType, String, String, String, LicensedFunction, Boolean)

| CustomRowMethodT Constructor (String, String, DataType, String, String, String, LicensedFunction, Boolean) | Spotfire 15.1 API Reference |
| --- | --- |
Create a new row based method.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected CustomRowMethod( string name, string methodNamespace, DataType resultType, string displayName, string description, string section, LicensedFunction requiredLicense, bool propagateEmptyValues )
```

##### Parameters
nameType:SystemStringThe name of the method.methodNamespaceType:SystemStringThe namespace for the method.resultTypeType:[Spotfire.Dxp.DataDataType](T_Spotfire_Dxp_Data_DataType.md)The result data type of this method.displayNameType:SystemStringThe display name.descriptionType:SystemStringThe description.sectionType:SystemStringThe section.requiredLicenseType:[Spotfire.Dxp.Framework.LicenseLicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The required license. Can benull.propagateEmptyValuesType:SystemBooleanWhether empty values should be automatically propagated.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CustomRowMethodT Class](T_Spotfire_Dxp_Application_Extension_CustomRowMethod_1.md)CustomRowMethodT Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)