# AddInViewRegistrarRegister Method

| AddInViewRegistrarRegister Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Registers a View type for a Model Object type. TheviewBaseTypeandmodelTypetogether will uniquely identify theviewTypein the registry.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Register( Type viewBaseType, Type modelType, Type viewType )
```

##### Parameters
viewBaseTypeType:SystemTypeBase type or interface for theviewType.modelTypeType:SystemTypeThe Model object type.viewTypeType:SystemTypeThe View type. Must be assignable toviewBaseType.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If the combination has already been registered. |
| ArgumentException | IfviewTypeis not assignable toviewBaseTypeor if any argument is null. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddInViewRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_ViewRegistrar.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)