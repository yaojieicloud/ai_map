# ModulesServiceGetResourceDirectoryPath Method

| ModulesServiceGetResourceDirectoryPath Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the absolute path to the directory of the file associated with the specified public resource name, and 

            the calling threads CurrentUICulture if it matches, ornull.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ModulesService Class](T_Spotfire_Dxp_Framework_ApplicationModel_ModulesService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)[ModulesServiceGetResourcePath(String)](M_Spotfire_Dxp_Framework_ApplicationModel_ModulesService_GetResourcePath.md)