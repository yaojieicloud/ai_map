# SubprocessService Constructor (ModulesService, IEnumerableString, String)

| SubprocessService Constructor (ModulesService, IEnumerableString, String) | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[SubprocessService](T_Spotfire_Dxp_Framework_ApplicationModel_SubprocessService.md)class.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public SubprocessService( ModulesService modulesService, IEnumerable<string> probingPaths, string assemblyResolveCacheFile = null )
```

##### Parameters
modulesServiceType:[Spotfire.Dxp.Framework.ApplicationModelModulesService](T_Spotfire_Dxp_Framework_ApplicationModel_ModulesService.md)The modules service used to determine the assembly bindings.probingPathsType:System.Collections.GenericIEnumerableStringPaths to folders where the modules service should look for assemblies the retrieve bindings.assemblyResolveCacheFile(Optional)Type:SystemStringIf not null, the file will be deserialized and used to resolve assembly references instead of parsing all files on disk.
## Version Information

---

##### 
Supported in: 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[SubprocessService Class](T_Spotfire_Dxp_Framework_ApplicationModel_SubprocessService.md)SubprocessService Overload[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)