# CustomLicense Class

| CustomLicense Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Base class for custom licenses.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Framework.LicenseLicense](T_Spotfire_Dxp_Framework_License_License.md)Spotfire.Dxp.Application.ExtensionCustomLicenseNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class CustomLicense : License
```

The CustomLicense type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomLicense](M_Spotfire_Dxp_Application_Extension_CustomLicense__ctor.md) | Initializes a new instance of the CustomLicense class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Description](P_Spotfire_Dxp_Framework_License_License_Description.md) | Gets the localized description of this license.(Inherited from[License](T_Spotfire_Dxp_Framework_License_License.md).) |
|   | [Id](P_Spotfire_Dxp_Framework_License_License_Id.md) | Gets the globally unique id of this license.(Inherited from[License](T_Spotfire_Dxp_Framework_License_License.md).) |
|   | [LicensedFunctions](P_Spotfire_Dxp_Framework_License_License_LicensedFunctions.md) | Return a list of all license functions in this class.(Inherited from[License](T_Spotfire_Dxp_Framework_License_License.md).) |
|   | [Name](P_Spotfire_Dxp_Framework_License_License_Name.md) | Gets the localized name of this license.(Inherited from[License](T_Spotfire_Dxp_Framework_License_License.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals](M_Spotfire_Dxp_Framework_License_License_Equals.md) | Compare with another license based on id.(Inherited from[License](T_Spotfire_Dxp_Framework_License_License.md).) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetHashCode](M_Spotfire_Dxp_Framework_License_License_GetHashCode.md) | Using base.GetHashCode()(Inherited from[License](T_Spotfire_Dxp_Framework_License_License.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [ToString](M_Spotfire_Dxp_Framework_License_License_ToString.md) | Returns the name and id of a license.(Inherited from[License](T_Spotfire_Dxp_Framework_License_License.md).) |
Top
## Remarks

---
Inherit this class and define license functions using the following pattern:
- Add public parameterless constructor or no constructor at all.
- Override the class CustomLicenseFunctions. and define the set of license functions as public static readonly using a call to CreateLicensedFunction(String, String, String).

## Examples

---
The following example illustrates how a custom license with a licensed

             function is defined:C#
```csharp
public class MyLicense : CustomLicense { new public class Functions : CustomLicense.Functions { public static readonly LicensedFunction MyFeature = CreateLicensedFunction( "myfeature", "My Feature", "Description of my feature"); } }
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)[Spotfire.Dxp.Framework.LicenseLicense](T_Spotfire_Dxp_Framework_License_License.md)