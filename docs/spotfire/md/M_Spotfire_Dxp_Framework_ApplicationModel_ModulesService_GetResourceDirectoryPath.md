# ModulesServiceGetResourceDirectoryPath Method

| ModulesServiceGetResourceDirectoryPath Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the absolute path to the directory of the file associated with the specified public resource name, and 

            the calling threads CurrentUICulture if it matches, ornull.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public string GetResourceDirectoryPath( string resourceName )
```

##### Parameters
resourceNameType:SystemStringThe resource name for which to retrieve the directory path.
##### Return Value
Type:StringAn absolute path to a directory ornull, if there is no module that has a public resource with the 

            specifiedresourceName.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ModulesService Class](T_Spotfire_Dxp_Framework_ApplicationModel_ModulesService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)[ModulesServiceGetResourcePath(String)](M_Spotfire_Dxp_Framework_ApplicationModel_ModulesService_GetResourcePath.md)