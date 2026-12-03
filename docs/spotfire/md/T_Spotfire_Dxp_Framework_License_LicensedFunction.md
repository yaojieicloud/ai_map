# LicensedFunction Class

| LicensedFunction Class | Spotfire 15.1 API Reference |
| --- | --- |
Instances of this class define parts of a license that can be enabled or

            disabled by administrators. The licensed function consists of an 

            identifier, a name, and a description. The[Id](P_Spotfire_Dxp_Framework_License_LicensedFunction_Id.md)of the 

            function is required be unique within the[License](T_Spotfire_Dxp_Framework_License_License.md)to which

            it is being added. The[Name](P_Spotfire_Dxp_Framework_License_LicensedFunction_Name.md)and[Description](P_Spotfire_Dxp_Framework_License_LicensedFunction_Description.md)together constitute a user-friendly representation of the feature. 

            Therefore, it is recommended that these strings are localized.
Licensed functions are typically created as static members of a concrete License implementation.

## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.LicenseLicensedFunctionNamespace:[Spotfire.Dxp.Framework.License](N_Spotfire_Dxp_Framework_License.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [NotPersistedAttribute] public sealed class LicensedFunction
```

The LicensedFunction type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Description](P_Spotfire_Dxp_Framework_License_LicensedFunction_Description.md) | Gets the localized description. |
|   | [Id](P_Spotfire_Dxp_Framework_License_LicensedFunction_Id.md) | Gets the id of this license function. This id is unique within the license. |
|   | [Name](P_Spotfire_Dxp_Framework_License_LicensedFunction_Name.md) | Gets the localized name of the license. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals](M_Spotfire_Dxp_Framework_License_LicensedFunction_Equals.md) | Determines whether the specified Object is equal to the current Object.(OverridesObjectEquals(Object).) |
|   | [GetHashCode](M_Spotfire_Dxp_Framework_License_LicensedFunction_GetHashCode.md) | Serves as a hash function for a particular type. GetHashCode is suitable for use in hashing algorithms and data structures like a hash table.(OverridesObjectGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.License Namespace](N_Spotfire_Dxp_Framework_License.md)CustomLicense[Spotfire.Dxp.Framework.LicenseLicenseManager](T_Spotfire_Dxp_Framework_License_LicenseManager.md)