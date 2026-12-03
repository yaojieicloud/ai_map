# CustomLicenseFunctions Class

| CustomLicenseFunctions Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Contains the functions of the[CustomLicense](T_Spotfire_Dxp_Application_Extension_CustomLicense.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Framework.LicenseLicenseFunctions](T_Spotfire_Dxp_Framework_License_License_Functions.md)Spotfire.Dxp.Application.ExtensionCustomLicenseFunctionsNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public abstract class Functions : LicenseFunctions
```

The CustomLicenseFunctions type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomLicenseFunctions](M_Spotfire_Dxp_Application_Extension_CustomLicense_Functions__ctor.md) | Initializes a new instance of the CustomLicenseFunctions class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateLicensedFunction](M_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_CreateLicensedFunction.md) | Creates a licensed function given the id, name, and the description. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Fields

---

|   | Name | Description |
| --- | --- | --- |
|   | [AccessToExtensions](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_AccessToExtensions.md) | The default license function for extensions. |
|   | [AuthorScripts](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_AuthorScripts.md) | This feature must be enabled for users that shall be trusted to write scripts that affect the behavior of the application. For instance python scripts as actions in the Text Area. |
|   | [ModsDevelopment](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_ModsDevelopment.md) | This feature must be enabled for users who should be allowed to develop visualization mods in Spotfire. |
|   | [ModsLocalFile](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_ModsLocalFile.md) | This feature must be enabled for users who should be allowed to open .mod files from local disk. |
|   | [ModsOpenFromLibrary](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_ModsOpenFromLibrary.md) | This feature must be enabled for users who should be allowed to open visualization mods from the library. |
|   | [ModsSaveToLibrary](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_ModsSaveToLibrary.md) | This feature must be enabled for users who should be allowed to save visualization mods to the library. |
|   | [ModsUseTrust](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_ModsUseTrust.md) | This feature must be enabled for users who should be allowed to use trust. |
Top
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)