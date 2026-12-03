# ModulesServiceGetResourcePath Method

| ModulesServiceGetResourcePath Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the absolute path to the file associated with the specified public resource name, and 

            the calling threads CurrentUICulture if it matches, ornull.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ModulesService Class](T_Spotfire_Dxp_Framework_ApplicationModel_ModulesService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)