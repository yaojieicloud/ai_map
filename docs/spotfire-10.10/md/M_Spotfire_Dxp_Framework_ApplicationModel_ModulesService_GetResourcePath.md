# ModulesServiceGetResourcePath Method

| ModulesServiceGetResourcePath Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the absolute path to the file associated with the specified public resource name, and 

            the calling threads CurrentUICulture if it matches, ornull.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public string GetResourcePath( string resourceName )
```

##### Parameters
resourceNameType:SystemStringThe resource name for which to retrieve the path.
##### Return Value
Type:StringAn absolute path ornull, if there is no module that has a public resource with the 

            specifiedresourceName.
## Remarks

---
A public resource is a file that is packaged and deployed as part of a package and explicitly 

            given a public resource name and an optional culture with a publicResource element in the 

            resources section of the module.xml file of the package.
Packages are built by the Package Builder application in the SDK, which also allows files included in the package to be marked as public resources.

If a resource with the specified name and the calling threads CurrentUICulture is defined, the path to this resource will be returned. Otherwise, if a resource with the specified name and no culture is defined, the path to this resource will be returned. Otherwise, null is returned.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ModulesService Class](T_Spotfire_Dxp_Framework_ApplicationModel_ModulesService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)