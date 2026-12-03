# AddInPersistenceManagerRegistrarAddNamespaceRename Method

| AddInPersistenceManagerRegistrarAddNamespaceRename Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a binding for a namespace rename.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void AddNamespaceRename( string originalAssemblyName, string originalNamespaceName, Assembly newAssembly, string newNamespaceName )
```

##### Parameters
originalAssemblyNameType:SystemStringName of the original assembly.originalNamespaceNameType:SystemStringName of the original namespace.newAssemblyType:System.ReflectionAssemblyThe new assembly.newNamespaceNameType:SystemStringNew name of the namespace.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddInPersistenceManagerRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_PersistenceManagerRegistrar.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)