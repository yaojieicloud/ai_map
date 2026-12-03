# ModulesService Class

| ModulesService Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Provides access to public resources defined by the currently loaded modules.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ApplicationModelModulesServiceNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetResourceDirectoryPath](M_Spotfire_Dxp_Framework_ApplicationModel_ModulesService_GetResourceDirectoryPath.md) | Gets the absolute path to the directory of the file associated with the specified public resource name, and the calling threads CurrentUICulture if it matches, or null. |
|   | [GetResourcePath](M_Spotfire_Dxp_Framework_ApplicationModel_ModulesService_GetResourcePath.md) | Gets the absolute path to the file associated with the specified public resource name, and the calling threads CurrentUICulture if it matches, or null. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
A module is a deployed and downloaded package, built by the package builder application, 
            which is a part of the TIBCO Spotfire SDK.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)