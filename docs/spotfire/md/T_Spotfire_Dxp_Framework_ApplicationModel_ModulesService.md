# ModulesService Class

| ModulesService Class | Spotfire 15.1 API Reference |
| --- | --- |
Provides access to public resources defined by the currently loaded modules.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ApplicationModelModulesServiceNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class ModulesService
```

The ModulesService type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetResourceDirectoryPath](M_Spotfire_Dxp_Framework_ApplicationModel_ModulesService_GetResourceDirectoryPath.md) | Gets the absolute path to the directory of the file associated with the specified public resource name, and the calling threads CurrentUICulture if it matches, or null. |
|   | [GetResourcePath](M_Spotfire_Dxp_Framework_ApplicationModel_ModulesService_GetResourcePath.md) | Gets the absolute path to the file associated with the specified public resource name, and the calling threads CurrentUICulture if it matches, or null. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
A module is a deployed and downloaded package, built by the package builder application, 
            which is a part of the Spotfire SDK.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)