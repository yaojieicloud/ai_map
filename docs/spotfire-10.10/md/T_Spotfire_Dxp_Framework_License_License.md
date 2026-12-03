# License Class

| License Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Abstract base class for all classes that define licenses.
A license is defined by its Id which must be globally unique, a Name, and a Description.

## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.LicenseLicense[Spotfire.Dxp.Application.ExtensionCustomLicense](T_Spotfire_Dxp_Application_Extension_CustomLicense.md)Namespace:[Spotfire.Dxp.Framework.License](N_Spotfire_Dxp_Framework_License.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class License
```

The License type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Description](P_Spotfire_Dxp_Framework_License_License_Description.md) | Gets the localized description of this license. |
|   | [Id](P_Spotfire_Dxp_Framework_License_License_Id.md) | Gets the globally unique id of this license. |
|   | [LicensedFunctions](P_Spotfire_Dxp_Framework_License_License_LicensedFunctions.md) | Return a list of all license functions in this class. |
|   | [Name](P_Spotfire_Dxp_Framework_License_License_Name.md) | Gets the localized name of this license. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Compare](M_Spotfire_Dxp_Framework_License_License_Compare.md) | Compares two license functions. |
|   | [Equals](M_Spotfire_Dxp_Framework_License_License_Equals.md) | Compare with another license based on id.(OverridesObjectEquals(Object).) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetHashCode](M_Spotfire_Dxp_Framework_License_License_GetHashCode.md) | Using base.GetHashCode()(OverridesObjectGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [ToString](M_Spotfire_Dxp_Framework_License_License_ToString.md) | Returns the name and id of a license.(OverridesObjectToString.) |
Top
## Remarks

---
This class cannot be extended through inheritance.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.License Namespace](N_Spotfire_Dxp_Framework_License.md)[Spotfire.Dxp.Framework.LicenseLicenseManager](T_Spotfire_Dxp_Framework_License_LicenseManager.md)