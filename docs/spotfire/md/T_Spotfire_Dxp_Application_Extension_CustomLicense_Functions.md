# CustomLicenseFunctions Class

| CustomLicenseFunctions Class | Spotfire 15.1 API Reference |
| --- | --- |
Contains the functions of the[CustomLicense](T_Spotfire_Dxp_Application_Extension_CustomLicense.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Framework.LicenseLicenseFunctions](T_Spotfire_Dxp_Framework_License_License_Functions.md)Spotfire.Dxp.Application.ExtensionCustomLicenseFunctionsNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Fields

---

|   | Name | Description |
| --- | --- | --- |
|   | [AccessToExtensions](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_AccessToExtensions.md) | The default license function for extensions. |
|   | [AuthorScripts](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_AuthorScripts.md) | Obsolete.This feature must be enabled for users that shall be trusted to write scripts that affect the behavior of the application. For instance python scripts as actions in the Text Area. |
|   | [ExternalActionUseTrust](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_ExternalActionUseTrust.md) | Obsolete.This feature must be enabled for users who should be allowed to trust external actions. |
|   | [ModsDevelopment](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_ModsDevelopment.md) | Obsolete.This feature must be enabled for users who should be allowed to develop mods in Spotfire. |
|   | [ModsLocalFile](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_ModsLocalFile.md) | Obsolete.This feature must be enabled for users who should be allowed to open .mod files containing visualization mods from local disk. |
|   | [ModsOpenFromLibrary](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_ModsOpenFromLibrary.md) | Obsolete.This feature must be enabled for users who should be allowed to open visualization mods from the library. |
|   | [ModsSaveToLibrary](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_ModsSaveToLibrary.md) | Obsolete.This feature must be enabled for users who should be allowed to save visualization mods to the library. |
|   | [ModsUseTrust](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_ModsUseTrust.md) | Obsolete.This feature must be enabled for users who should be allowed to trust mods. |
|   | [OpenLibraryActionMods](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_OpenLibraryActionMods.md) | Obsolete.This feature must be enabled for users who should be allowed to open action mods from the library. |
|   | [OpenLibraryVisualizationMods](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_OpenLibraryVisualizationMods.md) | Obsolete.This feature must be enabled for users who should be allowed to open visualization mods from the library. |
|   | [OpenLocalActionMods](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_OpenLocalActionMods.md) | Obsolete.This feature must be enabled for users who should be allowed to open .mod files containing action mods from local disk. |
|   | [OpenLocalVisualizationMods](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_OpenLocalVisualizationMods.md) | Obsolete.This feature must be enabled for users who should be allowed to open .mod files containing visualization mods from local disk. |
|   | [SaveActionModsToLibrary](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_SaveActionModsToLibrary.md) | Obsolete.This feature must be enabled for users who should be allowed to save action mods to the library. |
|   | [SaveVisualizationModsToLibrary](F_Spotfire_Dxp_Application_Extension_CustomLicense_Functions_SaveVisualizationModsToLibrary.md) | Obsolete.This feature must be enabled for users who should be allowed to save visualization mods to the library. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)